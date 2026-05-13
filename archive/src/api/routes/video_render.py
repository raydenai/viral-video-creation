"""POST /api/v1/video/render — Higgsfield-backed video generation.

Wraps the `HiggsfieldVideoTool` flow with proper auth, tenant resolution, and
structured error responses.

Routes:
  POST /api/v1/video/render        — generate (or quote with dry_run=true)

The route runs synchronously: the CLI's `--wait` flag blocks the request for
1-4 minutes. For P0 this is acceptable on a dedicated render endpoint; the
deployment runbook calls out moving this to the worker queue when concurrent
demand grows.
"""

from __future__ import annotations

from typing import Any

import structlog
from fastapi import APIRouter, Depends, HTTPException, status

from src.api.middleware.auth import get_current_user
from src.api.schemas.video_render import (
    VideoRenderRequest,
    VideoRenderResponse,
)
from src.services import higgsfield_cli, higgsfield_quota_service
from src.graph.tools.marketing.higgsfield_video import _resolve_soul_id

logger = structlog.get_logger(__name__)

router = APIRouter()


def _require_tenant_context(current_user: dict[str, Any]) -> tuple[str, str | None]:
    tenant_id = current_user.get("organization_id")
    user_id = current_user.get("id")
    if not tenant_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing tenant context",
        )
    return tenant_id, user_id


@router.post(
    "/render",
    response_model=VideoRenderResponse,
    status_code=status.HTTP_200_OK,
)
def render_video(
    request: VideoRenderRequest,
    current_user: dict[str, Any] = Depends(get_current_user),
) -> VideoRenderResponse:
    """Generate a video via the Higgsfield CLI, gated by tenant credit budget."""
    tenant_id, user_id = _require_tenant_context(current_user)
    log = logger.bind(tenant_id=tenant_id, model=request.model, dry_run=request.dry_run)

    local_image_path: str | None = None
    audit_id: int | None = None
    credits_quoted: int | None = None
    try:
        soul_id = _resolve_soul_id(tenant_id=tenant_id, soul_id_name=request.soul_id_name)
        if request.image_url:
            local_image_path = higgsfield_cli.download_to_tempfile(request.image_url)

        credits_quoted = higgsfield_cli.cost_video(
            model=request.model,
            prompt=request.prompt,
            aspect_ratio=request.aspect_ratio,
            duration=request.duration,
            quality=request.quality,
            image_path=local_image_path,
            soul_id=soul_id,
        )
        log.info("video_render_cost_quoted", credits_quoted=credits_quoted)

        if request.dry_run:
            state = higgsfield_quota_service.get_state(tenant_id)
            return VideoRenderResponse(
                credits_quoted=credits_quoted,
                credits_charged=None,
                credits_remaining=state.remaining,
                model=request.model,
                duration_seconds=request.duration,
                audit_id=0,
                dry_run=True,
            )

        audit_id = higgsfield_quota_service.insert_audit(
            tenant_id=tenant_id,
            user_id=user_id,
            model=request.model,
            prompt=request.prompt,
            aspect_ratio=request.aspect_ratio,
            duration_s=request.duration,
            quality=request.quality,
            image_url=request.image_url,
            soul_id_ref=request.soul_id_name,
            credits_quoted=credits_quoted,
        )

        try:
            higgsfield_quota_service.try_charge(tenant_id=tenant_id, credits=credits_quoted)
        except higgsfield_quota_service.QuotaExceeded as exc:
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error="quota_exceeded")
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail={
                    "error": "QUOTA_EXCEEDED",
                    "message": str(exc),
                    "credits_used": exc.credits_used,
                    "monthly_credit_cap": exc.monthly_credit_cap,
                },
            ) from exc
        except higgsfield_quota_service.TenantPaused as exc:
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error="tenant_paused")
            raise HTTPException(
                status_code=status.HTTP_423_LOCKED,
                detail={
                    "error": "TENANT_PAUSED",
                    "message": "Higgsfield rendering is paused for this tenant.",
                    "paused_reason": exc.paused_reason,
                },
            ) from exc

        try:
            result = higgsfield_cli.create_video(
                model=request.model,
                prompt=request.prompt,
                aspect_ratio=request.aspect_ratio,
                duration=request.duration,
                quality=request.quality,
                image_path=local_image_path,
                soul_id=soul_id,
            )
        except Exception as exc:
            higgsfield_quota_service.refund(tenant_id=tenant_id, credits=credits_quoted)
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error=str(exc))
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail={"error": "CLI_FAILED", "message": str(exc)},
            ) from exc

        higgsfield_quota_service.mark_audit_success(
            audit_id=audit_id,
            output_url=result.output_url,
            job_id=result.job_id,
            credits_charged=credits_quoted,
        )
        state = higgsfield_quota_service.get_state(tenant_id)
        log.info(
            "video_render_complete",
            audit_id=audit_id,
            credits_charged=credits_quoted,
            credits_remaining=state.remaining,
        )
        return VideoRenderResponse(
            job_id=result.job_id,
            output_url=result.output_url,
            credits_quoted=credits_quoted,
            credits_charged=credits_quoted,
            credits_remaining=state.remaining,
            model=request.model,
            duration_seconds=request.duration,
            audit_id=audit_id,
            dry_run=False,
        )
    except HTTPException:
        raise
    except ValueError as exc:
        # Soul ID resolution / validation errors.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "BAD_REQUEST", "message": str(exc)},
        ) from exc
    except higgsfield_cli.HiggsfieldCliMissing as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={"error": "CLI_NOT_INSTALLED", "message": str(exc)},
        ) from exc
    except higgsfield_cli.HiggsfieldCliError as exc:
        log.exception("video_render_cli_error", stderr=getattr(exc, "stderr", ""))
        if audit_id is not None:
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error=str(exc))
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail={"error": "CLI_FAILED", "message": str(exc)},
        ) from exc
    except Exception as exc:
        log.exception("video_render_unhandled")
        if audit_id is not None:
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error=str(exc))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "INTERNAL", "message": "Unexpected error during render."},
        ) from exc
    finally:
        if local_image_path:
            higgsfield_cli.cleanup_tempfile(local_image_path)
