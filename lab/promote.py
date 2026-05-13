#!/usr/bin/env python3
"""3-Layer UGC promotion — promote a winning render up the testing layers.

The lab's testing pyramid (per Meta + VideoAI 2026 research):

    Layer 1: PSYCHOLOGICAL HOOKS (covered by `lab/batch.py`)
       ↓ winners promote up
    Layer 2: MESSAGE / VALUE-PROP testing
       ↓ winners promote up
    Layer 3: VARIATION OF WINNERS (anti-fatigue, expand reach)

This script generates Layer 2 or Layer 3 variants from a ★4+ render. It uses
the Anthropic API (claude-sonnet-4-6) to generate prompt variations that hold
one dimension constant while varying another, then dispatches them via the
existing higgsfield CLI wrapper.

Layer 2 (``--layer 2``):
  HOLDS the visual hook + cinematography from the source render.
  VARIES the value-proposition / message angle. Useful for finding which
  framing converts after you know which visual stops the scroll.
  Output: 5 renders with the same visual style + 5 different angles.

Layer 3 (``--layer 3``):
  HOLDS the message + angle.
  VARIES the visual styling (lighting / camera / pacing / setting).
  Useful for fighting hook fatigue (14-18 day lifespan per Billo research)
  and expanding reach across micro-audiences who respond to different aesthetics.
  Output: 5 renders with the same message + 5 different visual interpretations.

Usage::

    # Promote a render to Layer 2 (5 message variants of the same hook)
    ./venv/bin/python projects/viral-video-creation/lab/promote.py \\
        --from render-005 --layer 2 --niche cabinet-maker

    # Layer 3 (5 visual variants of the same message)
    ./venv/bin/python projects/viral-video-creation/lab/promote.py \\
        --from render-005 --layer 3

    # Quote only:
    ./venv/bin/python projects/viral-video-creation/lab/promote.py \\
        --from render-005 --layer 2 --dry-run

Each promoted render is archived as ``gallery/YYYY-MM-DD/render-NNN.json`` with
a shared ``promotion_id`` and a ``source_render_id`` pointing back to the
original. ``learn.py`` will surface promotion chains automatically.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

GALLERY = Path(__file__).resolve().parent.parent / "gallery"
ANTHROPIC_MODEL = "claude-sonnet-4-6"
DEFAULT_VARIANT_COUNT = 5


# ---------------------------------------------------------------------------
# Source render lookup
# ---------------------------------------------------------------------------


def _find_render(render_id: str) -> dict:
    """Find a render's JSON metadata by render_id (e.g. 'render-005')."""
    for meta in GALLERY.rglob(f"{render_id}.json"):
        try:
            return json.loads(meta.read_text())
        except (json.JSONDecodeError, OSError):
            continue
    raise SystemExit(f"✗ render '{render_id}' not found in {GALLERY}")


# ---------------------------------------------------------------------------
# Anthropic variant generation
# ---------------------------------------------------------------------------


def _claude_client():
    try:
        import anthropic
    except ImportError as exc:
        raise SystemExit("✗ anthropic SDK not installed. `pip install anthropic` in the venv.") from exc
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("✗ ANTHROPIC_API_KEY not set. Source .env or export it.")
    return anthropic.Anthropic(api_key=api_key)


LAYER_2_SYSTEM = """You are a viral-video creative director. The user has a Higgsfield video that scored ★4+. The visual is locked. Your job: generate {n} alternative VALUE-PROPOSITION ANGLES targeting different audience segments / motivations / objections. Same visual, different what-it-promises.

Rules:
- Each variant is a complete prompt block, ready to send to Higgsfield Veo 3.1.
- Keep the EXACT cinematography, framing, lighting, and subject from the source. Only change what the video implicitly promises.
- Vary the *angle* across variants: e.g. status, fear-of-loss, curiosity, social proof, contrast, transformation. Pick {n} different psychological levers.
- Each variant should be 2-4 sentences max. No on-screen text descriptions in the prompt (captions are layered separately).
- Output ONLY the {n} prompt blocks, separated by `\\n---\\n`. No commentary, no numbering, no headers."""

LAYER_3_SYSTEM = """You are a viral-video creative director. The user has a Higgsfield video that hit ★4+ at Layer 2 (message confirmed). Hook fatigue is 14-18 days. Your job: generate {n} STYLISTIC VARIANTS that keep the same value-proposition but reskin the visual to extend the campaign's lifespan and expand reach across micro-audiences with different aesthetic preferences.

Rules:
- Each variant is a complete prompt block, ready to send to Higgsfield Veo 3.1.
- Keep the EXACT MESSAGE / value proposition from the source render. Only change the visual interpretation.
- Vary across these dimensions, picking different combinations per variant:
  * Lighting (warm tungsten / cold daylight / golden hour / single-source dramatic)
  * Camera (locked-off / handheld / push-in / dolly / macro)
  * Setting (workshop / kitchen / outdoor / studio / abstract)
  * Pacing implication (slow contemplative / urgent / rhythmic)
  * Subject framing (POV / hero / detail / wide)
- Each variant: 2-4 sentences max. No on-screen text in the prompt.
- Output ONLY the {n} prompt blocks separated by `\\n---\\n`. No commentary."""


def generate_variants(*, source_prompt: str, source_notes: str, layer: int, n: int, niche: str | None) -> list[str]:
    client = _claude_client()
    system = (LAYER_2_SYSTEM if layer == 2 else LAYER_3_SYSTEM).format(n=n)

    user_parts = [f"SOURCE PROMPT (★4+ render):\n\n{source_prompt}"]
    if source_notes:
        user_parts.append(f"\nRATER NOTES on what worked:\n{source_notes}")
    if niche:
        user_parts.append(f"\nNICHE: {niche}")
    user_parts.append(f"\nGenerate {n} variants now. Output ONLY the prompts separated by `---`.")
    user = "\n".join(user_parts)

    print(f"\n  ⏳ asking {ANTHROPIC_MODEL} for {n} Layer {layer} variants...")
    resp = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=2048,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    text = "".join(b.text for b in resp.content if hasattr(b, "text"))
    variants = [v.strip() for v in text.split("\n---\n") if v.strip()]
    if len(variants) != n:
        # Resilient fallback: try alternate separator
        alt = [v.strip() for v in text.split("---") if v.strip()]
        if len(alt) == n:
            variants = alt
        else:
            print(f"  ⚠ expected {n} variants, got {len(variants)} (separator detection imperfect)")
    return variants[:n]


# ---------------------------------------------------------------------------
# Render dispatch (parallel) + gallery archival
# ---------------------------------------------------------------------------


def _today_dir() -> Path:
    d = GALLERY / datetime.now().strftime("%Y-%m-%d")
    d.mkdir(parents=True, exist_ok=True)
    return d


def _next_render_number(day_dir: Path) -> int:
    existing = sorted(day_dir.glob("render-*.json"))
    return int(existing[-1].stem.split("-")[-1]) + 1 if existing else 1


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


def _render_one(*, prompt: str, source: dict) -> tuple[str, str | None, int, str | None]:
    """Returns (prompt, output_url, cost, error)."""
    model = source.get("model", "veo3_1")
    aspect = source.get("aspect_ratio", "9:16")
    duration = int(source.get("duration") or 4)
    quality = source.get("quality", "basic")
    soul_id = source.get("soul_id")
    image_path = source.get("image_path")

    try:
        cost = higgsfield_cli.cost_video(
            model=model,
            prompt=prompt,
            aspect_ratio=aspect,
            duration=duration,
            quality=quality,
            image_path=image_path,
            soul_id=soul_id,
        )
    except higgsfield_cli.HiggsfieldCliError as exc:
        return prompt, None, 0, f"cost-quote failed: {exc}"

    try:
        result = higgsfield_cli.create_video(
            model=model,
            prompt=prompt,
            aspect_ratio=aspect,
            duration=duration,
            quality=quality,
            image_path=image_path,
            soul_id=soul_id,
        )
    except higgsfield_cli.HiggsfieldCliError as exc:
        return prompt, None, cost, f"render failed: {exc}"

    return prompt, result.output_url, cost, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Promote a winning render up the UGC testing layers.")
    parser.add_argument("--from", dest="source_render", required=True, help="Source render_id (e.g. render-005).")
    parser.add_argument("--layer", type=int, choices=[2, 3], required=True, help="Layer to promote to (2=message, 3=variation).")
    parser.add_argument("--count", type=int, default=DEFAULT_VARIANT_COUNT, help=f"Number of variants (default {DEFAULT_VARIANT_COUNT}).")
    parser.add_argument("--niche", help="Optional niche hint for Claude (e.g. 'cabinet-maker', 'hvac').")
    parser.add_argument("--max-batch-cost", type=int, default=200, help="Abort if total cost exceeds this.")
    parser.add_argument("--dry-run", action="store_true", help="Generate variants, quote, but never spend.")
    parser.add_argument("--yes", action="store_true", help="Skip the confirmation prompt.")
    args = parser.parse_args()

    source = _find_render(args.source_render)
    src_rating = source.get("rating")
    src_prompt = source.get("prompt", "")
    src_notes = source.get("notes", "")

    print(f"\n▶ promoting {args.source_render} to Layer {args.layer}")
    if src_rating is None or src_rating < 4:
        print(f"  ⚠ source rating: {src_rating} (recommend ★4+ for promotion — proceeding anyway)")
    else:
        print(f"  source rating: ★{src_rating}")
    print(f"  source prompt: {src_prompt[:120]}...")

    # Generate variants via Anthropic
    variants = generate_variants(
        source_prompt=src_prompt,
        source_notes=src_notes,
        layer=args.layer,
        n=args.count,
        niche=args.niche,
    )
    if not variants:
        print("✗ no variants generated. Check Claude output.", file=sys.stderr)
        return 2

    promotion_id = uuid.uuid4().hex[:8]
    print(f"\n  promotion_id={promotion_id} — {len(variants)} variants generated:")
    for i, v in enumerate(variants, 1):
        print(f"    [{i}] {v[:100]}{'...' if len(v) > 100 else ''}")

    # Cost-quote each variant
    print(f"\n  ⏳ quoting {len(variants)} variants...")
    quotes: list[tuple[str, int]] = []
    for v in variants:
        try:
            cost = higgsfield_cli.cost_video(
                model=source.get("model", "veo3_1"),
                prompt=v,
                aspect_ratio=source.get("aspect_ratio", "9:16"),
                duration=int(source.get("duration") or 4),
                quality=source.get("quality", "basic"),
                image_path=source.get("image_path"),
                soul_id=source.get("soul_id"),
            )
        except higgsfield_cli.HiggsfieldCliError as exc:
            print(f"  ✗ quote failed: {exc}", file=sys.stderr)
            return 2
        quotes.append((v, cost))

    total = sum(c for _, c in quotes)
    print(f"\n  total: {total} credits across {len(quotes)} variants")

    if total > args.max_batch_cost:
        print(f"  ✗ {total} > --max-batch-cost {args.max_batch_cost}.", file=sys.stderr)
        return 1
    if args.dry_run:
        print("  (dry-run — variants not rendered)")
        return 0
    if not args.yes and not _confirm(f"  spend {total} credits on Layer {args.layer} promotion?"):
        print("  ✗ aborted.")
        return 1

    # Render in parallel
    print(f"\n  ⏳ rendering {len(quotes)} variants in parallel...\n")
    started_at = datetime.now(timezone.utc).isoformat()
    results: list[tuple[str, str | None, int, str | None]] = []
    with ThreadPoolExecutor(max_workers=len(quotes)) as pool:
        futures = {pool.submit(_render_one, prompt=v, source=source): v for v, _ in quotes}
        for fut in as_completed(futures):
            result = fut.result()
            results.append(result)
            v, url, cost, err = result
            if err:
                print(f"    ✗ {v[:60]} :: {err}")
            else:
                print(f"    ✓ {v[:60]} → {url}")

    # Archive
    day_dir = _today_dir()
    for i, (variant_prompt, url, cost, err) in enumerate(results, start=1):
        n = _next_render_number(day_dir)
        base = day_dir / f"render-{n:03d}"
        mp4_path = base.with_suffix(".mp4")
        meta_path = base.with_suffix(".json")

        downloaded = bool(url) and _download(url, mp4_path)

        meta = {
            "render_id": base.name,
            "promotion_id": promotion_id,
            "promotion_layer": args.layer,
            "promotion_index": i,
            "promotion_total": len(results),
            "source_render_id": args.source_render,
            "timestamp": started_at,
            "prompt": variant_prompt,
            "model": source.get("model", "veo3_1"),
            "aspect_ratio": source.get("aspect_ratio", "9:16"),
            "duration": source.get("duration"),
            "quality": source.get("quality"),
            "image_path": source.get("image_path"),
            "soul_id": source.get("soul_id"),
            "credits_charged": cost,
            "credits_billed": None,
            "output_url": url,
            "local_path": str(mp4_path) if downloaded else None,
            "error": err,
            "rating": None,
            "notes": f"Layer {args.layer} promotion of {args.source_render} (niche={args.niche or 'unspecified'})",
            "self_thumbstop": None,
            "predicted_hold_15s": None,
            "vbench_axes": {
                "subject_consistency": None,
                "motion_smoothness": None,
                "imaging_quality": None,
                "physics_plausibility": None,
                "creativity": None,
            },
            # Promotions inherit ad-intent from source. Layer 2/3 work is ad-bound by default.
            "intended_use": source.get("intended_use", "ad"),
            "ad_platforms": source.get("ad_platforms", []),
            "ai_disclosure_required": True,  # promotions are typically for paid distribution
            "target_persona": source.get("target_persona"),
            "pas_phase": None,
            "micro_hook_count": None,
        }
        meta_path.write_text(json.dumps(meta, indent=2))

    succeeded = sum(1 for _, url, _, _ in results if url)
    print(f"\n  done. promotion_id={promotion_id}  {succeeded}/{len(results)} succeeded")
    print(f"  rate the new variants in {day_dir.relative_to(GALLERY.parent)}/")
    print("  promote winners to Layer 3: `promote.py --from render-NNN --layer 3`")
    return 0


if __name__ == "__main__":
    sys.exit(main())
