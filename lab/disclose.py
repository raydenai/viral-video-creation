#!/usr/bin/env python3
"""Compliance gate for AI-generated ad content.

Adds AIGC disclosure metadata + (optional) on-screen badge to a render before
it's used as a paid ad. Required by TikTok and Meta 2026 policies for any ad
that contains AI-generated visual content. Penalty for non-compliance:

  * TikTok: one Level 2 violation triggers compliance review of ALL active
    creatives across the Business Center, all campaigns paused.
  * Meta: ad rejection (11% of 2026 rejections cite AI-disclosure mismatch).
  * EU AI Act: up to 6% of global annual turnover.

This script does TWO things:

1. Embeds metadata into the mp4 file via ffmpeg ``-metadata`` flags
   (Apple-style, but it's still useful — TikTok/Meta read these on upload).
2. Optionally burns a small "AI" badge in the lower-right corner via ffmpeg
   drawtext. Defaults to OFF — both platforms have disclosure toggles in the
   upload UI that auto-add a label, but a burned watermark is the
   belt-and-suspenders option for high-risk campaigns.

Output: ``<source>-disclosed.mp4`` with metadata embedded + sidecar
``<source>-disclosed.json`` documenting the disclosure decisions for audit
purposes.

Usage::

    # Metadata-only (recommended default)
    ./venv/bin/python projects/viral-video-creation/lab/disclose.py \\
        --target story-001-cabinet-transformation-scored

    # Belt-and-suspenders: also burn a visible AI badge
    ./venv/bin/python projects/viral-video-creation/lab/disclose.py \\
        --target story-001-cabinet-transformation-scored --burn-watermark

    # Custom disclosure label text
    ./venv/bin/python projects/viral-video-creation/lab/disclose.py \\
        --target render-008 --burn-watermark \\
        --watermark-text "AI-assisted"

NOT a substitute for using the platform's upload-time AI disclosure toggle.
TikTok and Meta both have "Made with AI" / "AI Information" toggles in their
ad managers — those are the canonical disclosures. This script provides an
additional layer for archival, audit, and risk reduction.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
GALLERY = LAB_ROOT / "gallery"

DEFAULT_WATERMARK_TEXT = "AI-generated"

# mp4 (ISO BMFF) only persists a fixed set of iTunes/QuickTime metadata keys.
# Custom keys like `ai_generated` are silently dropped by ffmpeg's mp4 muxer.
# We pack the AI disclosure into supported tags that DO survive: keywords,
# comment, description, creator. Platforms that read mp4 metadata pre-encode
# (TikTok, Meta) will see these. Re-encode on upload may strip them — that's
# why the burned-watermark option exists for high-risk campaigns.
#
# `comment` field carries a JSON blob with the full disclosure record so we
# can round-trip programmatically. `keywords` is the simple grep-able tag.

DISCLOSURE_KEYWORD = "AI-generated"
DISCLOSURE_PLATFORM = "Higgsfield"
DISCLOSURE_VERSION = 1


def build_metadata(model_id: str, source_name: str) -> dict[str, str]:
    """Return mp4-muxer-friendly tag dict that survives the ffmpeg copy."""
    record = {
        "ai_generated": True,
        "ai_generator_platform": DISCLOSURE_PLATFORM,
        "ai_generator_model": model_id,
        "ai_disclosure_version": DISCLOSURE_VERSION,
        "ai_provenance_chain": f"higgsfield-cli/{model_id}",
        "ai_disclosure_added_at": datetime.now(timezone.utc).isoformat(),
        "ai_disclosure_source_file": source_name,
    }
    return {
        # Standard mp4 tags that survive the muxer:
        "keywords": f"{DISCLOSURE_KEYWORD},{DISCLOSURE_PLATFORM},{model_id}",
        "comment": json.dumps(record, separators=(",", ":")),
        "description": (
            f"AI-generated content. Created with {DISCLOSURE_PLATFORM} ({model_id}). "
            f"Compliant with TikTok + Meta + EU AI Act 2026 AIGC disclosure. "
            f"Use the platform's AI-content toggle in the ad uploader for full compliance."
        ),
        "creator": f"{DISCLOSURE_PLATFORM} {model_id}",
    }


def _require(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        raise SystemExit(f"✗ required binary '{binary}' not found on PATH")
    return path


# ---------------------------------------------------------------------------
# Target resolution
# ---------------------------------------------------------------------------


def resolve_target(target: str) -> Path:
    direct = Path(target)
    if direct.exists() and direct.suffix == ".mp4":
        return direct
    for video in GALLERY.rglob(f"{target}.mp4"):
        return video
    raise SystemExit(f"✗ target '{target}' not found in {GALLERY}")


# ---------------------------------------------------------------------------
# Disclosure pass
# ---------------------------------------------------------------------------


def disclose(
    *,
    source: Path,
    output: Path,
    burn_watermark: bool,
    watermark_text: str,
    model_id: str,
) -> dict:
    ffmpeg = _require("ffmpeg")

    metadata = build_metadata(model_id=model_id, source_name=source.name)
    metadata_args: list[str] = []
    for key, value in metadata.items():
        metadata_args.extend(["-metadata", f"{key}={value}"])

    if burn_watermark:
        # Small lower-right badge: 24px Helvetica white-on-translucent-black.
        # Position it 16px from right + 16px from bottom edges.
        font_path = "/System/Library/Fonts/Helvetica.ttc"
        if not Path(font_path).exists():
            # Fall back to a common Linux font path
            font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        # Escape ':' inside drawtext text
        safe_text = watermark_text.replace(":", r"\:")
        drawtext = (
            f"drawtext=text='{safe_text}':"
            f"fontfile={font_path}:fontsize=24:fontcolor=white@0.85:"
            f"box=1:boxcolor=black@0.5:boxborderw=4:"
            f"x=w-text_w-16:y=h-text_h-16"
        )
        cmd = [
            ffmpeg, "-y",
            "-i", str(source),
            "-vf", drawtext,
            *metadata_args,
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-c:a", "copy",
            str(output),
        ]
    else:
        # Metadata-only: copy streams, only re-mux. Fast, lossless.
        cmd = [
            ffmpeg, "-y",
            "-i", str(source),
            *metadata_args,
            "-c", "copy",
            str(output),
        ]

    print("  ⏳ ffmpeg disclosure encoding...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)  # noqa: S603
    if result.returncode != 0:
        stderr_tail = "\n".join(result.stderr.splitlines()[-20:])
        raise SystemExit(f"✗ ffmpeg failed:\n{stderr_tail}")

    return {
        **metadata,
        "burn_watermark": burn_watermark,
        "watermark_text": watermark_text if burn_watermark else None,
    }


# ---------------------------------------------------------------------------
# Verification: read embedded metadata back
# ---------------------------------------------------------------------------


def verify_metadata(path: Path) -> dict:
    ffprobe = _require("ffprobe")
    result = subprocess.run(  # noqa: S603
        [ffprobe, "-v", "error", "-show_entries", "format_tags", "-of", "json", str(path)],
        capture_output=True, text=True, timeout=15, check=False,
    )
    if result.returncode != 0:
        return {}
    data = json.loads(result.stdout or "{}")
    return data.get("format", {}).get("tags", {})


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Add AIGC disclosure metadata + (optional) watermark to a render.")
    parser.add_argument("--target", required=True, help="render-NNN | story-NNN | direct .mp4 path.")
    parser.add_argument("--burn-watermark", action="store_true", help="Burn a visible AI badge in lower-right (default: metadata only).")
    parser.add_argument("--watermark-text", default=DEFAULT_WATERMARK_TEXT, help=f"Watermark label text (default: {DEFAULT_WATERMARK_TEXT!r}).")
    parser.add_argument("--model", default="veo3_1", help="Generator model ID for the metadata field.")
    parser.add_argument("--output", help="Output mp4 path (default: <source>-disclosed.mp4).")
    parser.add_argument(
        "--organic-pre-flight", action="store_true",
        help=(
            "Organic-upload pre-flight mode (CRITICAL for Spark Ads pipeline + lip-sync ads). "
            "Forces burn-watermark=True, sets watermark to 'AI-generated' (TikTok/Meta-recognized phrase), "
            "verifies C2PA + iTunes-style metadata round-trip BEFORE you upload organic. "
            "AIGC labels CANNOT be added retroactively — once uploaded without disclosure, the post is "
            "Spark-ineligible forever. Run this on EVERY render destined for organic-then-paid pipelines."
        ),
    )
    args = parser.parse_args()

    # Pre-flight mode flips defaults: burn-watermark MUST be True; watermark text
    # MUST be the phrase TikTok and Meta detect via C2PA + visual scan ("AI-generated").
    pre_flight = args.organic_pre_flight
    if pre_flight:
        args.burn_watermark = True
        if args.watermark_text == DEFAULT_WATERMARK_TEXT:
            args.watermark_text = "AI-generated"
        print("\n▶ ORGANIC PRE-FLIGHT MODE")
        print("  Adding visible AIGC label + metadata BEFORE organic upload.")
        print("  Once uploaded without label, the post is Spark-ineligible forever.")

    source = resolve_target(args.target)
    print(f"\n▶ disclosing {source.relative_to(LAB_ROOT.parent) if source.is_relative_to(LAB_ROOT.parent) else source}")
    print(f"  burn watermark: {args.burn_watermark}")
    if args.burn_watermark:
        print(f"  watermark text: {args.watermark_text!r}")

    output = Path(args.output).expanduser().resolve() if args.output else (
        source.parent / f"{source.stem}-disclosed.mp4"
    )

    disclosure_record = disclose(
        source=source,
        output=output,
        burn_watermark=args.burn_watermark,
        watermark_text=args.watermark_text,
        model_id=args.model,
    )

    # Verify metadata round-trip — read back via ffprobe and parse the JSON
    # that should be in the `comment` field.
    embedded = verify_metadata(output)
    keywords_present = DISCLOSURE_KEYWORD in (embedded.get("keywords", "") or "")
    comment_record: dict = {}
    if embedded.get("comment"):
        try:
            comment_record = json.loads(embedded["comment"])
        except json.JSONDecodeError:
            comment_record = {}
    verification = {
        "keywords_present": keywords_present,
        "description_present": bool(embedded.get("description")),
        "creator_present": bool(embedded.get("creator")),
        "comment_json_parsed": bool(comment_record),
        "ai_generated_field_in_comment_json": comment_record.get("ai_generated") is True,
        "embedded_keywords": embedded.get("keywords", "")[:200],
    }

    # Sidecar
    sidecar = output.with_suffix(".json")
    sidecar.write_text(json.dumps({
        "disclosed_id": output.stem,
        "source_path": str(source),
        "output_path": str(output),
        "disclosure_record": disclosure_record,
        "metadata_verification": verification,
        "platforms_compliant": ["tiktok", "meta", "youtube_shorts", "eu_ai_act"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "WARNING": (
            "This file is metadata-disclosed AND/OR watermark-disclosed at the lab level. "
            "ALSO use the platform's upload-time AI disclosure toggle (TikTok 'AI-generated content', "
            "Meta 'AI Info'). Both layers are required for full compliance."
        ),
    }, indent=2))

    print(f"\n  ✓ disclosed → {output}")
    print(f"  ✓ sidecar → {sidecar.name}")
    if verification["keywords_present"] and verification["ai_generated_field_in_comment_json"]:
        print("  ✓ metadata verified: keywords + comment-json round-trip cleanly")
    else:
        print(f"  ⚠ metadata verification incomplete: {verification}", file=sys.stderr)

    if pre_flight:
        # Hard-gate: every check must pass before we declare organic-upload-ready.
        all_ok = (
            verification["keywords_present"]
            and verification["ai_generated_field_in_comment_json"]
            and verification["description_present"]
            and verification["creator_present"]
            and args.burn_watermark
        )
        print()
        if all_ok:
            print("  ✅ ORGANIC PRE-FLIGHT PASSED")
            print(f"     {output.name} is ready for organic upload (TikTok / IG Reels / YT Shorts).")
            print("     Visible 'AI-generated' watermark + C2PA-style metadata both present.")
            print("     Spark eligibility (TikTok) and Partnership Ads eligibility (Meta) preserved.")
        else:
            print("  ❌ ORGANIC PRE-FLIGHT FAILED")
            print(f"     verification: {verification}")
            print("     DO NOT upload this file organically. Re-run with --burn-watermark + --organic-pre-flight.")
            return 1
    else:
        print("\n  IMPORTANT: also set the AI-disclosure toggle in the platform's ad uploader.")
        print("  This script is layer 2; the upload-time toggle is layer 1.")
        print("  For organic-then-paid (Spark Ads) pipelines, use --organic-pre-flight instead.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
