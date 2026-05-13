"""Pydantic schemas for the Higgsfield Soul ID training endpoints.

Used by [src/api/routes/video_soul_id.py](../routes/video_soul_id.py).
"""

from __future__ import annotations

from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator

SoulIdStatus = Literal["training", "ready", "failed"]

MIN_TRAINING_IMAGES = 5
MAX_TRAINING_IMAGES = 20


class SoulIdCreateRequest(BaseModel):
    display_name: str = Field(min_length=1, max_length=128)
    image_urls: list[str] = Field(
        min_length=MIN_TRAINING_IMAGES,
        max_length=MAX_TRAINING_IMAGES,
        description="At least 5 publicly-fetchable headshot URLs. Worker downloads them locally before invoking the CLI.",
    )

    @field_validator("display_name")
    @classmethod
    def _strip_name(cls, v: str) -> str:
        return v.strip()


class SoulIdRecord(BaseModel):
    id: str
    display_name: str
    status: SoulIdStatus
    higgsfield_id: Optional[str] = None
    error: Optional[str] = None
    created_at: datetime
    ready_at: Optional[datetime] = None


class SoulIdCreateResponse(BaseModel):
    record: SoulIdRecord
    estimated_completion_seconds: int = 600


class SoulIdListResponse(BaseModel):
    soul_ids: list[SoulIdRecord]
