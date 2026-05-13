"""Pydantic schemas for the Higgsfield video render endpoint.

Used by [src/api/routes/video_render.py](../routes/video_render.py).
"""

from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator

# Models the agent will accept. Keep tight — anything outside this list is
# rejected at the API edge so we never spend credits on an unknown model.
VideoModel = Literal[
    "veo3_1",
    "veo3_1_lite",
    "kling3_0",
    "seedance1_5",
    "wan",
    "marketing_studio_video",
]

AspectRatio = Literal["9:16", "16:9", "1:1"]
Quality = Literal["basic", "standard", "high"]


class VideoRenderRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000, description="Text prompt for the video model.")
    model: VideoModel = "veo3_1"
    aspect_ratio: AspectRatio = "9:16"
    duration: int = Field(default=8, ge=1, le=60, description="Duration in seconds.")
    quality: Quality = "basic"
    image_url: Optional[str] = Field(
        default=None,
        max_length=2048,
        description="Optional public URL for image-to-video. Downloaded server-side, never passed as a URL to the CLI.",
    )
    soul_id_name: Optional[str] = Field(
        default=None,
        max_length=128,
        description="Display name of a previously-trained Soul ID for this tenant. Resolved to higgsfield_id server-side.",
    )
    dry_run: bool = Field(default=False, description="If true, only return the cost quote; do not generate.")

    @field_validator("prompt")
    @classmethod
    def _strip_prompt(cls, v: str) -> str:
        return v.strip()


class VideoRenderResponse(BaseModel):
    job_id: Optional[str] = None
    output_url: Optional[str] = None
    credits_quoted: int
    credits_charged: Optional[int] = None
    credits_remaining: int
    model: VideoModel
    duration_seconds: int
    audit_id: int
    dry_run: bool = False


class VideoRenderError(BaseModel):
    error: str
    message: str
    credits_used: Optional[int] = None
    monthly_credit_cap: Optional[int] = None
    paused_reason: Optional[str] = None
