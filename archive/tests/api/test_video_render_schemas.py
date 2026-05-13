"""Schema validation tests for the video render and Soul ID endpoints.

These cover the API edge before the route ever executes — defaults,
length limits, the model whitelist, and image-count enforcement.
"""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from src.api.schemas.video_render import VideoRenderRequest
from src.api.schemas.video_soul_id import (
    MIN_TRAINING_IMAGES,
    SoulIdCreateRequest,
)


class TestVideoRenderRequest:
    def test_defaults(self) -> None:
        req = VideoRenderRequest(prompt="hello")
        assert req.model == "veo3_1"
        assert req.aspect_ratio == "9:16"
        assert req.duration == 8
        assert req.quality == "basic"
        assert req.dry_run is False

    def test_unknown_model_rejected(self) -> None:
        with pytest.raises(ValidationError):
            VideoRenderRequest(prompt="hi", model="sora_unknown")  # type: ignore[arg-type]

    def test_negative_duration_rejected(self) -> None:
        with pytest.raises(ValidationError):
            VideoRenderRequest(prompt="hi", duration=0)

    def test_too_long_duration_rejected(self) -> None:
        with pytest.raises(ValidationError):
            VideoRenderRequest(prompt="hi", duration=120)

    def test_empty_prompt_rejected(self) -> None:
        with pytest.raises(ValidationError):
            VideoRenderRequest(prompt="")

    def test_prompt_stripped(self) -> None:
        req = VideoRenderRequest(prompt="   hello world   ")
        assert req.prompt == "hello world"

    def test_marketing_studio_accepted(self) -> None:
        req = VideoRenderRequest(prompt="ugc ad", model="marketing_studio_video")
        assert req.model == "marketing_studio_video"


class TestSoulIdCreateRequest:
    def _urls(self, n: int) -> list[str]:
        return [f"https://example.com/img{i}.jpg" for i in range(n)]

    def test_minimum_5_images(self) -> None:
        req = SoulIdCreateRequest(display_name="Founder", image_urls=self._urls(MIN_TRAINING_IMAGES))
        assert req.display_name == "Founder"
        assert len(req.image_urls) == 5

    def test_under_5_rejected(self) -> None:
        with pytest.raises(ValidationError):
            SoulIdCreateRequest(display_name="Founder", image_urls=self._urls(4))

    def test_over_20_rejected(self) -> None:
        with pytest.raises(ValidationError):
            SoulIdCreateRequest(display_name="Founder", image_urls=self._urls(21))

    def test_empty_display_name_rejected(self) -> None:
        with pytest.raises(ValidationError):
            SoulIdCreateRequest(display_name="", image_urls=self._urls(5))

    def test_display_name_stripped(self) -> None:
        req = SoulIdCreateRequest(display_name="  Sarah  ", image_urls=self._urls(5))
        assert req.display_name == "Sarah"
