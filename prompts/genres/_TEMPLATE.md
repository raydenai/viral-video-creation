---
genre: <slug>
version: 0.1
default_model: veo3_1
default_duration: 4
default_aspect: "9:16"
default_quality: basic
---

# <Genre Name> — Prompt Library

One-paragraph description: when to reach for this genre, what aesthetic it produces, what it's NOT for.

## Style anchor (locked)

The phrase that opens every prompt in this genre. Locks lighting, lens, mood, framing, motion. Should be 1–2 sentences max.

> *Replace this with your style anchor. Example for `cinematic`: "Cinematic 35mm anamorphic, naturalistic film grain, shallow depth of field, golden-hour key light with deep practicals, photoreal documentary feel."*

## 2-second hook bank

The first 1.5 seconds of the video must stop the scroll. Each entry below is a complete first-shot description (visual only — captions are layered separately). Mix and match into prompts.

- *Hook description 1 — what's visible in the very first frame, with a concrete subject + lighting cue.*
- *Hook description 2.*
- *Hook description 3.*
- *(target: 5+ entries; cycle through them when batching via `lab/batch.py`)*

## Camera & motion vocabulary

Words that produce reliable results on Veo / Kling / Seedance for this genre. Avoid synonyms — use this exact vocabulary so we can rate which terms compound.

- **Push-in / pull-out**: <when to use, what it looks like>
- **Locked-off**: <when, what>
- **Handheld / Steadicam / dolly / crane**: <when, what>
- **Slow pan / whip pan**: <when>
- **Macro / wide / 3/4 / over-the-shoulder**: <when>

## Lighting vocabulary

- **Key light direction**: e.g. "key from camera-left, 45°"
- **Practicals**: e.g. "warm tungsten practicals in deep background"
- **Ratio**: e.g. "2:1 high contrast for noir; 4:1 flat for product"
- **Color palette anchor**: e.g. "warm amber + steel blue dyad" or "monochrome cool"

## Example prompts (3–5)

Each example is a full paste-ready prompt. After you generate, link the gallery render-NNN below.

### Example 1 — <one-line concept>

```text
<full prompt text here, opening with the style anchor>
```

- Default params: `--model veo3_1 --aspect 9:16 --duration 4 --quality basic`
- Cost: ~16.5 credits
- Tested: ☐ pending / ✅ render-NNN (★N)

### Example 2 — <one-line concept>

…

## Common failure modes (what NOT to do)

- *Pattern that consistently produces "AI slop" in this genre — e.g. "DON'T add cinematic AND dramatic AND epic to the same prompt; pick one — Veo over-saturates the lighting and the result reads as fake."*
- *…*

## Tested variants (rated ★4+)

Once you have rated renders, list them here so the patterns compound.

| render | model | duration | rating | what worked |
| --- | --- | --- | --- | --- |
| (none yet) | | | | |

## References & inspiration

- Upstream prompt libraries to browse (read-only, in `_references/` after running `scripts/sync-genre-references.sh`):
  - `beshuaxian/higgsfield-seedance2-jineng` — 15 genre skills with 2-second hook framework
  - `OSideMedia/higgsfield-ai-prompt-skill` — MCSLA formula, camera encyclopedia
  - `AKCodez/higgsfield-claude-skills` — UGC pipeline patterns
- Higgsfield model docs: `higgsfield model get <model>`
