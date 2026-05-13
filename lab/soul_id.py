#!/usr/bin/env python3
"""Soul ID training workflow — train a custom character reference.

Higgsfield's Soul 2.0 model accepts 5-20 reference images and produces a
``soul_id`` you can pass to video generations for cross-shot face consistency.
This wraps the CLI with an idempotent flow that stores the resulting soul_id
at ``characters/<name>/soul_id.txt`` so future renders can reference it.

Usage::

    # Train Marcus from images already dropped in characters/marcus/refs/
    ./venv/bin/python projects/viral-video-creation/lab/soul_id.py train \\
        --character marcus

    # Quote (cost is fixed ~50 credits, surfaced from account balance pre/post)
    ./venv/bin/python projects/viral-video-creation/lab/soul_id.py train \\
        --character marcus --dry-run

    # Force re-training (overwrites soul_id.txt)
    ./venv/bin/python projects/viral-video-creation/lab/soul_id.py train \\
        --character marcus --force

    # List trained Soul IDs (delegates to higgsfield CLI)
    ./venv/bin/python projects/viral-video-creation/lab/soul_id.py list

Idempotence: if ``characters/<name>/soul_id.txt`` already exists, ``train``
no-ops with a hint to use ``--force``. This prevents accidental ~50-credit
re-training on a session that re-runs the script.

Image discovery: globs ``characters/<name>/refs/*.{jpg,jpeg,png,webp}``,
sorted alphabetically. Cap at 20 per the Higgsfield CLI limit (``5–20``).
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

LAB_ROOT = Path(__file__).resolve().parent.parent
CHARACTERS_DIR = LAB_ROOT / "characters"

MIN_IMAGES = 5
MAX_IMAGES = 20  # Higgsfield CLI hard cap
SOUL_MODELS = ("soul-2", "soul-cinematic")


# ---------------------------------------------------------------------------
# Image discovery
# ---------------------------------------------------------------------------


def _discover_refs(character: str) -> list[Path]:
    refs_dir = CHARACTERS_DIR / character / "refs"
    if not refs_dir.is_dir():
        raise SystemExit(f"✗ no refs directory at {refs_dir}")
    images: list[Path] = []
    for ext in ("jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG", "WEBP"):
        images.extend(refs_dir.glob(f"*.{ext}"))
    # Dedupe (case-insensitive filesystems double-count)
    seen: set[str] = set()
    deduped: list[Path] = []
    for p in sorted(images):
        if p.name.lower() not in seen:
            deduped.append(p)
            seen.add(p.name.lower())
    return deduped


# ---------------------------------------------------------------------------
# Account balance for cost confirmation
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
        return input(f"{question} [y/N]: ").strip().lower() in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return False


# ---------------------------------------------------------------------------
# Subcommands
# ---------------------------------------------------------------------------


def cmd_train(args: argparse.Namespace) -> int:
    char_dir = CHARACTERS_DIR / args.character
    if not char_dir.is_dir():
        print(f"✗ no character directory at {char_dir}", file=sys.stderr)
        print(f"  scaffold: mkdir -p {char_dir}/refs && drop {MIN_IMAGES}-{MAX_IMAGES} images", file=sys.stderr)
        return 2

    soul_id_file = char_dir / "soul_id.txt"
    if soul_id_file.exists() and not args.force:
        existing = soul_id_file.read_text().strip()
        print(f"✓ {args.character} already has a Soul ID: {existing}")
        print("  (use --force to retrain — costs ~50 credits)")
        return 0

    images = _discover_refs(args.character)
    n = len(images)

    if n < MIN_IMAGES:
        print(f"✗ {args.character}: only {n} images in refs/, need {MIN_IMAGES}-{MAX_IMAGES}", file=sys.stderr)
        return 2

    if n > MAX_IMAGES:
        print(f"⚠ {args.character}: {n} images found, capping at {MAX_IMAGES} (Higgsfield CLI limit)")
        images = images[:MAX_IMAGES]
        n = MAX_IMAGES

    print(f"\n▶ training Soul ID for '{args.character}' ({args.soul_model}) with {n} images")
    for img in images:
        print(f"  • {img.relative_to(char_dir)}")

    balance = _account_balance()
    print("\n  estimated cost: ~50 credits (Higgsfield Soul 2.0)")
    if balance is not None:
        print(f"  balance: {balance} cr → ~{balance - 50} cr after training")

    if args.dry_run:
        print("\n  (dry-run — not training)")
        return 0

    if not args.yes and not _confirm(f"  spend ~50 credits to train {args.character}?"):
        print("  ✗ aborted.")
        return 1

    # Kick off training. The wrapper passes paths directly; CLI auto-uploads.
    print("\n  ⏳ submitting training job — paths auto-upload, this may take 1-3 min...")
    try:
        soul_id = higgsfield_cli.create_soul_id(
            display_name=args.character.title(),
            image_paths=[str(p) for p in images],
        )
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"\n✗ training submission failed: {exc}", file=sys.stderr)
        if exc.stderr:
            print(f"  stderr: {exc.stderr.strip()[:600]}", file=sys.stderr)
        return 2

    print(f"  ✓ training submitted: soul_id={soul_id}")
    print("\n  ⏳ waiting for training to complete (typical 5-15 min)...")
    started = time.time()
    try:
        higgsfield_cli.wait_soul_id(soul_id=soul_id, timeout_minutes=args.timeout_minutes)
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"\n✗ training did not complete cleanly: {exc}", file=sys.stderr)
        print("  the soul_id may still be salvageable — check `soul-id list` later.", file=sys.stderr)
        return 2

    elapsed = int(time.time() - started)
    soul_id_file.write_text(soul_id + "\n")
    print(f"  ✓ training complete in {elapsed}s")
    print(f"  ✓ saved soul_id to {soul_id_file.relative_to(LAB_ROOT)}")

    new_balance = _account_balance()
    if balance is not None and new_balance is not None:
        spent = balance - new_balance
        print(f"\n  spent: {spent} credits (balance: {new_balance})")

    print("\n  use it in renders:")
    print("    ./venv/bin/python projects/viral-video-creation/lab/render.py \\")
    print(f"      --prompt '...' --soul-id {soul_id}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    """Delegate to the CLI; format consistently with our other tools."""
    try:
        result = higgsfield_cli._run_cli(["soul-id", "list"], timeout=30)  # noqa: SLF001
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"✗ soul-id list failed: {exc}", file=sys.stderr)
        return 2
    print(result.stdout)

    # Also show locally-tracked Soul IDs
    print("\nLocally tracked (characters/<name>/soul_id.txt):")
    found = False
    for char_dir in sorted(CHARACTERS_DIR.iterdir() if CHARACTERS_DIR.exists() else []):
        if not char_dir.is_dir():
            continue
        sid_file = char_dir / "soul_id.txt"
        if sid_file.exists():
            print(f"  • {char_dir.name}: {sid_file.read_text().strip()}")
            found = True
    if not found:
        print("  (none yet — run `soul_id.py train --character <name>`)")
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    """Inspect one Soul ID via the CLI."""
    try:
        result = higgsfield_cli._run_cli(  # noqa: SLF001
            ["soul-id", "get", args.soul_id], timeout=30
        )
    except higgsfield_cli.HiggsfieldCliError as exc:
        print(f"✗ soul-id get failed: {exc}", file=sys.stderr)
        return 2
    print(result.stdout)
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Soul ID training workflow.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_train = sub.add_parser("train", help="Train a Soul ID from characters/<name>/refs/.")
    p_train.add_argument("--character", required=True, help="Character slug (matches characters/<name>/).")
    p_train.add_argument(
        "--soul-model", default="soul-2", choices=SOUL_MODELS,
        help="Soul 2.0 (general) vs Soul Cinematic (film-look).",
    )
    p_train.add_argument("--force", action="store_true", help="Retrain even if soul_id.txt exists.")
    p_train.add_argument("--dry-run", action="store_true", help="Quote and validate; do not spend.")
    p_train.add_argument("--yes", action="store_true", help="Skip the confirmation prompt.")
    p_train.add_argument("--timeout-minutes", type=int, default=30, help="Max wait for training (default 30m).")
    p_train.set_defaults(func=cmd_train)

    p_list = sub.add_parser("list", help="List all Soul IDs (CLI + local).")
    p_list.set_defaults(func=cmd_list)

    p_get = sub.add_parser("get", help="Inspect a single Soul ID.")
    p_get.add_argument("soul_id", help="Soul ID to inspect.")
    p_get.set_defaults(func=cmd_get)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
