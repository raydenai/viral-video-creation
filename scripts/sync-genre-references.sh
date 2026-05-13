#!/usr/bin/env bash
# Clone (or refresh) read-only inspiration repos into prompts/genres/_references/.
#
# These repos have NO LICENSE file at last check (2026-05-09), so we don't copy
# their content into our genre files. We clone them as reference material we can
# browse for cross-pollination, and our genre files cite them for attribution.
#
# Usage:
#   ./scripts/sync-genre-references.sh
#
# The _references/ directory is gitignored. Re-run anytime to pull updates.

set -euo pipefail

LAB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF_DIR="$LAB_DIR/prompts/genres/_references"
mkdir -p "$REF_DIR"

# repo_slug → local_dir_name
REPOS=(
  "beshuaxian/higgsfield-seedance2-jineng:beshuaxian-seedance2"
  "OSideMedia/higgsfield-ai-prompt-skill:osidemedia-prompt-skill"
  "AKCodez/higgsfield-claude-skills:akcodez-skills"
)

for entry in "${REPOS[@]}"; do
  slug="${entry%:*}"
  dir="${entry#*:}"
  target="$REF_DIR/$dir"

  if [[ -d "$target/.git" ]]; then
    echo "→ updating $slug"
    git -C "$target" pull --quiet --depth 1
  else
    echo "→ cloning $slug"
    rm -rf "$target"
    git clone --quiet --depth 1 "https://github.com/$slug.git" "$target"
  fi
done

echo ""
echo "✓ synced ${#REPOS[@]} reference repos to $REF_DIR/"
echo "  reminder: read-only, do NOT copy content into our genre files"
