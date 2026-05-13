"""Unit tests for the higgsfield quota service.

Mocks the supabase client at the module level so no real DB is needed.
"""

from __future__ import annotations

from datetime import date
from typing import Any
from unittest.mock import MagicMock, patch

import pytest

from src.services import higgsfield_quota_service as svc


def _row(
    *,
    tenant_id: str = "tenant-1",
    cap: int = 500,
    used: int = 0,
    period_start: str | None = None,
    paused: bool = False,
    paused_reason: str | None = None,
) -> dict[str, Any]:
    return {
        "tenant_id": tenant_id,
        "monthly_credit_cap": cap,
        "credits_used": used,
        "period_start": period_start or date.today().replace(day=1).isoformat(),
        "paused": paused,
        "paused_reason": paused_reason,
    }


class _FakeQuery:
    """Minimal supabase-py-style chain for our two operations: select+eq+execute and update+eq+execute."""

    def __init__(self, table_state: dict[str, dict[str, Any]]):
        self._state = table_state
        self._tenant_id: str | None = None

    def select(self, *_args: Any, **_kw: Any) -> "_FakeQuery":
        return self

    def update(self, payload: dict[str, Any]) -> "_FakeQuery":
        self._update_payload = payload
        return self

    def insert(self, payload: dict[str, Any]) -> "_FakeQuery":
        self._insert_payload = payload
        return self

    def eq(self, key: str, value: Any) -> "_FakeQuery":
        if key == "tenant_id":
            self._tenant_id = value
        return self

    def execute(self) -> Any:
        # Read or write depending on which method primed state.
        if hasattr(self, "_update_payload"):
            row = self._state.get(self._tenant_id, {})
            row.update(self._update_payload)
            self._state[self._tenant_id] = row
            return MagicMock(data=[row])
        if hasattr(self, "_insert_payload"):
            payload = self._insert_payload
            tenant_id = payload["tenant_id"]
            self._state[tenant_id] = payload
            return MagicMock(data=[payload])
        # Plain select.
        row = self._state.get(self._tenant_id)
        return MagicMock(data=[row] if row else [])


class _FakeClient:
    def __init__(self, state: dict[str, dict[str, Any]]):
        self._state = state

    def table(self, name: str) -> _FakeQuery:
        assert name == "tenant_higgsfield_quotas"
        return _FakeQuery(self._state)


@pytest.fixture
def fake_db():
    state: dict[str, dict[str, Any]] = {}
    client = _FakeClient(state)
    with patch.object(svc, "get_supabase_service_client", return_value=client):
        yield state


class TestGetState:
    def test_inserts_default_row_when_missing(self, fake_db) -> None:
        state = svc.get_state("tenant-1")
        assert state.tenant_id == "tenant-1"
        assert state.monthly_credit_cap == 500
        assert state.credits_used == 0
        assert state.paused is False

    def test_returns_existing_row(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(used=120)
        state = svc.get_state("tenant-1")
        assert state.credits_used == 120
        assert state.remaining == 380


class TestTryCharge:
    def test_charges_within_cap(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(used=100)
        new_state = svc.try_charge(tenant_id="tenant-1", credits=50)
        assert new_state.credits_used == 150
        assert fake_db["tenant-1"]["credits_used"] == 150

    def test_raises_when_over_cap(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(used=480)
        with pytest.raises(svc.QuotaExceeded) as exc:
            svc.try_charge(tenant_id="tenant-1", credits=80)
        assert exc.value.credits_used == 480
        assert exc.value.monthly_credit_cap == 500
        assert exc.value.requested == 80

    def test_raises_when_paused(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(paused=True, paused_reason="manual review")
        with pytest.raises(svc.TenantPaused) as exc:
            svc.try_charge(tenant_id="tenant-1", credits=10)
        assert "manual review" in exc.value.paused_reason

    def test_negative_credits_rejected(self, fake_db) -> None:
        with pytest.raises(ValueError):
            svc.try_charge(tenant_id="tenant-1", credits=-1)


class TestRefund:
    def test_refund_decreases_credits_used(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(used=200)
        new_state = svc.refund(tenant_id="tenant-1", credits=80)
        assert new_state.credits_used == 120

    def test_refund_clamped_to_zero(self, fake_db) -> None:
        fake_db["tenant-1"] = _row(used=10)
        new_state = svc.refund(tenant_id="tenant-1", credits=50)
        assert new_state.credits_used == 0


class TestPeriodRollover:
    def test_old_period_resets_credits_used(self, fake_db) -> None:
        # Set period_start to two months ago.
        old_period = date.today().replace(day=1)
        # Move it back ~60 days.
        if old_period.month >= 3:
            old_period = old_period.replace(month=old_period.month - 2)
        else:
            old_period = old_period.replace(year=old_period.year - 1, month=old_period.month + 10)
        fake_db["tenant-1"] = _row(used=400, period_start=old_period.isoformat())

        state = svc.get_state("tenant-1")
        assert state.credits_used == 0
        assert state.period_start == date.today().replace(day=1)
