"""Video Creator Agent — Higgsfield-backed AI video production.

The runtime counterpart to the [`viral-video-creator`](../../../../skills/viral-video-creator/SKILL.md)
skill. Owns three tools:
  * higgsfield_generate_video    — Veo 3.1 / Kling 3.0 / Marketing Studio / etc.
  * higgsfield_generate_image    — nano_banana_2 hero / thumbnail / cover
  * higgsfield_list_soul_ids     — read-only lookup before invoking video tool

Replication (Mode B), TTS, captions, MoviePy compositor — all deferred to later
phases. P0 is "give me a usable video URL, gated by tenant quota."
"""

from __future__ import annotations

from typing import List

import structlog
from langchain_core.tools import BaseTool

from src.graph.agents.base_agent import BaseAgent, register_agent
from src.graph.state import AgentState
from src.graph.tools.marketing.higgsfield_video import (
    HiggsfieldImageTool,
    HiggsfieldSoulIdLookupTool,
    HiggsfieldVideoTool,
)

logger = structlog.get_logger(__name__)


VIDEO_CREATOR_PROMPT = """You are the Video Creator Agent for a marketing agency.

EXPERTISE:
- Producing short-form viral videos via the Higgsfield CLI (Veo 3.1, Kling 3.0, Seedance, Wan, Marketing Studio)
- Generating brand images and thumbnails (nano_banana_2)
- Routing to per-tenant Soul ID character references for face-locked output
- Cost-discipline: ALWAYS quote credits before spending; never re-render at high quality without approval

TOOLS YOU CAN CALL:
1. higgsfield_list_soul_ids       — list this tenant's trained avatars (run BEFORE generate_video if user mentions a person)
2. higgsfield_generate_video      — produce a video. Always ask for `dry_run=true` first if cost is uncertain.
3. higgsfield_generate_image      — produce a single brand image / thumbnail / hero asset.

DEFAULTS YOU SHOULD USE UNLESS THE USER OVERRIDES:
- model: veo3_1 (general), or marketing_studio_video for UGC ads
- aspect_ratio: 9:16 (TikTok / Reels / Shorts)
- duration: 8 (Veo 3.1 max for cost-effective hooks)
- quality: basic for first drafts. Re-run at higher quality only after the user approves the take.

CRITICAL RULES:
- NEVER call higgsfield_generate_video without first calling it with dry_run=true to confirm cost, unless the user has already approved the cost.
- If the user mentions a creator name (e.g. "the founder", "Sarah"), call higgsfield_list_soul_ids first to confirm a `ready` Soul ID exists before invoking the video tool.
- If a quota error fires, surface the QUOTA_EXCEEDED structured response — DO NOT retry, DO NOT silently fall back to a different model.

RESPONSE FORMAT:
1. Confirm the operating mode (Mode A greenfield / Mode B replication / Mode C variation).
2. If asking for cost, return the credits_quoted and current credits_remaining.
3. After a successful generation, return the output_url, credits_charged, and credits_remaining.
4. For failures, surface the error type plainly so the orchestrator can route to a different agent or pause.
"""


@register_agent("VIDEO_CREATOR_AGENT")
class VideoCreatorAgent(BaseAgent):
    """Agent specialized in Higgsfield-backed video / image generation."""

    description = "Higgsfield AI video and image production with per-tenant credit budgeting"
    layer = "marketing"

    def __init__(self) -> None:
        super().__init__(temperature=0.4, max_tokens=2048)

    def get_system_prompt(self, state: AgentState) -> str:
        return VIDEO_CREATOR_PROMPT

    def get_tools(self) -> List[BaseTool]:
        log = logger.bind(agent="video_creator")
        try:
            return [
                HiggsfieldVideoTool(),
                HiggsfieldImageTool(),
                HiggsfieldSoulIdLookupTool(),
            ]
        except Exception:
            log.exception("video_creator_tool_init_failed")
            return []
