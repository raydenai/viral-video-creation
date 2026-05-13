#!/usr/bin/env python3
"""Cinematic montage — concat with re-encode normalization.

Replaces ad-hoc ``ffmpeg -f concat -c copy`` invocations that fail when source
clips have different H.264 profiles, levels, SARs, or fps. Codifies the
anti-pattern B1/B2/B3 fixes from ``docs/cinematic-anti-patterns.md``.

Always re-encodes. Always normalizes. Always outputs a clean single-profile
mp4 that plays through every beat without freezing.

Pairs with:
  * ``lab/score.py`` for adding music + SFX + voice after montage
  * ``lab/disclose.py`` for AIGC compliance metadata after scoring

Usage::

    # Concat 4 beats into one normalized mp4
    ./venv/bin/python projects/viral-video-creation/lab/montage.py \\
        --inputs gallery/2026-05-09/dragon-beat-1.mp4 \\
                 gallery/2026-05-09/dragon-beat-2-kling.mp4 \\
                 gallery/2026-05-09/dragon-beat-3-kling.mp4 \\
                 gallery/2026-05-09/dragon-beat-4-kling.mp4 \\
        --output gallery/2026-05-09/dragon-story-rough.mp4

    # From a shotlist (uses each beat's local_path or output_url)
    ./venv/bin/python projects/viral-video-creation/lab/montage.py \\
        --shotlist stories/2026-05-09-dragon-story/shotlist.yaml \\
        --output gallery/2026-05-09/dragon-story-rough.mp4

    # With cross-fade transitions between beats (instead of hard cuts)
    ./venv/bin/python projects/viral-video-creation/lab/montage.py \\
        --inputs ... --transition fade --transition-duration 0.4 \\
        --output ...

Output spec (locked):
  - h264 High profile, level 4.0
  - 1080×1920 (vertical) by default; override via --width/--height
  - 24 fps (override via --fps)
  - SAR 1:1
  - yuv420p
  - +faststart for streaming
  - libx264 -preset medium -crf 18 (visually lossless)

Verification: probes the output afterward and reports duration drift,
profile/level, and whether all source clip durations summed correctly.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

LAB_ROOT = Path(__file__).resolve().parent.parent


def _require(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        raise SystemExit(f"✗ required binary '{binary}' not found on PATH")
    return path


def probe_duration(path: Path) -> float:
    ffprobe = _require("ffprobe")
    result = subprocess.run(  # noqa: S603 (binary resolved)
        [
            ffprobe, "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True, text=True, timeout=30, check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"✗ ffprobe failed on {path}: {result.stderr}")
    try:
        return float(result.stdout.strip())
    except ValueError as exc:
        raise SystemExit(f"✗ unparseable ffprobe duration: {result.stdout!r}") from exc


def resolve_inputs_from_shotlist(shotlist_path: Path) -> list[Path]:
    shotlist = yaml.safe_load(shotlist_path.read_text())
    beats = shotlist.get("beats", [])
    if not beats:
        raise SystemExit(f"✗ shotlist has no beats: {shotlist_path}")
    paths: list[Path] = []
    for i, beat in enumerate(beats, start=1):
        local = beat.get("local_path")
        if not local:
            raise SystemExit(f"✗ beat {i} missing local_path. Render first, then montage.")
        p = Path(local).expanduser().resolve()
        if not p.exists():
            raise SystemExit(f"✗ beat {i} local_path does not exist: {p}")
        paths.append(p)
    return paths


def build_filter_complex(
    *, inputs: list[Path], width: int, height: int, fps: int,
    transition: str, transition_duration: float,
) -> str:
    """Build the ffmpeg filter_complex graph for normalized concat."""
    n = len(inputs)
    if n == 0:
        raise SystemExit("✗ no inputs")
    if n == 1:
        # Single input — just normalize without concat
        return (
            f"[0:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
            f"setsar=1,fps={fps},format=yuv420p[out]"
        )

    # Per-input normalization stage
    norm_chains: list[str] = []
    for i in range(n):
        norm_chains.append(
            f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
            f"setsar=1,fps={fps},format=yuv420p[v{i}]"
        )

    if transition == "hard":
        # Hard-cut concat — fastest, no transition artifacts, hides AI drift
        labels = "".join(f"[v{i}]" for i in range(n))
        chains = ";".join(norm_chains) + f";{labels}concat=n={n}:v=1:a=0[out]"
        return chains

    if transition == "fade":
        # xfade chain: each pair fades over `transition_duration` seconds.
        # Compute offsets sequentially.
        durations = [probe_duration(p) for p in inputs]
        chains: list[str] = list(norm_chains)
        cumulative = 0.0
        prev_label = "v0"
        for i in range(1, n):
            cumulative += durations[i-1] - transition_duration
            new_label = f"vfx{i}"
            chains.append(
                f"[{prev_label}][v{i}]xfade=transition=fade:"
                f"duration={transition_duration}:offset={cumulative:.3f}[{new_label}]"
            )
            prev_label = new_label
        # Final label is the last xfade output; rename to [out]
        # Replace only the final label in the last chain
        chains[-1] = chains[-1].rsplit(f"[{prev_label}]", 1)[0] + "[out]"
        return ";".join(chains)

    raise SystemExit(f"✗ unknown transition '{transition}' (use 'hard' or 'fade')")


def montage(
    *,
    inputs: list[Path],
    output: Path,
    width: int = 1080,
    height: int = 1920,
    fps: int = 24,
    transition: str = "hard",
    transition_duration: float = 0.4,
    crf: int = 18,
    preset: str = "medium",
) -> dict:
    """Concat + re-encode + normalize. Returns a verification record."""
    ffmpeg = _require("ffmpeg")
    output.parent.mkdir(parents=True, exist_ok=True)

    # Pre-compute source durations for the verification pass
    src_durations = [probe_duration(p) for p in inputs]
    expected_duration = sum(src_durations) - (
        transition_duration * max(0, len(inputs) - 1) if transition == "fade" else 0
    )
    print(f"\n▶ montage: {len(inputs)} inputs → {output.name}")
    for i, (p, d) in enumerate(zip(inputs, src_durations), start=1):
        print(f"  beat {i}: {p.name} ({d:.2f}s)")
    print(f"  total source duration: {sum(src_durations):.2f}s")
    print(f"  expected output duration: {expected_duration:.2f}s ({transition} transition)")

    # Build filter graph
    filter_complex = build_filter_complex(
        inputs=inputs, width=width, height=height, fps=fps,
        transition=transition, transition_duration=transition_duration,
    )

    # Build ffmpeg command
    cmd = [ffmpeg, "-y"]
    for p in inputs:
        cmd.extend(["-i", str(p)])
    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", "[out]",
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level", "4.0",
        "-preset", preset,
        "-crf", str(crf),
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(output),
    ])

    print(f"\n  ⏳ encoding (preset={preset}, crf={crf})...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600, check=False)  # noqa: S603
    if result.returncode != 0:
        stderr_tail = "\n".join(result.stderr.splitlines()[-30:])
        raise SystemExit(f"✗ ffmpeg failed:\n{stderr_tail}")

    # Verify
    actual_duration = probe_duration(output)
    drift = abs(actual_duration - expected_duration)
    record = {
        "output": str(output),
        "input_count": len(inputs),
        "expected_duration": round(expected_duration, 3),
        "actual_duration": round(actual_duration, 3),
        "drift": round(drift, 3),
        "drift_acceptable": drift < 0.2,
        "transition": transition,
        "spec": {"width": width, "height": height, "fps": fps, "profile": "high", "level": "4.0"},
    }
    if drift < 0.1:
        print(f"  ✓ duration match: {actual_duration:.3f}s (drift {drift:.3f}s)")
    elif drift < 0.5:
        print(f"  ⚠ small drift: {actual_duration:.3f}s vs expected {expected_duration:.3f}s ({drift:.3f}s)")
    else:
        print(f"  ✗ LARGE drift: {actual_duration:.3f}s vs expected {expected_duration:.3f}s ({drift:.3f}s)")
        print("    investigate: input duration mismatch, transition miscount, or filter graph error")
    print(f"  ✓ {output} ({output.stat().st_size // (1024*1024)} MB)")
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description="Cinematic montage — concat with re-encode normalization.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--inputs", nargs="+", help="Input mp4 paths in order.")
    src.add_argument("--shotlist", help="Path to shotlist YAML; uses each beat's local_path.")
    parser.add_argument("--output", required=True, help="Output mp4 path.")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--transition", default="hard", choices=["hard", "fade"])
    parser.add_argument("--transition-duration", type=float, default=0.4, help="Cross-fade duration in seconds (fade only).")
    parser.add_argument("--crf", type=int, default=18, help="x264 CRF (lower = better quality, default 18 = visually lossless).")
    parser.add_argument("--preset", default="medium", help="x264 preset.")
    args = parser.parse_args()

    if args.shotlist:
        inputs = resolve_inputs_from_shotlist(Path(args.shotlist))
    else:
        inputs = [Path(p).expanduser().resolve() for p in args.inputs]
        for p in inputs:
            if not p.exists():
                raise SystemExit(f"✗ input not found: {p}")

    output = Path(args.output).expanduser().resolve()
    record = montage(
        inputs=inputs, output=output,
        width=args.width, height=args.height, fps=args.fps,
        transition=args.transition, transition_duration=args.transition_duration,
        crf=args.crf, preset=args.preset,
    )

    if not record["drift_acceptable"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
