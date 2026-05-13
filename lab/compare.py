#!/usr/bin/env python3
"""Cross-model parallel A/B — same prompt, multiple models, side-by-side renders.

The single most useful experiment in this lab. Hand the same prompt to Veo 3.1,
Kling 3.0, and Seedance 2.0 in parallel; archive all three under a shared
``compare_id`` in their JSON metadata so the gallery can group them.

Why this matters: every other Higgsfield repo on GitHub picks ONE model based on
vibes. We measure. After 10 comparison batches you'll know empirically which
model wins for each prompt archetype (cinematic vs ad vs hook vs lifestyle).

Usage::

  ./venv/bin/python projects/viral-video-creation/lab/compare.py \
    --prompt "slow cinematic push-in on master cabinet maker's hands" \
    --aspect 9:16 --duration 4

  # Custom model set:
  ./venv/bin/python projects/viral-video-creation/lab/compare.py \
    --prompt "..." --models veo3_1 kling3_0 seedance_2_0 wan2_7

  # Cost quote only:
  ./venv/bin/python projects/viral-video-creation/lab/compare.py \
    --prompt "..." --dry-run

Each model has different param requirements (Veo wants ``--quality``, Kling
wants ``--mode``, Seedance wants ``--resolution``). ``MODEL_PROFILES`` below
encodes the per-model arg builder so you don't have to remember.

Default trio (``veo3_1, kling3_0, seedance_2_0``) covers the three dominant
video-AI lineages — the most informative apples-to-apples comparison.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

# Reuse the project's CLI parsing helpers (URL/credit/job_id extraction)
REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

GALLERY = Path(__file__).resolve().parent.parent / "gallery"


# ---------------------------------------------------------------------------
# Per-model profiles (the lookup that lets compare work cross-model)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ModelProfile:
    """How to call the higgsfield CLI for a specific model.

    ``extra_args_for(duration)`` returns the list of additional CLI flags this
    model needs beyond ``--prompt`` / ``--aspect_ratio`` / ``--duration``.
    ``snap_duration`` clamps the requested duration to the nearest value the
    model accepts (returns ``(snapped, was_snapped)``).
    """

    model_id: str
    family: str  # for grouping/reporting
    supported_durations: tuple[int, ...] | None  # None = arbitrary integer
    default_duration: int

    def snap_duration(self, requested: int) -> tuple[int, bool]:
        if self.supported_durations is None:
            return requested, False
        if requested in self.supported_durations:
            return requested, False
        snapped = min(self.supported_durations, key=lambda d: abs(d - requested))
        return snapped, True

    def extra_args(self) -> list[str]:
        raise NotImplementedError


@dataclass(frozen=True)
class VeoProfile(ModelProfile):
    quality: str = "basic"

    def extra_args(self) -> list[str]:
        return ["--quality", self.quality]


@dataclass(frozen=True)
class KlingProfile(ModelProfile):
    mode: str = "std"  # std | pro
    sound: str = "off"  # on | off

    def extra_args(self) -> list[str]:
        return ["--mode", self.mode, "--sound", self.sound]


@dataclass(frozen=True)
class SeedanceProfile(ModelProfile):
    mode: str = "std"  # std | fast
    resolution: str = "720p"  # 480p | 720p | 1080p

    def extra_args(self) -> list[str]:
        return ["--mode", self.mode, "--resolution", self.resolution]


@dataclass(frozen=True)
class WanProfile(ModelProfile):
    resolution: str = "720p"

    def extra_args(self) -> list[str]:
        return ["--resolution", self.resolution]


MODEL_PROFILES: dict[str, ModelProfile] = {
    "veo3_1": VeoProfile(
        model_id="veo3_1", family="veo", supported_durations=(4, 6, 8), default_duration=4
    ),
    "veo3_1_lite": VeoProfile(
        model_id="veo3_1_lite", family="veo", supported_durations=(4, 6, 8), default_duration=4
    ),
    "veo3": VeoProfile(
        model_id="veo3", family="veo", supported_durations=(4, 6, 8), default_duration=4
    ),
    "kling3_0": KlingProfile(
        model_id="kling3_0", family="kling", supported_durations=None, default_duration=5
    ),
    "kling2_6": KlingProfile(
        model_id="kling2_6", family="kling", supported_durations=None, default_duration=5
    ),
    "seedance_2_0": SeedanceProfile(
        model_id="seedance_2_0", family="seedance", supported_durations=None, default_duration=5
    ),
    "seedance1_5": SeedanceProfile(
        model_id="seedance1_5", family="seedance", supported_durations=(4, 8, 12), default_duration=4
    ),
    "wan2_7": WanProfile(
        model_id="wan2_7", family="wan", supported_durations=None, default_duration=5
    ),
    "wan2_6": WanProfile(
        model_id="wan2_6", family="wan", supported_durations=None, default_duration=5
    ),
}

DEFAULT_TRIO = ("veo3_1", "kling3_0", "seedance_2_0")


# ---------------------------------------------------------------------------
# Cost + render (calls the CLI directly so we control per-model arg shape)
# ---------------------------------------------------------------------------


def _cli(args: list[str], *, timeout: int) -> str:
    """Run higgsfield CLI directly; returns stdout.

    Reuses the wrapper's runner for binary discovery + error semantics, but
    bypasses ``cost_video`` / ``create_video`` because they hard-code Veo's
    ``--quality``.

    TODO(refactor): Once ``higgsfield_cli`` exposes an ``extra_args`` passthrough
    on its public API, switch this module to use ``cost_video`` / ``create_video``
    so we benefit from the wrapper's 44-test coverage of CLI output parsing.
    Until then, this lab tool can drift if the CLI output format changes.
    """
    result = higgsfield_cli._run_cli(args, timeout=timeout)  # noqa: SLF001 (intentional reuse)
    return result.stdout


def cost_for(profile: ModelProfile, *, prompt: str, aspect: str, duration: int) -> int:
    args = [
        "generate",
        "cost",
        profile.model_id,
        "--prompt",
        prompt,
        "--aspect_ratio",
        aspect,
        "--duration",
        str(duration),
        *profile.extra_args(),
    ]
    stdout = _cli(args, timeout=30)
    return higgsfield_cli._parse_credits(stdout)  # noqa: SLF001


@dataclass(frozen=True)
class RenderOutcome:
    model_id: str
    duration_used: int
    duration_snapped: bool
    cost: int
    output_url: str | None
    error: str | None
    raw_stdout: str


def render_for(
    profile: ModelProfile, *, prompt: str, aspect: str, duration: int, wait_minutes: int = 20
) -> RenderOutcome:
    args = [
        "generate",
        "create",
        profile.model_id,
        "--prompt",
        prompt,
        "--aspect_ratio",
        aspect,
        "--duration",
        str(duration),
        *profile.extra_args(),
        "--wait",
        "--wait-timeout",
        f"{wait_minutes}m",
    ]
    try:
        stdout = _cli(args, timeout=wait_minutes * 60 + 60)
    except higgsfield_cli.HiggsfieldCliError as exc:
        return RenderOutcome(
            model_id=profile.model_id,
            duration_used=duration,
            duration_snapped=False,
            cost=0,
            output_url=None,
            error=f"{exc} :: {exc.stderr.strip()[:300] if exc.stderr else ''}",
            raw_stdout="",
        )
    try:
        url = higgsfield_cli._parse_output_url(stdout)  # noqa: SLF001
    except higgsfield_cli.HiggsfieldCliError as exc:
        return RenderOutcome(
            model_id=profile.model_id,
            duration_used=duration,
            duration_snapped=False,
            cost=0,
            output_url=None,
            error=f"parse_output_url: {exc}",
            raw_stdout=stdout,
        )
    return RenderOutcome(
        model_id=profile.model_id,
        duration_used=duration,
        duration_snapped=False,
        cost=0,
        output_url=url,
        error=None,
        raw_stdout=stdout,
    )


# ---------------------------------------------------------------------------
# Gallery archival (mirrors render.py / batch.py shape so gallery_index.py works)
# ---------------------------------------------------------------------------


def _today_dir() -> Path:
    d = GALLERY / datetime.now().strftime("%Y-%m-%d")
    d.mkdir(parents=True, exist_ok=True)
    return d


def _next_render_number(day_dir: Path) -> int:
    existing = sorted(day_dir.glob("render-*.json"))
    if not existing:
        return 1
    return int(existing[-1].stem.split("-")[-1]) + 1


def _download(url: str, dest: Path) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=120) as resp:  # noqa: S310 (URL from our CLI output)
            dest.write_bytes(resp.read())
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"  ⚠ download failed ({url}): {exc}", file=sys.stderr)
        return False


def _confirm(question: str) -> bool:
    try:
        return input(f"{question} [y/N]: ").strip().lower() in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return False


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Cross-model parallel A/B comparison.")
    parser.add_argument("--prompt", required=True, help="Identical prompt sent to every model.")
    parser.add_argument(
        "--models",
        nargs="+",
        default=list(DEFAULT_TRIO),
        help=f"Model IDs to compare (default: {' '.join(DEFAULT_TRIO)}). Available: {' '.join(MODEL_PROFILES)}",
    )
    parser.add_argument("--aspect", default="9:16", choices=["9:16", "16:9", "1:1"])
    parser.add_argument(
        "--duration",
        type=int,
        default=4,
        help="Requested duration in seconds. Snapped to nearest supported value per model.",
    )
    parser.add_argument(
        "--max-batch-cost",
        type=int,
        default=200,
        help="Abort if total cost across all models exceeds this. Default 200 cr.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Quote only — never spend.")
    parser.add_argument("--yes", action="store_true", help="Skip the confirm prompt.")
    parser.add_argument("--notes", default="", help="Free-text note saved to every render.")
    parser.add_argument("--intended-use", choices=["organic", "ad", "uat"], default="organic")
    parser.add_argument("--ad-platforms", nargs="*", default=[])
    parser.add_argument("--target-persona")
    args = parser.parse_args()

    # Validate models
    profiles: list[ModelProfile] = []
    for m in args.models:
        if m not in MODEL_PROFILES:
            print(f"✗ unknown model: {m}", file=sys.stderr)
            print(f"  available: {' '.join(MODEL_PROFILES)}", file=sys.stderr)
            return 2
        profiles.append(MODEL_PROFILES[m])

    compare_id = uuid.uuid4().hex[:8]
    print(f"\n▶ compare {compare_id} — '{args.prompt[:80]}'")
    print(f"  models: {' '.join(p.model_id for p in profiles)}")
    print(f"  aspect={args.aspect} duration={args.duration}s requested\n")

    # 1. Quote each — surface duration snaps so the user knows comparison isn't fully apples-to-apples
    quotes: list[tuple[ModelProfile, int, bool, int]] = []  # (profile, duration_used, snapped, cost)
    for profile in profiles:
        dur, snapped = profile.snap_duration(args.duration)
        try:
            cost = cost_for(profile, prompt=args.prompt, aspect=args.aspect, duration=dur)
        except higgsfield_cli.HiggsfieldCliError as exc:
            print(f"  ✗ quote failed for {profile.model_id}: {exc}", file=sys.stderr)
            if exc.stderr:
                print(f"    stderr: {exc.stderr.strip()[:300]}", file=sys.stderr)
            return 2
        snap_note = f" (snapped {args.duration}→{dur}s)" if snapped else ""
        print(f"  • {profile.model_id:<18} {dur}s   {cost:>3} cr{snap_note}")
        quotes.append((profile, dur, snapped, cost))

    total = sum(c for _, _, _, c in quotes)
    print(f"\n  total: {total} credits across {len(quotes)} models")

    if total > args.max_batch_cost:
        print(f"  ✗ {total} > --max-batch-cost {args.max_batch_cost}; aborting.", file=sys.stderr)
        return 1

    if args.dry_run:
        print("  (dry-run — not generating)")
        return 0

    if not args.yes and not _confirm(f"  spend {total} credits across {len(quotes)} parallel renders?"):
        print("  ✗ aborted.")
        return 1

    # 2. Render all in parallel — each render blocks on the CLI's --wait, so threads are fine
    print(f"\n  ⏳ generating {len(quotes)} renders in parallel...\n")
    started_at = datetime.now(timezone.utc).isoformat()
    outcomes: dict[str, RenderOutcome] = {}
    with ThreadPoolExecutor(max_workers=len(quotes)) as pool:
        futures = {
            pool.submit(
                render_for, profile, prompt=args.prompt, aspect=args.aspect, duration=dur
            ): (profile, dur, snapped, cost)
            for profile, dur, snapped, cost in quotes
        }
        for fut in as_completed(futures):
            profile, dur, snapped, cost = futures[fut]
            outcome = fut.result()
            # Stamp the cost we paid (render_for doesn't know the quote)
            outcome = RenderOutcome(
                model_id=outcome.model_id,
                duration_used=dur,
                duration_snapped=snapped,
                cost=cost,
                output_url=outcome.output_url,
                error=outcome.error,
                raw_stdout=outcome.raw_stdout,
            )
            outcomes[profile.model_id] = outcome
            if outcome.error:
                print(f"    ✗ {profile.model_id}: {outcome.error}")
            else:
                print(f"    ✓ {profile.model_id} → {outcome.output_url}")

    # 3. Archive each successful render with shared compare_id
    day_dir = _today_dir()
    archived: list[Path] = []
    for profile, dur, snapped, cost in quotes:
        outcome = outcomes[profile.model_id]
        n = _next_render_number(day_dir)
        base = day_dir / f"render-{n:03d}"
        mp4_path = base.with_suffix(".mp4")
        meta_path = base.with_suffix(".json")

        downloaded = False
        if outcome.output_url:
            downloaded = _download(outcome.output_url, mp4_path)

        meta = {
            "render_id": base.name,
            "compare_id": compare_id,
            "compare_member_count": len(quotes),
            "timestamp": started_at,
            "prompt": args.prompt,
            "model": profile.model_id,
            "model_family": profile.family,
            "aspect_ratio": args.aspect,
            "duration": outcome.duration_used,
            "duration_requested": args.duration,
            "duration_snapped": outcome.duration_snapped,
            "credits_charged": outcome.cost,  # quote at request time
            "credits_billed": None,  # actual billed; back-fill manually until CLI exposes it
            "output_url": outcome.output_url,
            "local_path": str(mp4_path) if downloaded else None,
            "error": outcome.error,
            "rating": None,  # rate after watching all members of the comparison
            "notes": args.notes,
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
        archived.append(meta_path)

    # 4. Summary
    succeeded = sum(1 for o in outcomes.values() if o.output_url)
    print(f"\n  done. compare_id={compare_id}  {succeeded}/{len(quotes)} succeeded")
    print(f"  archived under {day_dir.relative_to(GALLERY.parent)}/")
    print("\n  Watch all members side-by-side, rate each render-NNN.json, then ask:")
    print("  → which model produced the most usable output for THIS prompt archetype?")
    return 0


if __name__ == "__main__":
    sys.exit(main())
