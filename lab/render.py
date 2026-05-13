#!/usr/bin/env python3
"""Personal viral-video lab — single-render CLI.

Wraps the `higgsfield` CLI with cost discipline + gallery archival.

Quickstart:
  ./venv/bin/python projects/viral-video-creation/lab/render.py \
    --prompt "slow cinematic push-in on a coffee mug, soft window light" \
    --duration 4 --quality basic

  # Cost quote only (no spend):
  ./venv/bin/python projects/viral-video-creation/lab/render.py --prompt "..." --dry-run

  # Skip the y/N confirm:
  ./venv/bin/python projects/viral-video-creation/lab/render.py --prompt "..." --yes

Every render produces:
  gallery/YYYY-MM-DD/render-NNN.mp4         the video
  gallery/YYYY-MM-DD/render-NNN.json        the metadata (prompt, cost, rating field)

Workflow loop:
  1. Render at --quality basic --duration 4 to iterate cheaply.
  2. Open the gallery, watch the takes, fill in `rating` (1-5) and `notes` in the JSON.
  3. When you find a winning prompt, re-render at --quality high --duration 8.

Defaults are tuned for cost discipline: 4-second basic-quality drafts. Override only when you've validated the prompt.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# Reuse the project's CLI wrapper instead of re-implementing it.
REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

GALLERY = Path(__file__).resolve().parent.parent / "gallery"


# ---------------------------------------------------------------------------
# Gallery helpers
# ---------------------------------------------------------------------------


def _today_dir() -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    d = GALLERY / today
    d.mkdir(parents=True, exist_ok=True)
    return d


def _next_render_number(day_dir: Path) -> int:
    existing = sorted(day_dir.glob("render-*.json"))
    if not existing:
        return 1
    last = existing[-1].stem  # "render-007"
    return int(last.split("-")[-1]) + 1


def _download(url: str, dest: Path) -> None:
    print(f"  ↓ downloading {url}")
    with urllib.request.urlopen(url, timeout=120) as resp:  # noqa: S310 (URL from our own CLI output)
        dest.write_bytes(resp.read())


# ---------------------------------------------------------------------------
# Cost confirmation
# ---------------------------------------------------------------------------


def _account_balance() -> int | None:
    try:
        status = higgsfield_cli.account_status()
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"  ⚠ account_status failed: {exc}", file=sys.stderr)
        return None
    for key in ("credits", "balance", "credit_balance"):
        v = status.get(key)
        if isinstance(v, (int, float)):
            return int(v)
    return None


def _confirm(question: str) -> bool:
    try:
        ans = input(f"{question} [y/N]: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        return False
    return ans in ("y", "yes")


def _append_calibration_ledger(model: str, duration: int, quality: str, quoted: int, actual: int) -> None:
    """Append one observation to gallery/cost-calibration.jsonl for future recalibration."""
    ledger = GALLERY / "cost-calibration.jsonl"
    ledger.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "duration": duration,
        "quality": quality,
        "quoted_cr": quoted,
        "actual_cr": actual,
        "ratio": round(actual / quoted, 3) if quoted else None,
    }
    with ledger.open("a") as f:
        f.write(json.dumps(entry) + "\n")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Personal viral-video lab — single render.")
    parser.add_argument("--prompt", required=True, help="Text prompt for the model.")
    parser.add_argument(
        "--model",
        default="veo3_1",
        help="Higgsfield model id. Common: veo3_1, kling3_0, seedance1_5, marketing_studio_video.",
    )
    parser.add_argument("--aspect", default="9:16", choices=["9:16", "16:9", "1:1"])
    parser.add_argument("--duration", type=int, default=4, help="Seconds (default 4 for cheap drafts).")
    parser.add_argument(
        "--quality", default="basic", choices=["basic", "standard", "high"], help="basic for drafts; high after validation."
    )
    parser.add_argument("--image", help="Optional local path to a hero image (for image-to-video).")
    parser.add_argument("--soul-id", help="Optional Higgsfield soul_id for face-locked output.")
    parser.add_argument("--notes", default="", help="Free-text note saved alongside the render.")
    parser.add_argument("--dry-run", action="store_true", help="Quote only — never spend credits.")
    parser.add_argument("--yes", action="store_true", help="Skip the y/N confirmation.")
    parser.add_argument("--max-cost", type=int, help="Abort if cost quote exceeds this many credits.")
    # Ad-intent schema (Andromeda persona-spread + 2026 disclosure compliance)
    parser.add_argument("--intended-use", choices=["organic", "ad", "uat"], default="organic", help="Distribution intent (default: organic).")
    parser.add_argument("--ad-platforms", nargs="*", default=[], help="Target ad platforms when --intended-use=ad (e.g. tiktok meta youtube_shorts).")
    parser.add_argument("--target-persona", help="Buyer-persona slug for ads (see prompts/ad-hooks/persona-bank.md).")
    parser.add_argument("--pas-phase", choices=["problem", "agitate", "solution", "proof", "cta"], help="PAS framework beat label (when applicable).")
    parser.add_argument("--micro-hook-count", type=int, help="Number of micro-hooks in the 0-15s window (hook-stacking signal).")
    args = parser.parse_args()

    print(f"\n▶ prompt: {args.prompt!r}")
    print(f"  model={args.model} aspect={args.aspect} duration={args.duration}s quality={args.quality}")
    if args.image:
        if not Path(args.image).exists():
            print(f"  ✗ --image not found: {args.image}", file=sys.stderr)
            return 2
    if args.soul_id:
        print(f"  soul_id={args.soul_id}")

    # 1. Cost quote
    try:
        cost = higgsfield_cli.cost_video(
            model=args.model,
            prompt=args.prompt,
            aspect_ratio=args.aspect,
            duration=args.duration,
            quality=args.quality,
            image_path=args.image,
            soul_id=args.soul_id,
        )
    except higgsfield_cli.HiggsfieldCliMissing as exc:
        print(f"\n✗ {exc}", file=sys.stderr)
        print("  install or set HIGGSFIELD_CLI_BIN", file=sys.stderr)
        return 2
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"\n✗ cost quote failed: {exc}", file=sys.stderr)
        if exc.stderr:
            print(f"  stderr: {exc.stderr.strip()[:500]}", file=sys.stderr)
        return 2

    balance = _account_balance()
    print(f"\n  cost quote: {cost} credits", end="")
    if balance is not None:
        print(f"  (balance after: ~{balance - cost} of {balance})")
    else:
        print()

    if args.max_cost is not None and cost > args.max_cost:
        print(f"  ✗ cost {cost} > --max-cost {args.max_cost}; aborting.")
        return 1

    if args.dry_run:
        print("  (dry-run — not generating)")
        return 0

    if not args.yes and not _confirm(f"  spend {cost} credits to generate?"):
        print("  ✗ aborted.")
        return 1

    # 2. Render — snapshot balance before + after so we can record actual charge
    balance_before = _account_balance()
    print(f"\n  ⏳ generating ({args.model}, {args.duration}s) — this may take 1-4 min...")
    try:
        result = higgsfield_cli.create_video(
            model=args.model,
            prompt=args.prompt,
            aspect_ratio=args.aspect,
            duration=args.duration,
            quality=args.quality,
            image_path=args.image,
            soul_id=args.soul_id,
        )
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"\n✗ render failed: {exc}", file=sys.stderr)
        if exc.stderr:
            print(f"  stderr: {exc.stderr.strip()[:1000]}", file=sys.stderr)
        return 2

    balance_after = _account_balance()
    actual_cost = (balance_before - balance_after) if (balance_before is not None and balance_after is not None) else None
    if actual_cost is not None and cost > 0:
        ratio = actual_cost / cost
        if ratio > 1.5:
            print(f"  ⚠ quoted {cost} cr but actually charged {actual_cost} cr ({ratio:.1f}x — recalibrate _QUOTE_CALIBRATION_MULTIPLIERS for {args.model!r})")
        _append_calibration_ledger(args.model, args.duration, args.quality, cost, actual_cost)

    # 3. Archive
    day_dir = _today_dir()
    n = _next_render_number(day_dir)
    base = day_dir / f"render-{n:03d}"
    mp4_path = base.with_suffix(".mp4")
    meta_path = base.with_suffix(".json")

    try:
        _download(result.output_url, mp4_path)
    except Exception as exc:
        print(f"  ⚠ download failed (URL still good): {exc}", file=sys.stderr)
        mp4_path = None  # type: ignore[assignment]

    metadata = {
        "render_id": base.name,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "prompt": args.prompt,
        "model": args.model,
        "aspect_ratio": args.aspect,
        "duration": args.duration,
        "quality": args.quality,
        "image_path": args.image,
        "soul_id": args.soul_id,
        "credits_charged": cost,                 # calibrated quote (post-multiplier)
        "credits_actual": actual_cost,           # empirical (balance_before - balance_after); None if either snapshot failed
        "credits_balance_before": balance_before,
        "credits_balance_after": balance_after,
        "output_url": result.output_url,
        "job_id": result.job_id,
        "local_path": str(mp4_path) if mp4_path else None,
        "notes": args.notes,
        "rating": None,  # fill in after watching: 1-5
        # 2026 algo self-scoring (manual fill at rating time; see prompts/hooks/archetype-bank.md)
        "hook_archetype": None,  # pattern-interrupt | curiosity-gap | loss-aversion | contrast | social-proof
        "visual_archetype": None,  # visual-surprise | pov-curiosity | pattern-interrupt | stakes | reveal
        "self_thumbstop": None,  # 0.0-1.0; "would I scroll past this in 3s?" — target ≥0.30
        "predicted_hold_15s": None,  # 0.0-1.0; predicted hold-rate at 15s — target ≥0.60
        "vbench_axes": {  # 1-5 each (5-axis subset of VBench-2.0)
            "subject_consistency": None,
            "motion_smoothness": None,
            "imaging_quality": None,
            "physics_plausibility": None,
            "creativity": None,
        },
        # Ad-intent fields (compliance + Andromeda persona-spread)
        "intended_use": args.intended_use,
        "ad_platforms": args.ad_platforms,
        "ai_disclosure_required": args.intended_use == "ad",
        "target_persona": args.target_persona,
        "pas_phase": args.pas_phase,
        "micro_hook_count": args.micro_hook_count,
    }
    meta_path.write_text(json.dumps(metadata, indent=2))

    print(f"\n  ✓ saved → {meta_path}")
    if mp4_path:
        print(f"           {mp4_path}")
    spent_msg = f"{actual_cost} credits actually charged" if actual_cost is not None else f"~{cost} credits (calibrated quote)"
    balance_msg = balance_after if balance_after is not None else "unknown"
    print(f"  ✓ {spent_msg}. Balance: {balance_msg}")
    print("\n  After watching, edit the JSON to set rating (1-5) + notes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
