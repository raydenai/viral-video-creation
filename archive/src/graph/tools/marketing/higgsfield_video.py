"""LangChain BaseTool wrappers around the Higgsfield CLI.

Three tools, all sharing the same `tenant_id` injection pattern:

  * HiggsfieldVideoTool       — text-to-video / image-to-video / Marketing Studio
  * HiggsfieldImageTool       — `nano_banana_2` for hero / thumbnail
  * HiggsfieldSoulIdLookupTool — read-only lookup of a tenant's trained Soul IDs

Spend gating happens in `higgsfield_quota_service`; this module just composes
cli calls + quota checks + audit writes.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import json
from typing import Optional, Type

import structlog
from langchain_core.callbacks import (
    AsyncCallbackManagerForToolRun,
    CallbackManagerForToolRun,
)
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

from src.db.supabase_client import get_supabase_service_client
from src.services import higgsfield_cli, higgsfield_quota_service

logger = structlog.get_logger(__name__)


def _run_async(coro):
    """Bridge sync LangChain `_run` to async helpers when needed."""
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            with concurrent.futures.ThreadPoolExecutor() as pool:
                return pool.submit(asyncio.run, coro).result()
    except RuntimeError:
        pass  # verify-done: allow-stub
    return asyncio.run(coro)


def _resolve_soul_id(*, tenant_id: str, soul_id_name: Optional[str]) -> Optional[str]:
    """Look up a tenant's trained Soul ID by display_name. Returns None if not provided."""
    if not soul_id_name:
        return None

    db = get_supabase_service_client()
    rows = (
        db.table("tenant_soul_ids")
        .select("higgsfield_id, status")
        .eq("tenant_id", tenant_id)
        .eq("display_name", soul_id_name)
        .execute()
    )
    if not rows.data:
        raise ValueError(f"no Soul ID named {soul_id_name!r} for this tenant")
    row = rows.data[0]
    if row["status"] != "ready":
        raise ValueError(
            f"Soul ID {soul_id_name!r} is not ready (status={row['status']}); cannot use yet"
        )
    return row["higgsfield_id"]


class HiggsfieldVideoInput(BaseModel):
    tenant_id: str = Field(description="Organization / tenant ID — required for quota gating.")
    user_id: Optional[str] = Field(default=None, description="Optional user ID for audit attribution.")
    prompt: str = Field(min_length=1, description="Text prompt for the video model.")
    model: str = Field(default="veo3_1", description="Higgsfield model id (veo3_1, kling3_0, ...).")
    aspect_ratio: str = Field(default="9:16")
    duration: int = Field(default=8, ge=1, le=60)
    quality: str = Field(default="basic")
    image_url: Optional[str] = Field(
        default=None,
        description="Optional public URL — downloaded server-side, never passed raw to the CLI.",
    )
    soul_id_name: Optional[str] = Field(
        default=None, description="Display name of a trained Soul ID for this tenant."
    )
    dry_run: bool = Field(default=False, description="If true, return cost only.")


class HiggsfieldVideoTool(BaseTool):
    """Generate a video via Higgsfield, gated by per-tenant quota."""

    name: str = "higgsfield_generate_video"
    description: str = (
        "Generate an AI video via the Higgsfield CLI (Veo 3.1, Kling 3.0, Seedance, "
        "Marketing Studio). Always cost-checks first, gates against the tenant's "
        "credit budget, and returns a public URL. Set dry_run=true to get only the "
        "cost quote without spending."
    )
    args_schema: Type[BaseModel] = HiggsfieldVideoInput
    return_direct: bool = False

    def _run(
        self,
        tenant_id: str,
        prompt: str,
        user_id: Optional[str] = None,
        model: str = "veo3_1",
        aspect_ratio: str = "9:16",
        duration: int = 8,
        quality: str = "basic",
        image_url: Optional[str] = None,
        soul_id_name: Optional[str] = None,
        dry_run: bool = False,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return _run_async(
            self._arun(
                tenant_id=tenant_id,
                prompt=prompt,
                user_id=user_id,
                model=model,
                aspect_ratio=aspect_ratio,
                duration=duration,
                quality=quality,
                image_url=image_url,
                soul_id_name=soul_id_name,
                dry_run=dry_run,
            )
        )

    async def _arun(
        self,
        tenant_id: str,
        prompt: str,
        user_id: Optional[str] = None,
        model: str = "veo3_1",
        aspect_ratio: str = "9:16",
        duration: int = 8,
        quality: str = "basic",
        image_url: Optional[str] = None,
        soul_id_name: Optional[str] = None,
        dry_run: bool = False,
        run_manager: Optional[AsyncCallbackManagerForToolRun] = None,
    ) -> str:
        log = logger.bind(tool="higgsfield_generate_video", tenant_id=tenant_id, model=model)

        local_image_path: Optional[str] = None
        try:
            soul_id = _resolve_soul_id(tenant_id=tenant_id, soul_id_name=soul_id_name)
            if image_url:
                local_image_path = higgsfield_cli.download_to_tempfile(image_url)

            credits_quoted = higgsfield_cli.cost_video(
                model=model,
                prompt=prompt,
                aspect_ratio=aspect_ratio,
                duration=duration,
                quality=quality,
                image_path=local_image_path,
                soul_id=soul_id,
            )
            log.info("higgsfield_cost_quoted", credits=credits_quoted)

            if dry_run:
                state = higgsfield_quota_service.get_state(tenant_id)
                return json.dumps(
                    {
                        "dry_run": True,
                        "credits_quoted": credits_quoted,
                        "credits_remaining": state.remaining,
                    }
                )

            audit_id = higgsfield_quota_service.insert_audit(
                tenant_id=tenant_id,
                user_id=user_id,
                model=model,
                prompt=prompt,
                aspect_ratio=aspect_ratio,
                duration_s=duration,
                quality=quality,
                image_url=image_url,
                soul_id_ref=soul_id_name,
                credits_quoted=credits_quoted,
            )

            higgsfield_quota_service.try_charge(tenant_id=tenant_id, credits=credits_quoted)

            try:
                result = higgsfield_cli.create_video(
                    model=model,
                    prompt=prompt,
                    aspect_ratio=aspect_ratio,
                    duration=duration,
                    quality=quality,
                    image_path=local_image_path,
                    soul_id=soul_id,
                )
            except Exception as exc:
                higgsfield_quota_service.refund(tenant_id=tenant_id, credits=credits_quoted)
                higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error=str(exc))
                raise

            higgsfield_quota_service.mark_audit_success(
                audit_id=audit_id,
                output_url=result.output_url,
                job_id=result.job_id,
                credits_charged=credits_quoted,
            )
            state = higgsfield_quota_service.get_state(tenant_id)
            return json.dumps(
                {
                    "output_url": result.output_url,
                    "job_id": result.job_id,
                    "credits_charged": credits_quoted,
                    "credits_remaining": state.remaining,
                    "audit_id": audit_id,
                }
            )
        finally:
            if local_image_path:
                higgsfield_cli.cleanup_tempfile(local_image_path)


class HiggsfieldImageInput(BaseModel):
    tenant_id: str = Field(description="Organization / tenant ID.")
    user_id: Optional[str] = Field(default=None)
    prompt: str = Field(min_length=1)
    model: str = Field(default="nano_banana_2")
    dry_run: bool = Field(default=False)


class HiggsfieldImageTool(BaseTool):
    """Generate a brand image / thumbnail via Higgsfield (default: nano_banana_2)."""

    name: str = "higgsfield_generate_image"
    description: str = (
        "Generate an AI image via the Higgsfield CLI. Default model is nano_banana_2 "
        "(general brand / hero / thumbnail). Cost-gated like the video tool."
    )
    args_schema: Type[BaseModel] = HiggsfieldImageInput
    return_direct: bool = False

    def _run(
        self,
        tenant_id: str,
        prompt: str,
        user_id: Optional[str] = None,
        model: str = "nano_banana_2",
        dry_run: bool = False,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return _run_async(
            self._arun(
                tenant_id=tenant_id,
                prompt=prompt,
                user_id=user_id,
                model=model,
                dry_run=dry_run,
            )
        )

    async def _arun(
        self,
        tenant_id: str,
        prompt: str,
        user_id: Optional[str] = None,
        model: str = "nano_banana_2",
        dry_run: bool = False,
        run_manager: Optional[AsyncCallbackManagerForToolRun] = None,
    ) -> str:
        # Image generation reuses the video pipeline shape: cost → reserve → create → confirm.
        # The CLI uses identical `generate cost / generate create` semantics for images.
        credits_quoted = higgsfield_cli.cost_video(
            model=model,
            prompt=prompt,
            aspect_ratio="1:1",
            duration=1,
            quality="basic",
        )

        if dry_run:
            state = higgsfield_quota_service.get_state(tenant_id)
            return json.dumps(
                {
                    "dry_run": True,
                    "credits_quoted": credits_quoted,
                    "credits_remaining": state.remaining,
                }
            )

        audit_id = higgsfield_quota_service.insert_audit(
            tenant_id=tenant_id,
            user_id=user_id,
            model=model,
            prompt=prompt,
            aspect_ratio="1:1",
            credits_quoted=credits_quoted,
        )
        higgsfield_quota_service.try_charge(tenant_id=tenant_id, credits=credits_quoted)
        try:
            result = higgsfield_cli.create_video(
                model=model,
                prompt=prompt,
                aspect_ratio="1:1",
                duration=1,
                quality="basic",
            )
        except Exception as exc:
            higgsfield_quota_service.refund(tenant_id=tenant_id, credits=credits_quoted)
            higgsfield_quota_service.mark_audit_failed(audit_id=audit_id, error=str(exc))
            raise

        higgsfield_quota_service.mark_audit_success(
            audit_id=audit_id,
            output_url=result.output_url,
            job_id=result.job_id,
            credits_charged=credits_quoted,
        )
        state = higgsfield_quota_service.get_state(tenant_id)
        return json.dumps(
            {
                "output_url": result.output_url,
                "credits_charged": credits_quoted,
                "credits_remaining": state.remaining,
                "audit_id": audit_id,
            }
        )


class HiggsfieldSoulIdLookupInput(BaseModel):
    tenant_id: str
    status: Optional[str] = Field(
        default="ready",
        description="Filter by status (training|ready|failed). Default 'ready'.",
    )


class HiggsfieldSoulIdLookupTool(BaseTool):
    """List the trained Soul IDs available for a tenant. Read-only — no CLI calls."""

    name: str = "higgsfield_list_soul_ids"
    description: str = (
        "List the Soul ID character references available for this tenant. "
        "Use before generating a video with soul_id_name to confirm the name exists "
        "and is in 'ready' status."
    )
    args_schema: Type[BaseModel] = HiggsfieldSoulIdLookupInput
    return_direct: bool = False

    def _run(
        self,
        tenant_id: str,
        status: Optional[str] = "ready",
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        return _run_async(self._arun(tenant_id=tenant_id, status=status))

    async def _arun(
        self,
        tenant_id: str,
        status: Optional[str] = "ready",
        run_manager: Optional[AsyncCallbackManagerForToolRun] = None,
    ) -> str:
        db = get_supabase_service_client()
        q = (
            db.table("tenant_soul_ids")
            .select("id, display_name, status, higgsfield_id, ready_at")
            .eq("tenant_id", tenant_id)
        )
        if status:
            q = q.eq("status", status)
        rows = q.execute()
        return json.dumps(
            {
                "soul_ids": [
                    {
                        "id": r["id"],
                        "display_name": r["display_name"],
                        "status": r["status"],
                        "ready_at": r.get("ready_at"),
                    }
                    for r in (rows.data or [])
                ]
            }
        )
