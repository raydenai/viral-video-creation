"""Unit tests for soul_id_service.

Mocks the supabase client and the worker spawn to verify only the orchestration
logic — record creation, duplicate-name rejection, and worker dispatch.
"""

from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock, patch

import pytest

from src.services import soul_id_service


class _FakeQuery:
    def __init__(self, store: dict[str, list[dict[str, Any]]]):
        self._store = store
        self._filters: dict[str, Any] = {}
        self._mode: str | None = None
        self._payload: dict[str, Any] | None = None

    def select(self, *_args: Any, **_kw: Any) -> "_FakeQuery":
        self._mode = "select"
        return self

    def insert(self, payload: dict[str, Any]) -> "_FakeQuery":
        self._mode = "insert"
        self._payload = payload
        return self

    def update(self, payload: dict[str, Any]) -> "_FakeQuery":
        self._mode = "update"
        self._payload = payload
        return self

    def eq(self, key: str, value: Any) -> "_FakeQuery":
        self._filters[key] = value
        return self

    def order(self, *_args: Any, **_kw: Any) -> "_FakeQuery":
        return self

    def execute(self) -> Any:
        rows = self._store.setdefault("tenant_soul_ids", [])
        if self._mode == "insert":
            new_row = {
                "id": f"rec-{len(rows) + 1}",
                "created_at": "2026-05-08T00:00:00Z",
                "ready_at": None,
                "higgsfield_id": None,
                "error": None,
                **(self._payload or {}),
            }
            rows.append(new_row)
            return MagicMock(data=[new_row])
        if self._mode == "select":
            matched = [
                r
                for r in rows
                if all(r.get(k) == v for k, v in self._filters.items())
            ]
            return MagicMock(data=matched)
        if self._mode == "update":
            for r in rows:
                if all(r.get(k) == v for k, v in self._filters.items()):
                    r.update(self._payload or {})
            return MagicMock(data=[])
        raise AssertionError(f"unknown mode {self._mode}")


class _FakeClient:
    def __init__(self, store: dict[str, list[dict[str, Any]]]):
        self._store = store

    def table(self, _name: str) -> _FakeQuery:
        return _FakeQuery(self._store)


@pytest.fixture
def fake_db():
    store: dict[str, list[dict[str, Any]]] = {}
    client = _FakeClient(store)
    with patch.object(soul_id_service, "get_supabase_service_client", return_value=client):
        yield store


@pytest.fixture
def no_worker_spawn():
    """Block actual thread/worker dispatch during service tests."""
    with patch.object(soul_id_service, "_spawn_training_worker") as mock:
        yield mock


class TestCreateTrainingRecord:
    def test_inserts_training_row(self, fake_db, no_worker_spawn) -> None:
        record = soul_id_service.create_training_record(
            tenant_id="tenant-1",
            user_id="user-1",
            display_name="Founder",
            image_urls=[f"https://x/i{i}.jpg" for i in range(5)],
        )
        assert record["status"] == "training"
        assert record["display_name"] == "Founder"
        no_worker_spawn.assert_called_once()
        # Worker should be invoked with the right args.
        kwargs = no_worker_spawn.call_args.kwargs
        assert kwargs["display_name"] == "Founder"
        assert len(kwargs["image_urls"]) == 5

    def test_under_five_images_raises(self, fake_db, no_worker_spawn) -> None:
        with pytest.raises(soul_id_service.InvalidImageCount):
            soul_id_service.create_training_record(
                tenant_id="tenant-1",
                user_id="user-1",
                display_name="Founder",
                image_urls=["a", "b"],
            )
        no_worker_spawn.assert_not_called()

    def test_duplicate_name_raises(self, fake_db, no_worker_spawn) -> None:
        # Pre-seed a row with the same display_name.
        fake_db["tenant_soul_ids"] = [
            {
                "id": "existing",
                "tenant_id": "tenant-1",
                "display_name": "Founder",
                "status": "ready",
            }
        ]
        with pytest.raises(soul_id_service.DuplicateSoulIdName):
            soul_id_service.create_training_record(
                tenant_id="tenant-1",
                user_id="user-1",
                display_name="Founder",
                image_urls=[f"https://x/i{i}.jpg" for i in range(5)],
            )
        no_worker_spawn.assert_not_called()


class TestMarkRecordTransitions:
    def test_ready_transition(self, fake_db) -> None:
        fake_db["tenant_soul_ids"] = [
            {
                "id": "rec-1",
                "tenant_id": "tenant-1",
                "display_name": "Founder",
                "status": "training",
                "higgsfield_id": None,
                "ready_at": None,
                "error": None,
            }
        ]
        soul_id_service.mark_record_ready(record_id="rec-1", higgsfield_id="hf_x")
        row = fake_db["tenant_soul_ids"][0]
        assert row["status"] == "ready"
        assert row["higgsfield_id"] == "hf_x"
        assert row["ready_at"] is not None

    def test_failed_transition(self, fake_db) -> None:
        fake_db["tenant_soul_ids"] = [
            {
                "id": "rec-1",
                "tenant_id": "tenant-1",
                "display_name": "Founder",
                "status": "training",
                "error": None,
            }
        ]
        soul_id_service.mark_record_failed(record_id="rec-1", error="cli timeout")
        row = fake_db["tenant_soul_ids"][0]
        assert row["status"] == "failed"
        assert row["error"] == "cli timeout"
