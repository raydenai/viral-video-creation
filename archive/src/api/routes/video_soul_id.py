"""Soul ID training routes — /api/v1/video/soul-id*.

POST  /api/v1/video/soul-id        — kick off training (returns 202 + record)
GET   /api/v1/video/soul-id/{id}   — fetch single record
GET   /api/v1/video/soul-ids       — list records (optional ?status=ready)
"""

from __future__ import annotations

from typing import Any, Optional

import structlog
from fastapi import APIRouter, Depends, HTTPException, Query, status

from src.api.middleware.auth import get_current_user
from src.api.schemas.video_soul_id import (
    SoulIdCreateRequest,
    SoulIdCreateResponse,
    SoulIdListResponse,
    SoulIdRecord,
)
from src.services import soul_id_service

logger = structlog.get_logger(__name__)

router = APIRouter()


def _require_tenant_context(current_user: dict[str, Any]) -> tuple[str, Optional[str]]:
    tenant_id = current_user.get("organization_id")
    user_id = current_user.get("id")
    if not tenant_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing tenant context",
        )
    return tenant_id, user_id


def _row_to_record(row: dict[str, Any]) -> SoulIdRecord:
    return SoulIdRecord(
        id=str(row["id"]),
        display_name=row["display_name"],
        status=row["status"],
        higgsfield_id=row.get("higgsfield_id"),
        error=row.get("error"),
        created_at=row["created_at"],
        ready_at=row.get("ready_at"),
    )


@router.post(
    "/soul-id",
    response_model=SoulIdCreateResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_soul_id(
    request: SoulIdCreateRequest,
    current_user: dict[str, Any] = Depends(get_current_user),
) -> SoulIdCreateResponse:
    """Kick off Soul ID training. Worker polls the CLI in the background."""
    tenant_id, user_id = _require_tenant_context(current_user)
    log = logger.bind(tenant_id=tenant_id, display_name=request.display_name)

    try:
        record = soul_id_service.create_training_record(
            tenant_id=tenant_id,
            user_id=user_id,
            display_name=request.display_name,
            image_urls=request.image_urls,
        )
    except soul_id_service.DuplicateSoulIdName as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error": "DUPLICATE_NAME", "message": str(exc)},
        ) from exc
    except soul_id_service.InvalidImageCount as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={"error": "INVALID_IMAGE_COUNT", "message": str(exc)},
        ) from exc

    log.info("soul_id_training_kickoff", record_id=record["id"])
    return SoulIdCreateResponse(
        record=_row_to_record(record),
        estimated_completion_seconds=600,
    )


@router.get("/soul-id/{record_id}", response_model=SoulIdRecord)
def get_soul_id(
    record_id: str,
    current_user: dict[str, Any] = Depends(get_current_user),
) -> SoulIdRecord:
    tenant_id, _ = _require_tenant_context(current_user)
    record = soul_id_service.get_record(tenant_id=tenant_id, record_id=record_id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": "NOT_FOUND", "message": f"no Soul ID record {record_id!r}"},
        )
    return _row_to_record(record)


@router.get("/soul-ids", response_model=SoulIdListResponse)
def list_soul_ids(
    current_user: dict[str, Any] = Depends(get_current_user),
    status_filter: Optional[str] = Query(default=None, alias="status"),
) -> SoulIdListResponse:
    tenant_id, _ = _require_tenant_context(current_user)
    rows = soul_id_service.list_records(tenant_id=tenant_id, status=status_filter)
    return SoulIdListResponse(soul_ids=[_row_to_record(r) for r in rows])
