#!/usr/bin/env python3
"""Backfill hook_archetype + visual_archetype on existing render-*.json.

A one-shot helper that runs the same heuristic ``learn.py`` uses, but writes
the inferred archetype back into the render JSON so the schema-version-2
fields populate without needing manual tagging on legacy renders.

Why: pre-cc17e03e renders (the cabinet pilot's 6 entries) have the new fields
as ``null``. ``learn.py`` falls back to a heuristic for unscored hook_archetype
already, but if you ever re-rate them the explicit fields take precedence —
this script writes the heuristic guess as the explicit value so the resolution
order is consistent.

Usage::

    # Dry-run — show what would change, write nothing
    ./venv/bin/python projects/viral-video-creation/lab/backfill_archetypes.py --dry-run

    # Apply
    ./venv/bin/python projects/viral-video-creation/lab/backfill_archetypes.py

    # Override archetype for a specific render
    ./venv/bin/python projects/viral-video-creation/lab/backfill_archetypes.py \\
        --render render-001 --hook loss-aversion --visual stakes

The heuristic only writes if the field is currently ``None`` — never overwrites
an explicit human-set value.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
GALLERY = LAB_ROOT / "gallery"


HOOK_KEYWORDS: dict[str, tuple[str, ...]] = {
    "pattern-interrupt": ("locked", "static", "negative space", "dead-center", "rule of thirds", "silent"),
    "curiosity-gap": ("pov", "first-person", "what happens", "you'll never", "this one"),
    "loss-aversion": ("stop", "ruining", "voiding", "destroying", "losing", "without knowing"),
    "contrast": ("everyone says", "they told you", "actually", "the opposite", "wrong"),
    "social-proof": ("creators", "customers", "clients", "thousands", "track record"),
}

VISUAL_KEYWORDS: dict[str, tuple[str, ...]] = {
    "visual-surprise": ("impossible", "frozen", "perfectly stacked", "violently growing", "ember"),
    "pov-curiosity": ("pov", "first-person"),
    "pattern-interrupt": ("locked", "static", "single", "negative space", "dead-center"),
    "stakes": ("falling", "about to", "mid-air", "cracking", "tense"),
    "reveal": ("silhouette", "back of", "back-of", "contour", "obscured", "weathered hands"),
}


def classify(text: str, keyword_map: dict[str, tuple[str, ...]]) -> str | None:
    """Return the first archetype whose keywords match, or None."""
    if not text:
        return None
    text_lower = text.lower()
    for archetype, words in keyword_map.items():
        if any(w in text_lower for w in words):
            return archetype
    return None


def backfill_render(meta_path: Path, *, dry_run: bool) -> tuple[bool, str]:
    """Returns (changed, summary)."""
    try:
        data = json.loads(meta_path.read_text())
    except (json.JSONDecodeError, OSError) as exc:
        return False, f"unreadable: {exc}"

    text = (data.get("hook") or data.get("prompt") or data.get("notes") or "")

    changes: list[str] = []
    if data.get("hook_archetype") is None:
        guess = classify(text, HOOK_KEYWORDS)
        if guess:
            data["hook_archetype"] = guess
            changes.append(f"hook={guess}")
    if data.get("visual_archetype") is None:
        guess = classify(text, VISUAL_KEYWORDS)
        if guess:
            data["visual_archetype"] = guess
            changes.append(f"visual={guess}")

    if not changes:
        return False, "no inference"
    if not dry_run:
        meta_path.write_text(json.dumps(data, indent=2))
    return True, ", ".join(changes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Backfill archetype fields on existing renders.")
    parser.add_argument("--dry-run", action="store_true", help="Show changes, write nothing.")
    parser.add_argument("--render", help="Override archetype for a single render_id (with --hook/--visual).")
    parser.add_argument("--hook", help="Set hook_archetype explicitly (use with --render).")
    parser.add_argument("--visual", help="Set visual_archetype explicitly (use with --render).")
    args = parser.parse_args()

    if args.render:
        if not (args.hook or args.visual):
            print("✗ --render requires --hook and/or --visual.", file=sys.stderr)
            return 2
        matches = list(GALLERY.rglob(f"{args.render}.json"))
        if not matches:
            print(f"✗ render '{args.render}' not found.", file=sys.stderr)
            return 2
        meta_path = matches[0]
        data = json.loads(meta_path.read_text())
        changes = []
        if args.hook:
            data["hook_archetype"] = args.hook
            changes.append(f"hook={args.hook}")
        if args.visual:
            data["visual_archetype"] = args.visual
            changes.append(f"visual={args.visual}")
        if not args.dry_run:
            meta_path.write_text(json.dumps(data, indent=2))
        print(f"{'(dry-run) ' if args.dry_run else ''}{args.render}: {', '.join(changes)}")
        return 0

    # Heuristic backfill across all renders
    metas = sorted(GALLERY.rglob("render-*.json"))
    changed = 0
    skipped = 0
    print(f"\n▶ scanning {len(metas)} render-*.json files...")
    for meta in metas:
        was_changed, summary = backfill_render(meta, dry_run=args.dry_run)
        marker = "✓" if was_changed else "·"
        print(f"  {marker} {meta.relative_to(GALLERY)} — {summary}")
        if was_changed:
            changed += 1
        else:
            skipped += 1

    print(f"\n  {'(dry-run) ' if args.dry_run else ''}{changed} changed, {skipped} unchanged.")
    if args.dry_run and changed:
        print("  re-run without --dry-run to apply.")
    elif changed:
        print("  next: ./venv/bin/python projects/viral-video-creation/lab/learn.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
