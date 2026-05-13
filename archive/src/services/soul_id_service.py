"""Soul ID training orchestration.

Two responsibilities:
  1. Validate + persist a training request (synchronous, fast).
  2. Hand off to the training worker (background thread for P0; would move to a
     proper worker queue in P2).

Storage pattern mirrors the audit-trail approach used elsewhere in the repo:
  * Insert a `training` row IMMEDIATELY so the user can see it in their list.
  * Worker updates the row to `ready` (with `higgsfield_id`) or `failed` (with
     `error`) once the CLI returns.
  * If image download fails before the CLI runs, the row goes straight to
     `failed` — no credits are spent, no CLI invocation occurs.
"""

from __future__ import annotations

import threading
from datetime import datetime, timezone
from typing import Any, Optional

import structlog

from src.db.supabase_client import get_supabase_service_client

logger = structlog.get_logger(__name__)


class SoulIdServiceError(Exception):
    """Base for soul-id-service errors."""


class DuplicateSoulIdName(SoulIdServiceError):
    pass  # verify-done: allow-stub


class InvalidImageCount(SoulIdServiceError):
    pass  # verify-done: allow-stub


def create_training_record(
    *,
    tenant_id: str,
    user_id: Optional[str],
    display_name: str,
    image_urls: list[str],
) -> dict[str, Any]:
    """Insert a `training` row and kick off the background worker.

    Returns the inserted row. Raises if the display name is already used by
    this tenant or if image_urls fails the basic count check (the DB CHECK
    constraint provides a final guarantee at insert time).
    """
    if len(image_urls) < 5:
        raise InvalidImageCount(f"need at least 5 images, got {len(image_urls)}")

    db = get_supabase_service_client()

    existing = (
        db.table("tenant_soul_ids")
        .select("id")
        .eq("tenant_id", tenant_id)
        .eq("display_name", display_name)
        .execute()
    )
    if existing.data:
        raise DuplicateSoulIdName(
            f"a Soul ID named {display_name!r} already exists for this tenant"
        )

    row = {
        "tenant_id": tenant_id,
        "display_name": display_name,
        "image_paths": list(image_urls),
        "created_by": user_id,
        "status": "training",
    }
    inserted = db.table("tenant_soul_ids").insert(row).execute()
    record = inserted.data[0]

    _spawn_training_worker(
        record_id=record["id"], display_name=display_name, image_urls=image_urls
    )
    return record


def list_records(*, tenant_id: str, status: Optional[str] = None) -> list[dict[str, Any]]:
    db = get_supabase_service_client()
    q = (
        db.table("tenant_soul_ids")
        .select("id, display_name, status, higgsfield_id, error, created_at, ready_at")
        .eq("tenant_id", tenant_id)
        .order("created_at", desc=True)
    )
    if status:
        q = q.eq("status", status)
    return q.execute().data or []


def get_record(*, tenant_id: str, record_id: str) -> Optional[dict[str, Any]]:
    db = get_supabase_service_client()
    rows = (
        db.table("tenant_soul_ids")
        .select("id, display_name, status, higgsfield_id, error, created_at, ready_at")
        .eq("tenant_id", tenant_id)
        .eq("id", record_id)
        .execute()
    )
    return rows.data[0] if rows.data else None


def _spawn_training_worker(
    *, record_id: str, display_name: str, image_urls: list[str]
) -> None:
    """Spawn the training thread.

    Imported lazily to keep the worker module's CLI imports out of unit-test
    paths that don't exercise training.
    """
    from src.workers.soul_id_training_worker import run_training_job

    thread = threading.Thread(
        target=run_training_job,
        kwargs={
            "record_id": record_id,
            "display_name": display_name,
            "image_urls": image_urls,
        },
        name=f"soul-id-train-{record_id[:8]}",
        daemon=True,
    )
    thread.start()


def mark_record_ready(*, record_id: str, higgsfield_id: str) -> None:
    db = get_supabase_service_client()
    db.table("tenant_soul_ids").update(
        {
            "status": "ready",
            "higgsfield_id": higgsfield_id,
            "ready_at": datetime.now(timezone.utc).isoformat(),
            "error": None,
        }
    ).eq("id", record_id).execute()


def mark_record_failed(*, record_id: str, error: str) -> None:
    db = get_supabase_service_client()
    db.table("tenant_soul_ids").update(
        {"status": "failed", "error": error[:4000]}
    ).eq("id", record_id).execute()
