#!/usr/bin/env python3
"""Audio scoring — layer music + (optional) voiceover onto a render.

Turns a silent ``story-*.mp4`` or ``render-*.mp4`` into a shippable mix:
  * Music bed (any local mp3/wav/m4a)
  * Optional voiceover (ElevenLabs TTS or pre-recorded mp3/wav)
  * Sidechain compression so music ducks under voice
  * EBU R128 / ITU-R BS.1770 loudness normalization to -14 LUFS (TikTok 2026 target)
  * Explicit duration computation via ffprobe — NEVER ``-shortest`` (subtle desync footgun)

Why this matters: per 2026 TikTok/Reels research, audio carries ~40% of viewer
engagement. Silent stories are internal proof-of-concept; scored stories are
shippable content. This script is the bridge.

Usage::

    # Music-only mix (silent story + music bed, ducked at -6dB while video plays)
    ./venv/bin/python projects/viral-video-creation/lab/score.py \\
        --target story-001-cabinet-transformation \\
        --music projects/viral-video-creation/music/warm-acoustic.mp3

    # Music + pre-recorded voiceover
    ./venv/bin/python projects/viral-video-creation/lab/score.py \\
        --target story-001-cabinet-transformation \\
        --music music/warm-acoustic.mp3 \\
        --voice voice/cabinet-vo.mp3

    # Music + ElevenLabs-generated voiceover from a script
    ./venv/bin/python projects/viral-video-creation/lab/score.py \\
        --target story-001-cabinet-transformation \\
        --music music/warm-acoustic.mp3 \\
        --voice-script "I was making 200K but I was dying inside. Year one was brutal. Then everything changed. Now I run a 7-figure shop." \\
        --voice-id <elevenlabs_voice_id>

Output: ``<target-dir>/<target>-scored.mp4`` next to the source video, plus a
metadata sidecar ``<target>-scored.json`` describing what was layered.

Loudness target: -14 LUFS integrated. TikTok 2026 normalizes to roughly this;
delivering above gets clipped, below gets boosted unevenly. -14 is the safe
target across TikTok, Reels, and YT Shorts.

Sidechain ducking defaults: threshold=0.05, ratio=8:1, attack=20ms, release=300ms.
Pulls music down ~6dB whenever voice exceeds the threshold. Tuned to feel
natural for spoken-word + acoustic music. For more aggressive music styles,
override with ``--duck-ratio`` / ``--duck-threshold``.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
GALLERY = LAB_ROOT / "gallery"
ELEVENLABS_MODEL = "eleven_turbo_v2_5"
LOUDNESS_TARGET_I = -14.0  # TikTok 2026 normalized loudness
LOUDNESS_TARGET_TP = -1.0  # true-peak ceiling
LOUDNESS_TARGET_LRA = 11.0


# ---------------------------------------------------------------------------
# Tool checks
# ---------------------------------------------------------------------------


def _require(binary: str) -> str:
    path = shutil.which(binary)
    if not path:
        raise SystemExit(f"✗ required binary '{binary}' not found on PATH")
    return path


# ---------------------------------------------------------------------------
# Target resolution — accepts story-*, render-*, or a direct mp4 path
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Target:
    target_id: str
    video_path: Path
    metadata_path: Path | None  # None if scoring a raw mp4 not in the gallery
    is_story: bool


def resolve_target(target: str) -> Target:
    # Direct path?
    direct = Path(target)
    if direct.exists() and direct.suffix == ".mp4":
        return Target(target_id=direct.stem, video_path=direct, metadata_path=None, is_story=False)

    # Search gallery for a matching .mp4
    for video in GALLERY.rglob(f"{target}.mp4"):
        meta_candidates = [
            video.with_suffix(".json"),
            video.parent / f"{target}.json",
        ]
        meta = next((m for m in meta_candidates if m.exists()), None)
        return Target(
            target_id=target,
            video_path=video,
            metadata_path=meta,
            is_story=target.startswith("story-"),
        )

    raise SystemExit(f"✗ target '{target}' not found in {GALLERY}")


# ---------------------------------------------------------------------------
# ffprobe helpers
# ---------------------------------------------------------------------------


def probe_duration(path: Path) -> float:
    ffprobe = _require("ffprobe")
    result = subprocess.run(  # noqa: S603 (binary resolved via shutil.which)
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


# ---------------------------------------------------------------------------
# ElevenLabs TTS
# ---------------------------------------------------------------------------


def synthesize_voice(*, script: str, voice_id: str, output_path: Path) -> None:
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise SystemExit(
            "✗ ELEVENLABS_API_KEY not set. Either set it, pre-record a voiceover and pass --voice, "
            "or skip voice and use --music alone."
        )
    try:
        import urllib.request
    except ImportError as exc:  # pragma: no cover — stdlib
        raise SystemExit(f"✗ urllib missing: {exc}") from exc

    print(f"  ⏳ ElevenLabs TTS ({ELEVENLABS_MODEL}, voice_id={voice_id})...")
    payload = json.dumps({
        "text": script,
        "model_id": ELEVENLABS_MODEL,
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
    }).encode()

    req = urllib.request.Request(  # noqa: S310 (ElevenLabs URL is fixed)
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        data=payload,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:  # noqa: S310
            output_path.write_bytes(resp.read())
    except Exception as exc:
        raise SystemExit(f"✗ ElevenLabs TTS failed: {exc}") from exc

    print(f"  ✓ voice → {output_path}")


# ---------------------------------------------------------------------------
# ffmpeg mixing
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SfxLayer:
    """A single sound-effect track to layer at a specific timestamp."""
    path: Path
    start_seconds: float
    volume: float = 1.0

    @classmethod
    def parse(cls, spec: str) -> "SfxLayer":
        """Parse `path:start_sec[:volume]` form. e.g. 'sfx/egg-crack.mp3:5.5:0.9'."""
        parts = spec.split(":")
        if len(parts) < 2:
            raise ValueError(f"--sfx must be 'path:start_sec[:volume]', got {spec!r}")
        path = Path(parts[0]).expanduser().resolve()
        if not path.exists():
            raise SystemExit(f"✗ SFX file not found: {path}")
        start = float(parts[1])
        volume = float(parts[2]) if len(parts) >= 3 else 1.0
        return cls(path=path, start_seconds=start, volume=volume)


def mix_audio(
    *,
    video: Path,
    music: Path,
    voice: Path | None,
    output: Path,
    music_volume: float = 0.6,
    voice_volume: float = 1.0,
    duck_threshold: float = 0.05,
    duck_ratio: float = 8.0,
    duck_attack_ms: int = 20,
    duck_release_ms: int = 300,
    sfx_layers: list[SfxLayer] | None = None,
) -> None:
    """Mix music + (optional) voice + (optional) SFX layers + video → mp4.

    All audio inputs loudnorm'd to -14 LUFS. Voice triggers sidechain-duck on
    music. SFX layers are time-positioned via ``adelay`` and mixed on top of
    the music+voice bed. Output duration is locked to the video's duration —
    we do NOT use ``-shortest``.
    """
    ffmpeg = _require("ffmpeg")
    video_dur = probe_duration(video)
    sfx_layers = sfx_layers or []
    print(f"  ⏳ mixing — video={video_dur:.2f}s, music=yes, voice={'yes' if voice else 'no'}, sfx_count={len(sfx_layers)}")

    # SFX-aware path takes a different shape because ffmpeg filter graph
    # complexity grows fast. Build it cleanly.
    if sfx_layers:
        return _mix_with_sfx(
            ffmpeg=ffmpeg, video=video, music=music, voice=voice, sfx_layers=sfx_layers,
            output=output, video_dur=video_dur,
            music_volume=music_volume, voice_volume=voice_volume,
            duck_threshold=duck_threshold, duck_ratio=duck_ratio,
            duck_attack_ms=duck_attack_ms, duck_release_ms=duck_release_ms,
        )

    # Build the filter graph based on whether voice is present
    if voice:
        # Music: loudnorm → sidechain-duck → set volume
        # Voice: loudnorm → set volume → trigger sidechain
        # Result: voice + ducked-music → trim to video duration
        filter_complex = (
            f"[1:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={music_volume}[music_norm];"
            f"[2:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={voice_volume}[voice_norm];"
            f"[voice_norm]asplit=2[voice_mix][voice_sc];"
            f"[music_norm][voice_sc]sidechaincompress="
            f"threshold={duck_threshold}:ratio={duck_ratio}:attack={duck_attack_ms}:release={duck_release_ms}"
            f"[music_ducked];"
            f"[voice_mix][music_ducked]amix=inputs=2:duration=first:dropout_transition=0[mixed];"
            f"[mixed]atrim=duration={video_dur:.3f}[final_audio]"
        )
        cmd = [
            ffmpeg, "-y",
            "-i", str(video),
            "-i", str(music),
            "-i", str(voice),
            "-filter_complex", filter_complex,
            "-map", "0:v",
            "-map", "[final_audio]",
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "192k",
            "-t", f"{video_dur:.3f}",  # belt-and-suspenders: enforce duration on output
            str(output),
        ]
    else:
        # Music-only: loudnorm → set volume → trim
        filter_complex = (
            f"[1:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={music_volume},atrim=duration={video_dur:.3f}[final_audio]"
        )
        cmd = [
            ffmpeg, "-y",
            "-i", str(video),
            "-i", str(music),
            "-filter_complex", filter_complex,
            "-map", "0:v",
            "-map", "[final_audio]",
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "192k",
            "-t", f"{video_dur:.3f}",
            str(output),
        ]

    print(f"  ⏳ ffmpeg encoding → {output.name}...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)  # noqa: S603
    if result.returncode != 0:
        # Print last 30 lines of stderr — ffmpeg filter errors are usually at the end
        stderr_tail = "\n".join(result.stderr.splitlines()[-30:])
        raise SystemExit(f"✗ ffmpeg failed:\n{stderr_tail}")

    # Verify output duration matches video duration (within 0.1s)
    out_dur = probe_duration(output)
    drift = abs(out_dur - video_dur)
    if drift > 0.1:
        print(f"  ⚠ output duration {out_dur:.3f}s vs video {video_dur:.3f}s ({drift:.3f}s drift)")
    else:
        print(f"  ✓ output duration matches video ({out_dur:.3f}s, drift {drift:.3f}s)")


# ---------------------------------------------------------------------------
# SFX-aware mixing helper
# ---------------------------------------------------------------------------


def _mix_with_sfx(
    *,
    ffmpeg: str,
    video: Path,
    music: Path,
    voice: Path | None,
    sfx_layers: list[SfxLayer],
    output: Path,
    video_dur: float,
    music_volume: float,
    voice_volume: float,
    duck_threshold: float,
    duck_ratio: float,
    duck_attack_ms: int,
    duck_release_ms: int,
) -> None:
    """Build a 3-or-4-bus filter graph: music + (voice) + SFX (positioned).

    Bus layout:
      bus_a = music (loudnorm + volume + optional sidechain-duck under voice)
      bus_b = voice (loudnorm + volume) — optional
      bus_c[i] = sfx i (loudnorm + adelay <start_ms> + volume)
      final = amix(bus_a, bus_b?, bus_c0, bus_c1, ...)
    """
    inputs: list[str] = ["-i", str(video), "-i", str(music)]
    next_idx = 2  # 0=video, 1=music
    voice_idx: int | None = None
    if voice:
        inputs.extend(["-i", str(voice)])
        voice_idx = next_idx
        next_idx += 1
    sfx_idxs: list[int] = []
    for s in sfx_layers:
        inputs.extend(["-i", str(s.path)])
        sfx_idxs.append(next_idx)
        next_idx += 1

    chains: list[str] = []
    # Music chain
    if voice is not None:
        # Music gets ducked
        chains.append(
            f"[1:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={music_volume}[music_norm]"
        )
        chains.append(
            f"[{voice_idx}:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={voice_volume}[voice_norm]"
        )
        chains.append("[voice_norm]asplit=2[voice_mix][voice_sc]")
        chains.append(
            f"[music_norm][voice_sc]sidechaincompress="
            f"threshold={duck_threshold}:ratio={duck_ratio}:attack={duck_attack_ms}:release={duck_release_ms}"
            f"[bus_a]"
        )
        bus_b_label = "[voice_mix]"
    else:
        chains.append(
            f"[1:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",volume={music_volume}[bus_a]"
        )
        bus_b_label = None

    # SFX chains: each loudnorm'd, delayed, volume'd
    sfx_labels: list[str] = []
    for i, (idx, layer) in enumerate(zip(sfx_idxs, sfx_layers), start=0):
        label = f"sfx{i}"
        delay_ms = int(layer.start_seconds * 1000)
        chains.append(
            f"[{idx}:a]loudnorm=I={LOUDNESS_TARGET_I}:TP={LOUDNESS_TARGET_TP}:LRA={LOUDNESS_TARGET_LRA}"
            f",adelay={delay_ms}|{delay_ms}"
            f",volume={layer.volume}[{label}]"
        )
        sfx_labels.append(f"[{label}]")

    # Final mix
    mix_inputs = "[bus_a]" + (bus_b_label or "") + "".join(sfx_labels)
    n_inputs = 1 + (1 if voice else 0) + len(sfx_labels)
    chains.append(
        f"{mix_inputs}amix=inputs={n_inputs}:duration=first:dropout_transition=0[mixed]"
    )
    chains.append(f"[mixed]atrim=duration={video_dur:.3f}[final_audio]")

    cmd = [ffmpeg, "-y", *inputs,
           "-filter_complex", ";".join(chains),
           "-map", "0:v", "-map", "[final_audio]",
           "-c:v", "copy",
           "-c:a", "aac", "-b:a", "192k",
           "-t", f"{video_dur:.3f}",
           str(output)]
    print(f"  ⏳ ffmpeg encoding (with {len(sfx_layers)} sfx layers) → {output.name}...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600, check=False)  # noqa: S603
    if result.returncode != 0:
        stderr_tail = "\n".join(result.stderr.splitlines()[-30:])
        raise SystemExit(f"✗ ffmpeg failed:\n{stderr_tail}")
    out_dur = probe_duration(output)
    drift = abs(out_dur - video_dur)
    if drift > 0.1:
        print(f"  ⚠ output duration {out_dur:.3f}s vs video {video_dur:.3f}s ({drift:.3f}s drift)")
    else:
        print(f"  ✓ output duration matches video ({out_dur:.3f}s, drift {drift:.3f}s)")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Layer music + voice + SFX onto a silent render or story.")
    parser.add_argument("--target", required=True, help="render-NNN | story-NNN | direct .mp4 path.")
    parser.add_argument("--music", required=True, help="Music file (mp3/wav/m4a).")
    parser.add_argument("--voice", help="Pre-recorded voiceover file. Mutually exclusive with --voice-script.")
    parser.add_argument("--voice-script", help="Script text — synthesized via ElevenLabs (requires --voice-id + ELEVENLABS_API_KEY).")
    parser.add_argument("--voice-id", help="ElevenLabs voice_id when using --voice-script.")
    parser.add_argument("--music-volume", type=float, default=0.6, help="Music volume multiplier post-loudnorm (default 0.6).")
    parser.add_argument("--voice-volume", type=float, default=1.0, help="Voice volume multiplier post-loudnorm (default 1.0).")
    parser.add_argument("--duck-threshold", type=float, default=0.05, help="Sidechain trigger threshold (default 0.05).")
    parser.add_argument("--duck-ratio", type=float, default=8.0, help="Sidechain compression ratio (default 8:1).")
    parser.add_argument(
        "--sfx", action="append", default=[],
        help="SFX layer in form 'path:start_sec[:volume]'. Repeatable.",
    )
    parser.add_argument("--no-mix", action="store_true", help="Just synthesize voice (if --voice-script); skip ffmpeg mix.")
    parser.add_argument("--output", help="Output mp4 path (default: <target-dir>/<target>-scored.mp4).")
    args = parser.parse_args()

    # Resolve target
    tgt = resolve_target(args.target)
    print(f"\n▶ scoring {tgt.target_id} ({'story' if tgt.is_story else 'render'})")
    print(f"  source: {tgt.video_path.relative_to(LAB_ROOT.parent) if tgt.video_path.is_relative_to(LAB_ROOT.parent) else tgt.video_path}")

    # Validate music
    music_path = Path(args.music).expanduser().resolve()
    if not music_path.exists():
        print(f"✗ music file not found: {music_path}", file=sys.stderr)
        return 2
    print(f"  music: {music_path.name} ({probe_duration(music_path):.2f}s)")

    # Resolve voice (file vs synthesized)
    voice_path: Path | None = None
    voice_synthesized = False
    if args.voice and args.voice_script:
        print("✗ --voice and --voice-script are mutually exclusive.", file=sys.stderr)
        return 2

    if args.voice:
        voice_path = Path(args.voice).expanduser().resolve()
        if not voice_path.exists():
            print(f"✗ voice file not found: {voice_path}", file=sys.stderr)
            return 2
        print(f"  voice: {voice_path.name} ({probe_duration(voice_path):.2f}s)")

    if args.voice_script:
        if not args.voice_id:
            print("✗ --voice-script requires --voice-id (an ElevenLabs voice_id).", file=sys.stderr)
            return 2
        voice_path = tgt.video_path.parent / f"{tgt.target_id}-vo.mp3"
        synthesize_voice(script=args.voice_script, voice_id=args.voice_id, output_path=voice_path)
        voice_synthesized = True
        if not args.no_mix:
            print(f"  voice (synthesized): {voice_path.name} ({probe_duration(voice_path):.2f}s)")

    if args.no_mix:
        if voice_synthesized:
            print(f"\n  --no-mix set; voice saved to {voice_path}")
            return 0
        print("  --no-mix and no --voice-script provided; nothing to do.", file=sys.stderr)
        return 0

    # Mix
    out_path = Path(args.output).expanduser().resolve() if args.output else (
        tgt.video_path.parent / f"{tgt.target_id}-scored.mp4"
    )
    sfx_layers = [SfxLayer.parse(s) for s in args.sfx] if args.sfx else []
    if sfx_layers:
        print("  sfx layers:")
        for s in sfx_layers:
            print(f"    • {s.path.name} @ {s.start_seconds:.2f}s vol={s.volume}")
    mix_audio(
        video=tgt.video_path,
        music=music_path,
        voice=voice_path,
        output=out_path,
        music_volume=args.music_volume,
        voice_volume=args.voice_volume,
        duck_threshold=args.duck_threshold,
        duck_ratio=args.duck_ratio,
        sfx_layers=sfx_layers,
    )

    # Sidecar metadata
    sidecar = out_path.with_suffix(".json")
    sidecar.write_text(json.dumps({
        "scored_id": out_path.stem,
        "source_target_id": tgt.target_id,
        "source_video": str(tgt.video_path),
        "music": str(music_path),
        "voice": str(voice_path) if voice_path else None,
        "voice_synthesized": voice_synthesized,
        "music_volume": args.music_volume,
        "voice_volume": args.voice_volume if voice_path else None,
        "duck_threshold": args.duck_threshold if voice_path else None,
        "duck_ratio": args.duck_ratio if voice_path else None,
        "sfx_layers": [
            {"path": str(s.path), "start_seconds": s.start_seconds, "volume": s.volume}
            for s in sfx_layers
        ],
        "loudness_target_i": LOUDNESS_TARGET_I,
        "loudness_target_tp": LOUDNESS_TARGET_TP,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }, indent=2))

    print(f"\n  ✓ scored → {out_path}")
    print(f"  ✓ sidecar → {sidecar.name}")
    print(f"\n  preview: open {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
