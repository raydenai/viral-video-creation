"""Per-tenant Higgsfield credit quota service.

Three primary operations:
  * `try_charge(tenant_id, credits)` — atomic gate before invoking the CLI.
    Raises QuotaExceeded / TenantPaused so the caller never spends credits we
    haven't reserved.
  * `confirm_charge(audit_id, credits_actual)` — reconcile the audit row when
    the CLI returns the real charge (sometimes differs from the cost quote).
  * `refund(audit_id)` — return the reserved credits to the budget when a
    render fails AFTER quota was charged.

All writes use the service-role client to bypass RLS — the worker and routes
both call into this module on behalf of a tenant they've already authorized.

Period rollover is handled here: when `period_start` is older than the
current month, `credits_used` is reset before the charge attempt.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any, Optional

import structlog

from src.db.supabase_client import get_supabase_service_client

logger = structlog.get_logger(__name__)


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class HiggsfieldQuotaError(Exception):
    """Base for all quota-service exceptions."""


class QuotaExceeded(HiggsfieldQuotaError):
    def __init__(self, *, tenant_id: str, credits_used: int, monthly_credit_cap: int, requested: int) -> None:
        self.tenant_id = tenant_id
        self.credits_used = credits_used
        self.monthly_credit_cap = monthly_credit_cap
        self.requested = requested
        super().__init__(
            f"Tenant {tenant_id} cap of {monthly_credit_cap}/month reached. "
            f"Used {credits_used}, requested {requested}."
        )


class TenantPaused(HiggsfieldQuotaError):
    def __init__(self, *, tenant_id: str, reason: Optional[str]) -> None:
        self.tenant_id = tenant_id
        self.paused_reason = reason or "no reason provided"
        super().__init__(f"Tenant {tenant_id} is paused for Higgsfield rendering: {self.paused_reason}")


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class QuotaState:
    tenant_id: str
    monthly_credit_cap: int
    credits_used: int
    period_start: date
    paused: bool
    paused_reason: Optional[str]

    @property
    def remaining(self) -> int:
        return max(0, self.monthly_credit_cap - self.credits_used)


# ---------------------------------------------------------------------------
# Internals
# ---------------------------------------------------------------------------


_DEFAULT_MONTHLY_CAP = 500


def _today_period_start() -> date:
    today = date.today()
    return today.replace(day=1)


def _row_to_state(row: dict[str, Any]) -> QuotaState:
    period_start = row["period_start"]
    if isinstance(period_start, str):
        period_start = date.fromisoformat(period_start)
    return QuotaState(
        tenant_id=row["tenant_id"],
        monthly_credit_cap=int(row["monthly_credit_cap"]),
        credits_used=int(row["credits_used"]),
        period_start=period_start,
        paused=bool(row["paused"]),
        paused_reason=row.get("paused_reason"),
    )


def _ensure_quota_row(db, tenant_id: str) -> dict[str, Any]:
    """Insert a default quota row for a tenant if missing; return current row."""
    existing = db.table("tenant_higgsfield_quotas").select("*").eq("tenant_id", tenant_id).execute()
    if existing.data:
        return existing.data[0]

    new_row = {
        "tenant_id": tenant_id,
        "monthly_credit_cap": _DEFAULT_MONTHLY_CAP,
        "credits_used": 0,
        "period_start": _today_period_start().isoformat(),
        "paused": False,
    }
    inserted = db.table("tenant_higgsfield_quotas").insert(new_row).execute()
    return inserted.data[0]


def _maybe_rollover(db, row: dict[str, Any]) -> dict[str, Any]:
    """Reset credits_used when period_start is older than the current month."""
    period_start = row["period_start"]
    if isinstance(period_start, str):
        period_start = date.fromisoformat(period_start)
    current_period = _today_period_start()
    if period_start >= current_period:
        return row

    updated = (
        db.table("tenant_higgsfield_quotas")
        .update(
            {
                "credits_used": 0,
                "period_start": current_period.isoformat(),
            }
        )
        .eq("tenant_id", row["tenant_id"])
        .execute()
    )
    return updated.data[0] if updated.data else {**row, "credits_used": 0, "period_start": current_period.isoformat()}


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def get_state(tenant_id: str) -> QuotaState:
    """Return the current quota state for a tenant, creating a default row if needed."""
    db = get_supabase_service_client()
    row = _ensure_quota_row(db, tenant_id)
    row = _maybe_rollover(db, row)
    return _row_to_state(row)


def try_charge(*, tenant_id: str, credits: int) -> QuotaState:
    """Reserve `credits` against the tenant's budget. Raises on cap or paused.

    The reservation is optimistic — we re-read the row, validate the budget,
    then issue an UPDATE incrementing `credits_used`. Concurrent calls can
    race, but worst case we may exceed the cap by ~1 render's worth.

    This is acceptable for P0 because:
      * caps are advisory (we still want to ship the in-flight render)
      * caps are usually generous (500/mo default)
      * a hard concurrency boundary would require a transaction/RPC and is
        a Phase 2 concern.
    """
    if credits < 0:
        raise ValueError("credits must be non-negative")

    state = get_state(tenant_id)
    if state.paused:
        raise TenantPaused(tenant_id=tenant_id, reason=state.paused_reason)
    if state.credits_used + credits > state.monthly_credit_cap:
        raise QuotaExceeded(
            tenant_id=tenant_id,
            credits_used=state.credits_used,
            monthly_credit_cap=state.monthly_credit_cap,
            requested=credits,
        )

    db = get_supabase_service_client()
    db.table("tenant_higgsfield_quotas").update(
        {"credits_used": state.credits_used + credits}
    ).eq("tenant_id", tenant_id).execute()

    return QuotaState(
        tenant_id=state.tenant_id,
        monthly_credit_cap=state.monthly_credit_cap,
        credits_used=state.credits_used + credits,
        period_start=state.period_start,
        paused=state.paused,
        paused_reason=state.paused_reason,
    )


def confirm_charge(*, tenant_id: str, reserved: int, actual: int) -> QuotaState:
    """Reconcile reserved vs actual credits after the CLI returns.

    If `actual` is less than `reserved`, refund the difference. If greater
    (rare — only if the CLI returns a higher charge than the cost quote),
    log a warning and charge the delta.
    """
    if actual < 0 or reserved < 0:
        raise ValueError("actual and reserved must be non-negative")

    delta = actual - reserved  # +ve = need to charge more, -ve = refund
    if delta == 0:
        return get_state(tenant_id)

    db = get_supabase_service_client()
    state = get_state(tenant_id)
    new_used = max(0, state.credits_used + delta)
    if delta > 0:
        logger.warning(
            "higgsfield_charge_overrun",
            tenant_id=tenant_id,
            reserved=reserved,
            actual=actual,
            delta=delta,
        )
    db.table("tenant_higgsfield_quotas").update({"credits_used": new_used}).eq(
        "tenant_id", tenant_id
    ).execute()
    return QuotaState(
        tenant_id=state.tenant_id,
        monthly_credit_cap=state.monthly_credit_cap,
        credits_used=new_used,
        period_start=state.period_start,
        paused=state.paused,
        paused_reason=state.paused_reason,
    )


def refund(*, tenant_id: str, credits: int) -> QuotaState:
    """Return `credits` to the tenant's budget. Used when a render fails after charge."""
    return confirm_charge(tenant_id=tenant_id, reserved=credits, actual=0)


def insert_audit(
    *,
    tenant_id: str,
    user_id: Optional[str],
    model: str,
    prompt: str,
    aspect_ratio: Optional[str] = None,
    duration_s: Optional[int] = None,
    quality: Optional[str] = None,
    image_url: Optional[str] = None,
    soul_id_ref: Optional[str] = None,
    credits_quoted: Optional[int] = None,
) -> int:
    """Insert a `pending` audit row before doing anything expensive. Returns audit_id."""
    db = get_supabase_service_client()
    row = {
        "tenant_id": tenant_id,
        "user_id": user_id,
        "model": model,
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "duration_s": duration_s,
        "quality": quality,
        "image_url": image_url,
        "soul_id_ref": soul_id_ref,
        "credits_quoted": credits_quoted,
        "status": "pending",
    }
    inserted = db.table("higgsfield_render_audit").insert(row).execute()
    return int(inserted.data[0]["id"])


def mark_audit_success(*, audit_id: int, output_url: str, job_id: Optional[str], credits_charged: int) -> None:
    db = get_supabase_service_client()
    db.table("higgsfield_render_audit").update(
        {
            "status": "success",
            "output_url": output_url,
            "job_id": job_id,
            "credits_charged": credits_charged,
            "completed_at": "now()",
        }
    ).eq("id", audit_id).execute()


def mark_audit_failed(*, audit_id: int, error: str) -> None:
    db = get_supabase_service_client()
    db.table("higgsfield_render_audit").update(
        {
            "status": "failed",
            "error": error[:4000],
            "completed_at": "now()",
        }
    ).eq("id", audit_id).execute()
