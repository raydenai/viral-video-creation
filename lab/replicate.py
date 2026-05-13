#!/usr/bin/env python3
"""Replicate a viral video — URL → analysis → shotlist.

Takes a TikTok / Reels / YouTube Shorts URL, downloads the video, extracts
keyframes, runs Claude Vision to extract the structural pattern (hook
archetype, beat pacing, visual style, pacing rhythm), and emits a
``stories/replications/<source-id>/shotlist.yaml`` ready to feed back into
``produce-story.sh`` style rendering with our character / niche substituted.

This is **differentiator D3** in our strategic plan — no other public
Higgsfield repo has it. UGC-clone tools (Pollo, Vuela) clone aesthetics but
not character; UGC-ad tools (Arcads, Creatify) don't trend-clone. Combining
both behind a Soul-ID-respecting template system is novel.

Pipeline:
  1. yt-dlp → local mp4
  2. ffprobe → duration, fps, dimensions
  3. ffmpeg → keyframes at 3fps (one frame every ~333ms)
  4. Claude Vision → structural analysis JSON
  5. emit shotlist.yaml from analysis (5-beat scaffold)
  6. archive everything to stories/replications/<source-id>/

Usage::

    # Replicate a TikTok URL into a shotlist
    ./venv/bin/python projects/viral-video-creation/lab/replicate.py \\
        --url https://www.tiktok.com/@example/video/1234567890 \\
        --niche cabinet-maker

    # Just download + extract frames; skip the AI analysis
    ./venv/bin/python projects/viral-video-creation/lab/replicate.py \\
        --url ... --no-analyze

    # Use a different framework as the target (default: hook-story)
    ./venv/bin/python projects/viral-video-creation/lab/replicate.py \\
        --url ... --target-framework transformation

The output shotlist.yaml is meant to be reviewed and tweaked before rendering.
This is a **starting point**, not a finished prompt.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
REPLICATIONS_DIR = LAB_ROOT / "stories" / "replications"
ANTHROPIC_MODEL = "claude-sonnet-4-6"
KEYFRAME_FPS = 3  # ~one frame every 333ms — captures hook moments without overwhelming context
MAX_FRAMES_TO_ANALYZE = 12  # bound the Claude call


# ---------------------------------------------------------------------------
# Tool checks
# ---------------------------------------------------------------------------


def _require(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        raise SystemExit(f"✗ required binary '{binary}' not found on PATH")
    return path


# ---------------------------------------------------------------------------
# Step 1: yt-dlp download
# ---------------------------------------------------------------------------


def _safe_id_from_url(url: str) -> str:
    """Extract a stable identifier from a video URL for our directory naming."""
    # Try TikTok/Reels/Shorts id patterns
    for pattern in (
        r"tiktok\.com/.*/video/(\d+)",
        r"instagram\.com/(?:reel|p)/([A-Za-z0-9_-]+)",
        r"youtube\.com/shorts/([A-Za-z0-9_-]+)",
        r"youtu\.be/([A-Za-z0-9_-]+)",
    ):
        m = re.search(pattern, url)
        if m:
            return m.group(1)
    # Fallback: hash-ish slug from the URL itself
    return re.sub(r"[^A-Za-z0-9]", "", url)[-16:] or "unknown"


def download_video(url: str, dest_dir: Path) -> Path:
    yt_dlp = _require("yt-dlp")
    dest_dir.mkdir(parents=True, exist_ok=True)
    out_template = dest_dir / "source.%(ext)s"
    print(f"  ⏳ yt-dlp download → {dest_dir.relative_to(LAB_ROOT.parent)}/")
    result = subprocess.run(  # noqa: S603 (binary resolved via shutil.which)
        [yt_dlp, "--no-playlist", "--quiet", "-o", str(out_template), url],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"✗ yt-dlp failed: {result.stderr.strip()[:500]}")
    # Find what yt-dlp actually wrote (extension varies)
    candidates = list(dest_dir.glob("source.*"))
    if not candidates:
        raise SystemExit(f"✗ yt-dlp succeeded but no source.* file in {dest_dir}")
    return candidates[0]


# ---------------------------------------------------------------------------
# Step 2: ffprobe metadata
# ---------------------------------------------------------------------------


def probe_video(path: Path) -> dict:
    ffprobe = _require("ffprobe")
    result = subprocess.run(  # noqa: S603
        [
            ffprobe, "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate,duration,nb_frames",
            "-show_entries", "format=duration",
            "-of", "json",
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"✗ ffprobe failed: {result.stderr}")
    data = json.loads(result.stdout)
    stream = data.get("streams", [{}])[0]
    fmt = data.get("format", {})
    duration = float(stream.get("duration") or fmt.get("duration") or 0)
    fps_raw = stream.get("r_frame_rate", "30/1")
    try:
        num, den = fps_raw.split("/")
        fps = float(num) / float(den) if float(den) else 30.0
    except (ValueError, ZeroDivisionError):
        fps = 30.0
    return {
        "width": int(stream.get("width") or 0),
        "height": int(stream.get("height") or 0),
        "fps": fps,
        "duration_seconds": duration,
        "aspect_ratio": "9:16" if int(stream.get("height", 0)) > int(stream.get("width", 0)) else "16:9",
    }


# ---------------------------------------------------------------------------
# Step 3: ffmpeg keyframe extraction
# ---------------------------------------------------------------------------


def extract_keyframes(source: Path, frames_dir: Path, *, fps: float = KEYFRAME_FPS) -> list[Path]:
    ffmpeg = _require("ffmpeg")
    frames_dir.mkdir(parents=True, exist_ok=True)
    print(f"  ⏳ ffmpeg keyframe extraction at {fps}fps...")
    result = subprocess.run(  # noqa: S603
        [
            ffmpeg, "-y",
            "-loglevel", "error",
            "-i", str(source),
            "-vf", f"fps={fps}",
            "-q:v", "2",
            str(frames_dir / "frame-%03d.jpg"),
        ],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"✗ ffmpeg keyframe extraction failed: {result.stderr}")
    return sorted(frames_dir.glob("frame-*.jpg"))


# ---------------------------------------------------------------------------
# Step 4: Claude Vision structural analysis
# ---------------------------------------------------------------------------


VISION_SYSTEM = """You are a viral-video reverse-engineer. The user gives you keyframes from a short-form video that performed well. Extract its structural pattern — the underlying scaffold that could be transposed onto a different niche/character while keeping the engine that made it work.

Output STRICT JSON with this shape (no markdown fences):

{
  "summary": "1-sentence what-this-video-is",
  "duration_estimate_seconds": <int>,
  "hook_archetype": "pattern-interrupt|curiosity-gap|loss-aversion|contrast|social-proof",
  "visual_archetype": "visual-surprise|pov-curiosity|pattern-interrupt|stakes|reveal",
  "beats": [
    {
      "name": "hook|setup|tension|turn|payoff (or transformation 5-beat or monologue)",
      "duration_estimate_seconds": <int>,
      "visual_description": "what the camera shows — 1-2 sentences, transposable to another niche",
      "caption_pattern": "the structural shape of the on-screen text or VO — NOT the literal words"
    },
    ...
  ],
  "framework_match": "hook-story|transformation|monologue|proof-stack|other",
  "pacing_notes": "rhythm and cuts — slow-burn vs fast-cut vs build-and-drop",
  "music_implication": "what the music seems to be doing (if audible/visible — leave 'unknown' if not)",
  "transposable_template": "the underlying recipe in 1-2 sentences — what makes this work, ignoring the specific subject"
}

Rules:
- Beats: 3-7 max. Aim for 5.
- 'visual_description' must be SPECIFIC enough to render (mention lighting, framing, motion) but GENERIC enough to swap subjects.
- 'caption_pattern' is the SHAPE not the literal text. e.g. "[curiosity gap with specific number] → [problem reveal] → [authority claim with credentials] → [single number result] → [low-friction CTA verb]"
- DO NOT copy the literal captions/dialog. The output must be transposable to any niche."""


def claude_analyze(frames: list[Path], probe: dict, niche: str | None) -> dict:
    try:
        import anthropic
    except ImportError as exc:
        raise SystemExit("✗ anthropic SDK not installed. `pip install anthropic` in the venv.") from exc
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("✗ ANTHROPIC_API_KEY not set.")

    # Bound the frame count to keep the API call sensible
    sample = frames[:MAX_FRAMES_TO_ANALYZE] if len(frames) > MAX_FRAMES_TO_ANALYZE else frames
    if len(frames) > MAX_FRAMES_TO_ANALYZE:
        # Even-spaced subsample
        step = len(frames) // MAX_FRAMES_TO_ANALYZE
        sample = frames[::step][:MAX_FRAMES_TO_ANALYZE]

    print(f"  ⏳ asking {ANTHROPIC_MODEL} to analyze {len(sample)} keyframes...")

    import base64
    content: list[dict] = []
    for f in sample:
        content.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": "image/jpeg",
                "data": base64.b64encode(f.read_bytes()).decode("ascii"),
            },
        })
    user_text = (
        f"Video specs: {probe['width']}x{probe['height']} @ {probe['fps']:.1f}fps, "
        f"{probe['duration_seconds']:.1f}s, aspect={probe['aspect_ratio']}.\n"
        f"Frames extracted at {KEYFRAME_FPS}fps. Showing {len(sample)} frames in time order."
    )
    if niche:
        user_text += f"\nTarget niche for transposition: {niche}."
    user_text += "\n\nReturn the analysis JSON only — no markdown fences, no commentary."
    content.append({"type": "text", "text": user_text})

    client = anthropic.Anthropic(api_key=api_key)
    resp = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=2048,
        system=VISION_SYSTEM,
        messages=[{"role": "user", "content": content}],
    )
    text = "".join(b.text for b in resp.content if hasattr(b, "text")).strip()
    # Strip accidental markdown fences just in case
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"✗ Claude returned non-JSON analysis: {exc}\n\n{text[:1000]}") from exc


# ---------------------------------------------------------------------------
# Step 5: shotlist.yaml emission
# ---------------------------------------------------------------------------


def emit_shotlist(*, analysis: dict, target_framework: str, niche: str | None, output_path: Path, source_url: str) -> None:
    style_anchor = (
        "Cinematic 35mm, naturalistic film grain, shallow depth of field, "
        "photoreal documentary feel. Vertical 9:16 framing."
    )
    lines: list[str] = []
    lines.append(f"# Auto-generated by lab/replicate.py from {source_url}")
    lines.append(f"# Generated at {datetime.now().isoformat()}")
    lines.append("# REVIEW + EDIT before rendering. This is a starting point, not a finished prompt.")
    lines.append("")
    lines.append(f"slug: replication-{analysis.get('framework_match', target_framework)}")
    lines.append(f"framework: {analysis.get('framework_match') or target_framework}")
    lines.append(f"source_url: {source_url}")
    lines.append(f"niche: {niche or 'unspecified'}")
    lines.append(f"aspect: \"{analysis.get('aspect_ratio', '9:16')}\"")
    lines.append("model: veo3_1")
    lines.append("quality: basic")
    lines.append("")
    lines.append(f"# Hook archetype (psychological): {analysis.get('hook_archetype', 'unknown')}")
    lines.append(f"# Visual archetype: {analysis.get('visual_archetype', 'unknown')}")
    lines.append(f"# Pacing: {analysis.get('pacing_notes', 'unknown')}")
    lines.append(f"# Transposable recipe: {analysis.get('transposable_template', 'unknown')}")
    lines.append("")
    lines.append(f"style_anchor: \"{style_anchor}\"")
    lines.append("")
    lines.append("beats:")
    for i, beat in enumerate(analysis.get("beats", []), start=1):
        name = beat.get("name", f"beat-{i}").replace('"', '')
        duration = int(beat.get("duration_estimate_seconds", 6))
        visual = beat.get("visual_description", "").replace('"', '\\"').replace("\n", " ")
        caption_pattern = beat.get("caption_pattern", "").replace('"', '\\"').replace("\n", " ")
        lines.append(f"  - id: {i}")
        lines.append(f"    name: {name}")
        lines.append(f"    duration: {duration}")
        # Multi-line block scalar so prompts can include newlines
        lines.append("    prompt: |")
        for prompt_line in [style_anchor, visual]:
            lines.append(f"      {prompt_line}")
        lines.append(f"    caption_pattern: \"{caption_pattern}\"")
        lines.append("")

    output_path.write_text("\n".join(lines))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Replicate a viral video into a transposable shotlist.")
    parser.add_argument("--url", required=True, help="TikTok / Reels / YouTube Shorts URL.")
    parser.add_argument("--niche", help="Target niche for transposition (e.g. 'cabinet-maker').")
    parser.add_argument("--target-framework", default="hook-story", help="Framework to scaffold output against (default hook-story).")
    parser.add_argument("--no-analyze", action="store_true", help="Just download + extract frames, skip Claude analysis.")
    args = parser.parse_args()

    source_id = _safe_id_from_url(args.url)
    work_dir = REPLICATIONS_DIR / source_id
    frames_dir = work_dir / "frames"

    print(f"\n▶ replicating {args.url}")
    print(f"  source_id: {source_id}")
    print(f"  work dir: {work_dir.relative_to(LAB_ROOT.parent)}/")

    # 1. Download
    source_video = download_video(args.url, work_dir)
    print(f"  ✓ source: {source_video.relative_to(work_dir.parent)}")

    # 2. Probe
    probe = probe_video(source_video)
    print(f"  ✓ probe: {probe['width']}x{probe['height']} @ {probe['fps']:.1f}fps, {probe['duration_seconds']:.1f}s")

    # 3. Extract keyframes
    frames = extract_keyframes(source_video, frames_dir)
    print(f"  ✓ {len(frames)} keyframes → {frames_dir.relative_to(work_dir.parent)}/")

    # Save the metadata even before analysis
    (work_dir / "source.json").write_text(
        json.dumps({"url": args.url, "source_id": source_id, "probe": probe}, indent=2)
    )

    if args.no_analyze:
        print("\n  --no-analyze set; skipping Claude Vision step.")
        return 0

    # 4. Analyze
    analysis = claude_analyze(frames, probe, args.niche)
    (work_dir / "analysis.json").write_text(json.dumps(analysis, indent=2))
    print(f"  ✓ analysis → {(work_dir / 'analysis.json').relative_to(work_dir.parent)}")
    print(f"\n  framework: {analysis.get('framework_match', '?')}")
    print(f"  hook: {analysis.get('hook_archetype', '?')} / visual: {analysis.get('visual_archetype', '?')}")
    print(f"  beats: {len(analysis.get('beats', []))}")

    # 5. Emit shotlist
    shotlist_path = work_dir / "shotlist.yaml"
    emit_shotlist(
        analysis=analysis,
        target_framework=args.target_framework,
        niche=args.niche,
        output_path=shotlist_path,
        source_url=args.url,
    )
    print(f"  ✓ shotlist → {shotlist_path.relative_to(work_dir.parent)}")

    print("\n✅ replication complete. Review and edit:")
    print(f"   {shotlist_path}")
    print("\nThen render via the lab tools (compare/batch/render) using the prompt blocks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
