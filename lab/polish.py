#!/usr/bin/env python3
"""Post-production polish — invisible-cut framework for short-form video.

Codifies the L1/L2/L3 invisible-cut palette from
``docs/post-production-polish.md``. Run this AFTER ``montage.py`` (which
concatenates beats into a single mp4) and BEFORE ``score.py`` (which adds
music/voice). The polish pass is what separates "AI montage" pacing from
"cinematic short-form" pacing.

Three layers it applies (all opt-in via flags, all on by default):

  L1 — Pose-match boundary trim (`--trim-lag`)
       Detects "boundary duplication lag" — the 1-2s freeze that appears
       when AI generators end one beat with the same pose another beat
       starts with (e.g. Kling renders the pickup at the END of beat-1 and
       beat-2 starts holding the same pose). The viewer perceives a freeze.
       Solution: hard-cut the duplicate frames out, land on a pose-match.

  L2 — Invisible-cut whoosh (`--whoosh`)
       150-450ms filtered brown-noise burst centered ~30ms BEFORE each cut.
       Functions as a J-cut (audio anticipates visual) — the ear leads the
       eye, brain stops noticing the cut. -10dB so it's polish not feature.

  L3 — Loudness normalization (`--loudnorm`)
       Lands the whole track at -14 LUFS / -1.5 TP (TikTok 2026 spec).
       Prevents quiet-on-feed playback and ad-rejection from over-compression.

  L4 — Motion-bridged cut (`--motion-bridge START:LEAD:TRAIL:ZOOM`)
       Hard cuts feel flat when both sides are static. Solution: ramp a
       push-in zoom on the LEAD seconds before the cut (1.00 → ZOOM), then
       settle on the TRAIL seconds after (ZOOM → 1.00). Eye reads the cut
       as a continuous camera lunge through the boundary, not a jump.
       Best applied to cuts where both sides are static close-ups.

Usage::

    # Default: detect cuts from a manifest, apply L1+L2+L3
    ./venv/bin/python projects/viral-video-creation/lab/polish.py \\
        --input gallery/2026-05-09/dragon-story-rough.mp4 \\
        --cuts 5.04,10.08,15.12 \\
        --output gallery/2026-05-09/dragon-story-polished.mp4

    # With pose-match trim (drop 1.5s starting at t=5.04)
    ./venv/bin/python projects/viral-video-creation/lab/polish.py \\
        --input ... --cuts 5.04,10.08,15.12 \\
        --trim-lag 5.04:1.5 \\
        --output ...

    # Whoosh tuning
    ./venv/bin/python projects/viral-video-creation/lab/polish.py \\
        --input ... --cuts 5.04,10.08,15.12 \\
        --whoosh-duration 0.35 --whoosh-volume -8dB --whoosh-lead 0.30 \\
        --output ...

Anti-patterns avoided (see ``docs/cinematic-anti-patterns.md``):

  * P1  Boundary duplication lag — addressed by --trim-lag
  * P2  Visible xfade/dissolve — invisible whoosh replaces the urge to fade
  * P3  Volume cliff between beats — loudnorm flattens
  * P4  Ear-eye desync — J-cut whoosh fires audio first
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WHOOSH = LAB_ROOT / "sfx" / "transitions" / "whoosh.wav"


def _require(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        raise SystemExit(f"✗ required binary '{binary}' not found on PATH")
    return path


def probe_duration(path: Path) -> float:
    ffprobe = _require("ffprobe")
    result = subprocess.run(  # noqa: S603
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
    return float(result.stdout.strip())


def synthesize_whoosh(
    *, output: Path, duration: float = 0.45,
    highpass: int = 250, lowpass: int = 2800,
) -> Path:
    """Generate a transition whoosh — filtered brown noise + envelope.

    Replaces ElevenLabs SFX when no API key is configured. The envelope is
    a quarter-sine attack into a half-sine release so the burst feels like
    a soft swell-and-decay (J-cut friendly), not a click.
    """
    ffmpeg = _require("ffmpeg")
    output.parent.mkdir(parents=True, exist_ok=True)
    fade_in = round(duration * 0.22, 3)
    fade_out_start = round(duration * 0.55, 3)
    fade_out_dur = round(duration * 0.45, 3)
    cmd = [
        ffmpeg, "-y", "-loglevel", "error",
        "-f", "lavfi", "-t", str(duration),
        "-i", "anoisesrc=color=brown:sample_rate=48000:amplitude=0.7",
        "-af", (
            f"highpass=f={highpass},lowpass=f={lowpass},"
            f"afade=t=in:d={fade_in}:curve=qsin,"
            f"afade=t=out:st={fade_out_start}:d={fade_out_dur}:curve=esin,"
            "volume=2dB"
        ),
        str(output),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=False)  # noqa: S603
    if result.returncode != 0:
        raise SystemExit(f"✗ whoosh synthesis failed: {result.stderr}")
    return output


def parse_trim_specs(raw: list[str]) -> list[tuple[float, float]]:
    """Parse --trim-lag entries of the form ``START:DURATION``."""
    specs: list[tuple[float, float]] = []
    for entry in raw or []:
        try:
            start_s, dur_s = entry.split(":")
            specs.append((float(start_s), float(dur_s)))
        except ValueError as exc:
            raise SystemExit(
                f"✗ --trim-lag must be START:DURATION (got '{entry}')"
            ) from exc
    return specs


def parse_cuts(raw: str) -> list[float]:
    return [float(x) for x in raw.split(",") if x.strip()]


def parse_motion_bridges(raw: list[str]) -> list[MotionBridge]:
    """Parse --motion-bridge entries of the form ``CUT_AT:LEAD:TRAIL:ZOOM``."""
    bridges: list[MotionBridge] = []
    for entry in raw or []:
        try:
            cut_s, lead_s, trail_s, zoom_s = entry.split(":")
            bridges.append(
                MotionBridge(
                    cut_at=float(cut_s),
                    lead=float(lead_s),
                    trail=float(trail_s),
                    zoom=float(zoom_s),
                )
            )
        except ValueError as exc:
            raise SystemExit(
                f"✗ --motion-bridge must be CUT_AT:LEAD:TRAIL:ZOOM (got '{entry}')"
            ) from exc
    return bridges


@dataclass
class MotionBridge:
    """A push-in/settle motion that bridges a hard cut.

    cut_at: the cut timestamp in the source video (seconds)
    lead:   how many seconds before the cut the push-in ramp begins
    trail:  how many seconds after the cut the settle ramp ends
    zoom:   peak zoom multiplier at the cut (e.g. 1.10 = 10% push-in)
    """
    cut_at: float
    lead: float
    trail: float
    zoom: float


@dataclass
class PolishConfig:
    input: Path
    output: Path
    cuts: list[float]
    trim_specs: list[tuple[float, float]]
    motion_bridges: list[MotionBridge]
    whoosh_path: Path
    whoosh_duration: float
    whoosh_volume_db: float
    whoosh_lead: float          # how many seconds the whoosh leads the cut
    loudnorm_i: float
    loudnorm_tp: float
    loudnorm_lra: float
    crf: int
    preset: str


def build_video_filter(
    *, trims: list[tuple[float, float]],
    motion_bridges: list[MotionBridge],
    total_duration: float,
) -> tuple[str, str]:
    """Build the video side of filter_complex.

    Three supported cases:
      * Trims only — drop ranges + concat survivors (hard cuts).
      * Bridges only — split into [pre, lead-ramp, trail-ramp, post] segments
        per bridge, each lead/trail with a time-varying scale to bridge the cut.
      * Both — currently not supported in one pass; chain two polish calls
        (first --trim-lag, then --motion-bridge on the output).

    Returns (filter_string, last_label). Empty filter means use [0:v] as-is.
    """
    if not trims and not motion_bridges:
        return "", "0:v"

    if trims and motion_bridges:
        raise SystemExit(
            "✗ trim+bridge in one pass not supported. "
            "Run polish twice: first with --trim-lag, then with --motion-bridge."
        )

    if trims:
        trims_sorted = sorted(trims)
        segments: list[tuple[float, float]] = []
        cursor = 0.0
        for start, dur in trims_sorted:
            if start < cursor:
                raise SystemExit(
                    f"✗ overlapping trim spec at {start} (already past {cursor})"
                )
            if start > cursor:
                segments.append((cursor, start))
            cursor = start + dur
        if cursor < total_duration:
            segments.append((cursor, total_duration))

        if len(segments) == 1:
            s, e = segments[0]
            return (
                f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[vout]",
                "vout",
            )

        chains: list[str] = []
        labels: list[str] = []
        for i, (s, e) in enumerate(segments):
            chains.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{i}]")
            labels.append(f"[v{i}]")
        chains.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vout]")
        return ";".join(chains), "vout"

    # Bridges only — split video into [pre, lead, trail, post] regions per bridge.
    bridges_sorted = sorted(motion_bridges, key=lambda b: b.cut_at)
    for i in range(1, len(bridges_sorted)):
        prev = bridges_sorted[i - 1]
        curr = bridges_sorted[i]
        if (curr.cut_at - curr.lead) < (prev.cut_at + prev.trail):
            raise SystemExit(
                f"✗ motion-bridges overlap: {prev.cut_at}+trail {prev.trail} "
                f"collides with {curr.cut_at}-lead {curr.lead}"
            )

    # Pre-compute the segment timeline so we know how many splits to emit.
    seg_specs: list[tuple[str, float, float, float, float]] = []  # kind, start, end, zoom_from, zoom_to
    cursor = 0.0
    for b in bridges_sorted:
        lead_start = max(0.0, b.cut_at - b.lead)
        cut = b.cut_at
        trail_end = min(total_duration, b.cut_at + b.trail)
        if cursor < lead_start:
            seg_specs.append(("plain", cursor, lead_start, 1.0, 1.0))
        seg_specs.append(("ramp", lead_start, cut, 1.00, b.zoom))
        seg_specs.append(("ramp", cut, trail_end, b.zoom, 1.00))
        cursor = trail_end
    if cursor < total_duration:
        seg_specs.append(("plain", cursor, total_duration, 1.0, 1.0))

    chains: list[str] = []
    labels: list[str] = []
    n_splits = len(seg_specs)
    split_outs = "".join(f"[s{i}]" for i in range(n_splits))
    chains.append(f"[0:v]split={n_splits}{split_outs}")

    for i, (kind, start, end, zfrom, zto) in enumerate(seg_specs):
        if kind == "plain":
            chains.append(f"[s{i}]trim={start}:{end},setpts=PTS-STARTPTS[v{i}]")
        else:
            duration = end - start
            delta = zto - zfrom
            zoom_expr = f"({zfrom}+({delta})*(t/{duration}))"
            chains.append(
                f"[s{i}]trim={start}:{end},setpts=PTS-STARTPTS,"
                f"scale=w='ceil(1080*{zoom_expr}/2)*2':"
                f"h='ceil(1920*{zoom_expr}/2)*2':eval=frame,"
                f"crop=1080:1920:(iw-1080)/2:(ih-1920)/2[v{i}]"
            )
        labels.append(f"[v{i}]")

    chains.append(f"{''.join(labels)}concat=n={len(labels)}:v=1:a=0[vout]")
    return ";".join(chains), "vout"


def build_audio_filter(
    *, trims: list[tuple[float, float]], total_duration: float,
    cuts: list[float], whoosh_lead: float,
    whoosh_volume_db: float, loudnorm_i: float, loudnorm_tp: float,
    loudnorm_lra: float, n_whoosh_inputs: int,
) -> str:
    """Build the audio side of filter_complex.

    Steps:
      1. Trim+concat audio in lockstep with video trims.
      2. Compute new (post-trim) cut times.
      3. Delay each whoosh input to fire `whoosh_lead` seconds BEFORE its cut.
      4. Mix base audio + all whooshes (no normalize) → loudnorm.
    """
    parts: list[str] = []

    if trims:
        trims_sorted = sorted(trims)
        segments: list[tuple[float, float]] = []
        cursor = 0.0
        for start, dur in trims_sorted:
            if start > cursor:
                segments.append((cursor, start))
            cursor = start + dur
        if cursor < total_duration:
            segments.append((cursor, total_duration))

        if len(segments) == 1:
            s, e = segments[0]
            parts.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS[abase]")
        else:
            seg_chains: list[str] = []
            seg_labels: list[str] = []
            for i, (s, e) in enumerate(segments):
                seg_chains.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS[a{i}]")
                seg_labels.append(f"[a{i}]")
            parts.append(";".join(seg_chains))
            parts.append(f"{''.join(seg_labels)}concat=n={len(seg_labels)}:v=0:a=1[abase]")
    else:
        parts.append("[0:a]anull[abase]")

    # Map original cut times → post-trim cut times.
    trims_sorted = sorted(trims) if trims else []
    def remap(t: float) -> float:
        offset = 0.0
        for tstart, tdur in trims_sorted:
            if t >= tstart + tdur:
                offset += tdur
            elif t >= tstart:
                # Cut falls inside a trimmed range — snap to start of next surviving segment.
                return tstart - offset_so_far_to(t, trims_sorted)
        return t - offset

    def offset_so_far_to(t: float, ts: list[tuple[float, float]]) -> float:
        off = 0.0
        for tstart, tdur in ts:
            if t >= tstart + tdur:
                off += tdur
            elif t >= tstart:
                off += (t - tstart)
        return off

    new_cuts = [max(0.0, remap(c)) for c in cuts]

    if not new_cuts or n_whoosh_inputs == 0:
        parts.append(
            f"[abase]loudnorm=I={loudnorm_i}:TP={loudnorm_tp}:LRA={loudnorm_lra}[aout]"
        )
        return ";".join(parts)

    # Each whoosh input is index 1..n_whoosh_inputs.
    whoosh_chains: list[str] = []
    whoosh_labels: list[str] = []
    for i, cut_t in enumerate(new_cuts[:n_whoosh_inputs]):
        # Lead the cut by whoosh_lead, but never delay below 0.
        delay_ms = int(max(0.0, cut_t - whoosh_lead) * 1000)
        whoosh_chains.append(
            f"[{i+1}:a]adelay={delay_ms}|{delay_ms},volume={whoosh_volume_db}dB[w{i}]"
        )
        whoosh_labels.append(f"[w{i}]")

    parts.append(";".join(whoosh_chains))
    parts.append(
        f"{''.join(whoosh_labels)}amix=inputs={len(whoosh_labels)}:normalize=0[whooshes]"
    )
    parts.append(
        f"[abase][whooshes]amix=inputs=2:duration=longest:normalize=0,"
        f"loudnorm=I={loudnorm_i}:TP={loudnorm_tp}:LRA={loudnorm_lra}[aout]"
    )
    return ";".join(parts)


def polish(cfg: PolishConfig) -> dict:
    """Apply L1+L2+L3 polish. Returns a verification record."""
    ffmpeg = _require("ffmpeg")
    cfg.output.parent.mkdir(parents=True, exist_ok=True)

    if not cfg.whoosh_path.exists():
        print(f"  ⏳ synthesizing whoosh → {cfg.whoosh_path}")
        synthesize_whoosh(output=cfg.whoosh_path, duration=cfg.whoosh_duration)

    total_duration = probe_duration(cfg.input)
    trim_total = sum(d for _, d in cfg.trim_specs)
    expected_duration = total_duration - trim_total

    print(f"\n▶ polish: {cfg.input.name} → {cfg.output.name}")
    print(f"  source duration: {total_duration:.3f}s")
    if cfg.trim_specs:
        for s, d in cfg.trim_specs:
            print(f"  L1 trim: drop {d:.2f}s starting at t={s:.2f}s (pose-match cut)")
        print(f"  expected output duration: {expected_duration:.3f}s")
    if cfg.cuts:
        print(f"  L2 whoosh: {len(cfg.cuts)} cuts at {cfg.cuts} (lead={cfg.whoosh_lead:.2f}s)")
    print(f"  L3 loudnorm: I={cfg.loudnorm_i} TP={cfg.loudnorm_tp} LRA={cfg.loudnorm_lra}")
    if cfg.motion_bridges:
        for b in cfg.motion_bridges:
            print(
                f"  L4 motion-bridge: cut@{b.cut_at:.2f}s, "
                f"lead={b.lead:.2f}s, trail={b.trail:.2f}s, zoom→{b.zoom:.2f}x"
            )

    video_filter, video_label = build_video_filter(
        trims=cfg.trim_specs, motion_bridges=cfg.motion_bridges,
        total_duration=total_duration,
    )
    audio_filter = build_audio_filter(
        trims=cfg.trim_specs, total_duration=total_duration,
        cuts=cfg.cuts, whoosh_lead=cfg.whoosh_lead,
        whoosh_volume_db=cfg.whoosh_volume_db,
        loudnorm_i=cfg.loudnorm_i, loudnorm_tp=cfg.loudnorm_tp,
        loudnorm_lra=cfg.loudnorm_lra,
        n_whoosh_inputs=len(cfg.cuts),
    )

    filter_complex = audio_filter
    if video_filter:
        filter_complex = f"{video_filter};{audio_filter}"

    cmd = [ffmpeg, "-y", "-loglevel", "error", "-i", str(cfg.input)]
    for _ in cfg.cuts:
        cmd.extend(["-i", str(cfg.whoosh_path)])
    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", f"[{video_label}]",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level", "4.0",
        "-preset", cfg.preset,
        "-crf", str(cfg.crf),
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        "-c:a", "aac",
        "-b:a", "192k",
        str(cfg.output),
    ])

    print("  ⏳ encoding...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600, check=False)  # noqa: S603
    if result.returncode != 0:
        stderr_tail = "\n".join(result.stderr.splitlines()[-30:])
        raise SystemExit(f"✗ ffmpeg failed:\n{stderr_tail}")

    actual = probe_duration(cfg.output)
    drift = abs(actual - expected_duration)
    record = {
        "input": str(cfg.input),
        "output": str(cfg.output),
        "expected_duration": round(expected_duration, 3),
        "actual_duration": round(actual, 3),
        "drift": round(drift, 3),
        "drift_acceptable": drift < 0.2,
        "cuts_count": len(cfg.cuts),
        "trim_count": len(cfg.trim_specs),
        "loudnorm": {
            "I": cfg.loudnorm_i, "TP": cfg.loudnorm_tp, "LRA": cfg.loudnorm_lra,
        },
    }
    if drift < 0.1:
        print(f"  ✓ duration match: {actual:.3f}s (drift {drift:.3f}s)")
    elif drift < 0.5:
        print(f"  ⚠ small drift: {actual:.3f}s vs expected {expected_duration:.3f}s ({drift:.3f}s)")
    else:
        print(f"  ✗ LARGE drift: {actual:.3f}s vs expected {expected_duration:.3f}s ({drift:.3f}s)")
    print(f"  ✓ {cfg.output} ({cfg.output.stat().st_size // (1024*1024)} MB)")
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description="Invisible-cut polish for short-form video.")
    parser.add_argument("--input", required=True, help="Input mp4 (post-montage).")
    parser.add_argument("--output", required=True, help="Output mp4 (polished).")
    parser.add_argument(
        "--cuts", default="",
        help="Comma-separated cut timestamps in seconds (e.g. '5.04,10.08,15.12').",
    )
    parser.add_argument(
        "--trim-lag", action="append", default=[],
        help="L1 trim spec 'START:DURATION'. Repeat for multiple trims.",
    )
    parser.add_argument(
        "--motion-bridge", action="append", default=[],
        help=(
            "L4 motion-bridged cut spec 'CUT_AT:LEAD:TRAIL:ZOOM' "
            "(e.g. '5.04:0.5:0.5:1.10' = push-in 1.0→1.10 over 0.5s before "
            "the cut, then settle 1.10→1.0 over 0.5s after). Repeat for "
            "multiple bridges. Cannot combine with --trim-lag in one call."
        ),
    )
    parser.add_argument(
        "--whoosh-path", default=str(DEFAULT_WHOOSH),
        help="Whoosh SFX path. Auto-synthesized if missing.",
    )
    parser.add_argument("--whoosh-duration", type=float, default=0.45)
    parser.add_argument("--whoosh-volume", type=float, default=-10.0,
                        help="Whoosh volume in dB (default -10).")
    parser.add_argument("--whoosh-lead", type=float, default=0.30,
                        help="Seconds the whoosh leads each cut (J-cut feel).")
    parser.add_argument("--loudnorm-i", type=float, default=-14.0,
                        help="Integrated loudness target (TikTok 2026: -14 LUFS).")
    parser.add_argument("--loudnorm-tp", type=float, default=-1.5,
                        help="True-peak ceiling.")
    parser.add_argument("--loudnorm-lra", type=float, default=11.0,
                        help="Loudness range.")
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--preset", default="medium")
    args = parser.parse_args()

    cfg = PolishConfig(
        input=Path(args.input).expanduser().resolve(),
        output=Path(args.output).expanduser().resolve(),
        cuts=parse_cuts(args.cuts),
        trim_specs=parse_trim_specs(args.trim_lag),
        motion_bridges=parse_motion_bridges(args.motion_bridge),
        whoosh_path=Path(args.whoosh_path).expanduser().resolve(),
        whoosh_duration=args.whoosh_duration,
        whoosh_volume_db=args.whoosh_volume,
        whoosh_lead=args.whoosh_lead,
        loudnorm_i=args.loudnorm_i,
        loudnorm_tp=args.loudnorm_tp,
        loudnorm_lra=args.loudnorm_lra,
        crf=args.crf,
        preset=args.preset,
    )

    if not cfg.input.exists():
        raise SystemExit(f"✗ input not found: {cfg.input}")

    record = polish(cfg)
    if not record["drift_acceptable"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
