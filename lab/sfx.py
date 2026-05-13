#!/usr/bin/env python3
"""ElevenLabs Sound Effects — text-to-SFX generation.

Generates bespoke sound effects from text prompts via the ElevenLabs Sound
Effects API. Use for hero moments in narrative video — egg cracking, dragon
roar, magical shimmer, wing whoosh, sword clash, etc. — that the music bed
alone can't carry.

Pairs with ``lab/score.py``: generate the SFX here, then layer them at
specific timestamps via ``score.py --sfx <path:start_sec[:volume]>``.

Usage::

    # Generate a single SFX
    ./venv/bin/python projects/viral-video-creation/lab/sfx.py generate \\
        --prompt "egg cracking open with magical chime" \\
        --duration 2.0 \\
        --output sfx/egg-crack.mp3

    # Generate a full SFX bank from a shotlist's sfx_plan
    ./venv/bin/python projects/viral-video-creation/lab/sfx.py bank \\
        --shotlist stories/2026-05-09-dragon-story/shotlist.yaml \\
        --out-dir sfx/dragon-story/

The bank command reads a ``sfx_plan`` array from the shotlist YAML:

    sfx_plan:
      - id: egg-crack
        prompt: "magical egg cracking open with crystalline chime"
        duration: 2.0
        start_seconds: 5.5  # offset into the final concat
      - id: dragon-roar
        prompt: "small playful baby dragon chirp with magical resonance"
        duration: 1.5
        start_seconds: 7.0

Costs: ElevenLabs Sound Effects pricing depends on plan. Free tier supports
testing; paid plans scale. Each SFX generation is one API call.

Requires ``ELEVENLABS_API_KEY`` in env.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

import yaml

LAB_ROOT = Path(__file__).resolve().parent.parent
SFX_API_URL = "https://api.elevenlabs.io/v1/sound-generation"


def _api_key() -> str:
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        raise SystemExit("✗ ELEVENLABS_API_KEY not set. Source .env or export it.")
    return key


def generate_sfx(*, prompt: str, duration: float, output_path: Path) -> dict:
    """Generate a single SFX file via ElevenLabs API."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps({
        "text": prompt,
        "duration_seconds": duration,
        "prompt_influence": 0.7,  # 0-1; higher = follows prompt more strictly, less variation
    }).encode()

    req = urllib.request.Request(  # noqa: S310 (URL is fixed ElevenLabs endpoint)
        SFX_API_URL,
        data=payload,
        headers={
            "xi-api-key": _api_key(),
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    print(f"  ⏳ ElevenLabs SFX: {prompt[:60]!r} ({duration}s)...")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:  # noqa: S310
            content = resp.read()
            if len(content) < 1000:
                # Probably an error response disguised as audio
                raise SystemExit(f"✗ unexpectedly small response ({len(content)} bytes): {content[:200]!r}")
            output_path.write_bytes(content)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace") if hasattr(exc, "read") else ""
        raise SystemExit(f"✗ ElevenLabs SFX HTTP {exc.code}: {body[:500]}") from exc
    except Exception as exc:  # noqa: BLE001
        raise SystemExit(f"✗ ElevenLabs SFX failed: {exc}") from exc

    return {
        "prompt": prompt,
        "duration_seconds": duration,
        "output_path": str(output_path),
        "size_bytes": output_path.stat().st_size,
    }


def cmd_generate(args: argparse.Namespace) -> int:
    output = Path(args.output).expanduser().resolve()
    record = generate_sfx(prompt=args.prompt, duration=args.duration, output_path=output)
    print(f"  ✓ {output} ({record['size_bytes']} bytes)")
    return 0


def cmd_bank(args: argparse.Namespace) -> int:
    """Generate a full bank of SFX from a shotlist's sfx_plan field."""
    shotlist_path = Path(args.shotlist).expanduser().resolve()
    if not shotlist_path.exists():
        print(f"✗ shotlist not found: {shotlist_path}", file=sys.stderr)
        return 2
    shotlist = yaml.safe_load(shotlist_path.read_text())
    sfx_plan = shotlist.get("sfx_plan", [])
    if not sfx_plan:
        print(f"✗ shotlist has no sfx_plan: {shotlist_path}", file=sys.stderr)
        return 2
    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n▶ generating {len(sfx_plan)} SFX into {out_dir.relative_to(LAB_ROOT.parent)}/")
    bank: list[dict] = []
    for sfx in sfx_plan:
        sid = sfx.get("id") or f"sfx-{len(bank)+1:02d}"
        prompt = sfx.get("prompt")
        if not prompt:
            print(f"  ⚠ skipping {sid}: no prompt")
            continue
        duration = float(sfx.get("duration", 2.0))
        output_path = out_dir / f"{sid}.mp3"
        record = generate_sfx(prompt=prompt, duration=duration, output_path=output_path)
        record["id"] = sid
        record["start_seconds"] = sfx.get("start_seconds")
        record["volume"] = sfx.get("volume", 1.0)
        bank.append(record)

    manifest = out_dir / "manifest.json"
    manifest.write_text(json.dumps({
        "shotlist": str(shotlist_path),
        "generated_count": len(bank),
        "sfx": bank,
    }, indent=2))
    print(f"\n  ✓ {len(bank)} SFX generated. Manifest: {manifest}")
    print("  to layer into a render: pass each as --sfx <path>:<start_sec>:<volume> to lab/score.py")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="ElevenLabs Sound Effects — text-to-SFX.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_gen = sub.add_parser("generate", help="Generate a single SFX file.")
    p_gen.add_argument("--prompt", required=True, help="Text describing the sound effect.")
    p_gen.add_argument("--duration", type=float, default=2.0, help="Duration in seconds (max ~22).")
    p_gen.add_argument("--output", required=True, help="Output mp3 path.")
    p_gen.set_defaults(func=cmd_generate)

    p_bank = sub.add_parser("bank", help="Generate a bank of SFX from a shotlist's sfx_plan.")
    p_bank.add_argument("--shotlist", required=True, help="Path to shotlist YAML with sfx_plan.")
    p_bank.add_argument("--out-dir", required=True, help="Directory to write SFX bank into.")
    p_bank.set_defaults(func=cmd_bank)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
