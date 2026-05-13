#!/usr/bin/env python3
"""Hook A/B batch — same body, different opening hooks.

The single most useful test in viral video. The hook determines ~80% of
performance; everything else is interchangeable. Render the same body 5x
with 5 different hook strategies and let your gut + retention curves pick.

Usage:
  ./venv/bin/python projects/viral-video-creation/lab/batch.py \
    --body "creator stares into camera, no cuts, hands product to viewer" \
    --hooks-file projects/viral-video-creation/prompts/hooks/starter-pack.txt \
    --duration 4 --quality basic

  # Inline hooks (one per --hook flag):
  ./venv/bin/python projects/viral-video-creation/lab/batch.py --body "..." \
    --hook "Are you still doing X?" --hook "I made $72k in a slow month."

The prompt sent to Higgsfield = `<hook>. <body>` (period join).

Cost discipline:
  * Defaults to --quality basic + --duration 4 → cheap iteration
  * Aborts if total cost exceeds --max-batch-cost (default 200 credits)
  * Confirms total cost once before kicking off the whole batch

After the batch finishes, all renders are tagged with a shared `batch_id`
in their JSON so the gallery can group them.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

GALLERY = Path(__file__).resolve().parent.parent / "gallery"


def _today_dir() -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    d = GALLERY / today
    d.mkdir(parents=True, exist_ok=True)
    return d


def _next_render_number(day_dir: Path) -> int:
    existing = sorted(day_dir.glob("render-*.json"))
    if not existing:
        return 1
    return int(existing[-1].stem.split("-")[-1]) + 1


def _read_hooks(args) -> list[str]:
    hooks: list[str] = []
    if args.hook:
        hooks.extend(args.hook)
    if args.hooks_file:
        path = Path(args.hooks_file)
        if not path.exists():
            print(f"✗ hooks file not found: {path}", file=sys.stderr)
            sys.exit(2)
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                hooks.append(line)
    if not hooks:
        print("✗ no hooks provided. Use --hook (repeatable) or --hooks-file.", file=sys.stderr)
        sys.exit(2)
    return hooks


def _confirm(question: str) -> bool:
    try:
        return input(f"{question} [y/N]: ").strip().lower() in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return False


def _download(url: str, dest: Path) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=120) as resp:  # noqa: S310
            dest.write_bytes(resp.read())
        return True
    except Exception as exc:
        print(f"  ⚠ download failed: {exc}", file=sys.stderr)
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Hook A/B batch — same body, multiple hooks.")
    parser.add_argument("--body", required=True, help="The locked body of the video (everything after the hook).")
    parser.add_argument("--hook", action="append", default=[], help="Inline hook (repeatable).")
    parser.add_argument("--hooks-file", help="File with one hook per line. # comments allowed.")
    parser.add_argument("--model", default="veo3_1_lite", help="Default veo3_1_lite for batch cost economy.")
    parser.add_argument("--aspect", default="9:16", choices=["9:16", "16:9", "1:1"])
    parser.add_argument("--duration", type=int, default=4)
    parser.add_argument("--quality", default="basic", choices=["basic", "standard", "high"])
    parser.add_argument("--max-batch-cost", type=int, default=200, help="Abort if total cost exceeds this.")
    parser.add_argument("--yes", action="store_true", help="Skip the total-cost confirmation.")
    parser.add_argument("--intended-use", choices=["organic", "ad", "uat"], default="organic")
    parser.add_argument("--ad-platforms", nargs="*", default=[])
    parser.add_argument("--target-persona", help="Buyer-persona slug for ads.")
    args = parser.parse_args()

    hooks = _read_hooks(args)
    batch_id = uuid.uuid4().hex[:8]
    print(f"\n▶ batch {batch_id} — {len(hooks)} hooks × 1 body × {args.model} ({args.quality}, {args.duration}s)\n")

    # 1. Quote every variant first so we know the total before spending anything.
    quotes: list[tuple[str, int]] = []
    for hook in hooks:
        prompt = f"{hook}. {args.body}"
        try:
            cost = higgsfield_cli.cost_video(
                model=args.model,
                prompt=prompt,
                aspect_ratio=args.aspect,
                duration=args.duration,
                quality=args.quality,
            )
        except higgsfield_cli.HiggsfieldCliError as exc:
            print(f"  ✗ quote failed for hook {hook!r}: {exc}", file=sys.stderr)
            return 2
        quotes.append((hook, cost))
        print(f"  • [{cost:>3} cr] {hook[:60]}")

    total = sum(c for _, c in quotes)
    print(f"\n  total: {total} credits across {len(quotes)} renders")

    if total > args.max_batch_cost:
        print(f"  ✗ {total} > --max-batch-cost {args.max_batch_cost}. Increase the cap or trim hooks.")
        return 1

    if not args.yes and not _confirm(f"  spend {total} credits on the full batch?"):
        print("  ✗ aborted.")
        return 1

    # 2. Render each. Sleep 2s between to be polite to the CLI rate-limiter.
    day_dir = _today_dir()
    failed: list[str] = []
    for i, (hook, cost) in enumerate(quotes, start=1):
        prompt = f"{hook}. {args.body}"
        print(f"\n  [{i}/{len(quotes)}] generating: {hook[:60]} ...")
        # Snapshot balance before/after so we can record actual cost vs quote
        try:
            balance_before = higgsfield_cli.account_status().get("credits")
        except higgsfield_cli.HiggsfieldCliError:
            balance_before = None
        try:
            result = higgsfield_cli.create_video(
                model=args.model,
                prompt=prompt,
                aspect_ratio=args.aspect,
                duration=args.duration,
                quality=args.quality,
            )
        except higgsfield_cli.HiggsfieldCliError as exc:
            print(f"    ✗ failed: {exc}", file=sys.stderr)
            failed.append(hook)
            continue
        try:
            balance_after = higgsfield_cli.account_status().get("credits")
        except higgsfield_cli.HiggsfieldCliError:
            balance_after = None
        actual_cost = (balance_before - balance_after) if (isinstance(balance_before, (int, float)) and isinstance(balance_after, (int, float))) else None
        if actual_cost is not None and cost > 0 and (actual_cost / cost) > 1.5:
            print(f"    ⚠ quoted {cost} cr but charged {actual_cost} cr (recalibrate _QUOTE_CALIBRATION_MULTIPLIERS for {args.model!r})")

        n = _next_render_number(day_dir)
        base = day_dir / f"render-{n:03d}"
        mp4_path = base.with_suffix(".mp4")
        meta_path = base.with_suffix(".json")

        downloaded = _download(result.output_url, mp4_path)

        meta = {
            "render_id": base.name,
            "batch_id": batch_id,
            "batch_index": i,
            "batch_total": len(quotes),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "hook": hook,
            "body": args.body,
            "prompt": prompt,
            "model": args.model,
            "aspect_ratio": args.aspect,
            "duration": args.duration,
            "quality": args.quality,
            "credits_charged": cost,                  # calibrated quote
            "credits_actual": actual_cost,            # empirical (balance diff)
            "credits_balance_before": balance_before,
            "credits_balance_after": balance_after,
            "output_url": result.output_url,
            "job_id": result.job_id,
            "local_path": str(mp4_path) if downloaded else None,
            "rating": None,
            "notes": "",
            # 2026 algo self-scoring (manual fill at rating time)
            "hook_archetype": None,
            "visual_archetype": None,
            "self_thumbstop": None,
            "predicted_hold_15s": None,
            "vbench_axes": {
                "subject_consistency": None,
                "motion_smoothness": None,
                "imaging_quality": None,
                "physics_plausibility": None,
                "creativity": None,
            },
            "intended_use": args.intended_use,
            "ad_platforms": args.ad_platforms,
            "ai_disclosure_required": args.intended_use == "ad",
            "target_persona": args.target_persona,
            "pas_phase": None,
            "micro_hook_count": None,
        }
        meta_path.write_text(json.dumps(meta, indent=2))
        print(f"    ✓ {meta_path.name} ({cost} cr)")

        if i < len(quotes):
            time.sleep(2)

    succeeded = len(quotes) - len(failed)
    print(f"\n  done. {succeeded}/{len(quotes)} succeeded. batch_id={batch_id}")
    if failed:
        print(f"  failed hooks: {failed}")
    print("\n  Watch the takes side-by-side, rate them in the JSON, and pick a winner.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
