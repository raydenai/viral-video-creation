# Genre Prompt Library

Reusable prompt templates by genre. Each genre file is a structured Markdown template that the lab's `render.py` / `batch.py` can pull prompts from, or that you can paste fragments of into ad-hoc prompts.

## Structure

```text
prompts/genres/
├── _TEMPLATE.md            ← skeleton for new genre files
├── _references/            ← cloned read-only inspiration (gitignored)
├── cinematic.md
├── product-ad.md
├── hook-scroll-stopper.md
└── ...
```

## Why our own genres (not copy-paste)

Public GitHub repos exist with rich genre prompt libraries (e.g. [beshuaxian/higgsfield-seedance2-jineng](https://github.com/beshuaxian/higgsfield-seedance2-jineng) — 15 genres, 2-second hook framework, camera encyclopedia). **They have no LICENSE file** as of 2026-05-09, so we can't copy their content directly.

What we DO instead:

- **`scripts/sync-genre-references.sh`** clones the repo as a read-only reference at `_references/` (gitignored). Browse it, learn from it, get unstuck — but don't paste their text into our files.
- **Our genre files are original content** informed by their structural patterns (2-second hook + camera vocabulary + 3-5 example prompts) plus our own dogfooded variations.
- **Compounding advantage**: as we rate renders and `learn.py` surfaces winners, our library becomes the only one tied to actual UpMax-account performance data. They can't replicate that.

## Genre file format

Every genre file follows [`_TEMPLATE.md`](_TEMPLATE.md):

1. **Frontmatter** — name, version, default model, default duration, default aspect
2. **2-second hook bank** — 5+ first-1.5s visual descriptions that stop the scroll
3. **Camera & lighting vocabulary** — genre-specific terms that produce predictable results on Veo / Kling / Seedance
4. **Style anchors** — the locked prompt prefix that appears in every prompt for this genre
5. **Example prompts (3-5)** — full paste-ready prompts with proven structure
6. **Common failure modes** — what NOT to write for this genre
7. **Tested variants** — links to gallery render IDs that scored ★4+ in this genre

## How to add a new genre

```bash
cp prompts/genres/_TEMPLATE.md prompts/genres/<slug>.md
# Fill it in, ideally referencing _references/ for cross-pollination
# Test 5 prompts via lab/render.py
# Rate them, then update the "Tested variants" section with the winners
```

## How render.py / batch.py will use this

(Future enhancement, not yet wired) — `render.py --genre cinematic --concept "founder POV in workshop"` will:

1. Load `prompts/genres/cinematic.md`
2. Pick the matching style anchor + a hook from the bank (or LLM-generate a hook in that vocabulary)
3. Compose: `<style anchor>. <hook>. <concept>.`
4. Render via Higgsfield CLI

For now, you can paste fragments manually — the genre files are reference docs first, automation later.
