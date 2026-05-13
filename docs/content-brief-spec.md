# Content Brief Spec — the universal task contract

**Status**: Canonical. v1.0, locked 2026-05-11.
**Purpose**: One brief = one piece. Same brief works for **both** the human design team AND the AI factory. Whatever fields a senior social-media designer needs to produce a great piece are exactly what I need to produce the same piece. The brief is the contract.

---

## Why this matters

After 4 years your design team has built tacit knowledge about what they need to do their job well. The brief captures that tacit knowledge into a structured artifact. Three wins:

1. **Quality consistency** — designer-produced pieces and AI-produced pieces match because they were built from the same brief
2. **Plug-and-play production** — same brief routes to whoever has capacity (human or AI) without losing fidelity
3. **Audit trail** — every piece traces back to the brief that birthed it; if a piece flops, the brief tells us why

---

## File layout

Every brief lives at:

```
clients/<slug>/<YYYY-MM>/briefs/<piece-id>.brief.md
```

Naming convention: `<content-type>-<short-slug>-<NN>.brief.md`

- `T3-kitchen-transformation-01.brief.md`
- `M2-jenny-testimonial.brief.md`
- `B1-financing-explainer.brief.md`

Each `.brief.md` file has **two layers**:

1. **YAML frontmatter** — machine-readable (parsed by `lab/calendar.py`, `lab/render.py`, `lab/brand_render.py`)
2. **Markdown body** — human-readable (designer reads this in Notion / VSCode / preview)

Same fields. Two presentations.

---

## The 9-section field reference

| # | Section | Required fields | Optional | Designer reads | AI reads |
|---|---|---|---|---|---|
| A | Identity | 5 | 0 | yes | yes |
| B | Specs | 4 | 0 | yes | yes |
| C | Strategy | 4 | 0 | yes | yes |
| D | Content | 3-5 | 0 | yes | yes |
| E | Brand | (auto) | 0 | yes | yes |
| F | Source material | 2 | 1 | yes | yes |
| G | Compliance | 3 | 0 | yes | yes |
| H | Tonal direction | 0 | 3 | yes | yes |
| I | Workflow | (auto) | 0 | yes (status) | yes (assigned_to) |

**Total: ~20 required + 4 optional = 24 fields.** Filling a brief takes ~15-25 minutes once the template is internalized.

---

## Section A — Identity

| Field | Type | Example | What it is |
|---|---|---|---|
| `client_slug` | string (kebab-case) | `smith-kitchens` | Matches `clients/<slug>/brand.yaml` |
| `piece_id` | string | `M2-jenny-001` | Unique within client × month; format is `<content-type>-<short>-<NN>` |
| `content_type` | enum (T1-B5) | `M2` | One of the 17 types from `content-taxonomy-14.md` |
| `format` | enum | `reel` | `reel` \| `static` \| `carousel` \| `story` |
| `month` | string (YYYY-MM) | `2026-06` | Which monthly plan this piece belongs to |

---

## Section B — Specs

| Field | Type | Example | What it is |
|---|---|---|---|
| `dimensions` | string | `1080x1920` | Final output pixel dimensions; `1080x1920` for reel, `1080x1350` for IG feed, `1080x1080` for square |
| `duration_sec` | number / null | `25` | Video runtime in seconds; `null` for static |
| `platforms` | list | `[instagram_reels, tiktok, facebook_reels]` | Where this piece will be posted; can be cross-posted with platform-specific tweaks |
| `posted_at_local` | string (ISO) | `2026-06-04T19:00:00` | Client-local posting datetime; informs urgency + deadlines |

---

## Section C — Strategy (the most important section)

| Field | Type | Example | What it is |
|---|---|---|---|
| `big_idea` | string (1 sentence) | "Jenny's $40K kitchen made her feel like family by the end — let her say it in her own words." | The one sentence that captures the post's reason for existing. Designer references this every time they doubt a choice. |
| `goal_metric` | enum | `save_rate` | What success looks like: `save_rate` \| `watch_through_rate` \| `engagement` \| `ctr` \| `leads` |
| `hook` | string (0-3s) | "[Close-up of Jenny's face] 'I almost didn't hire them. I'm so glad I did.'" | Exact opening 0-3 seconds. Hook is the whole game — fill this last but fill it deliberately. |
| `cta` | string | "Book your free design consult — smithkitchens.com/quote" | What we want the viewer to do next. Default pulls from `brand.yaml.brand.cta_text`. |

---

## Section D — Content (the meat)

Required fields depend on format:

### For `reel` / `story`:

| Field | Type | Example | What it is |
|---|---|---|---|
| `structure` | list of beats | (see below) | Beat-by-beat structure with `time`, `visual`, `audio` per beat |
| `voiceover_script` | string | "I almost didn't hire them. Family business, 22 years..." | Exact words spoken on camera or voiceover |
| `on_screen_text` | list | `["I almost didn't hire them.", "$40K kitchen.", "Smith Kitchens of Dallas"]` | Every text overlay, verbatim, in order |
| `caption` | string | (see template) | The social-post caption that accompanies the upload |
| `hashtags` | list | `[#kitchenremodel, #dallaskitchen, ...]` | 5-10 selected, mix of broad + niche |

Beat structure example:

```yaml
structure:
  - id: B1
    time: "0-3s"
    visual: "ECU on Jenny's face, soft window light, real client footage"
    audio: "Jenny VO line 1, no music yet"
  - id: B2
    time: "3-10s"
    visual: "B-roll of her finished kitchen, slow push-in"
    audio: "Jenny continues, music swells (acoustic, warm)"
  ...
```

### For `static` / `carousel`:

| Field | Type | Example | What it is |
|---|---|---|---|
| `layout` | string | "testimonial-card-v2" | References a brand_render.py template OR a Figma frame name |
| `headline` | string | "Family from the first sketch." | The single biggest text element |
| `body_copy` | string | "I almost didn't hire them. So glad I did. — Jenny K., 5★" | The supporting text |
| `caption` | string | (same as reel) | Post caption |
| `hashtags` | list | (same as reel) | Hashtags |
| `slides` (carousel only) | list | (see template) | Per-slide breakdown |

---

## Section E — Brand (auto-populated)

These come straight from `clients/<slug>/brand.yaml` — no manual entry, but the brief shows them for designer reference.

| Field | Source |
|---|---|
| `brand_pack` | `clients/<slug>/brand.yaml` (path reference) |
| `voice_tone` | `brand.yaml.brand.voice_tone` |
| `logo_treatment` | `brand.yaml.brand.logo` + style rule (corner / bug / lock-up); default = lower-right bug at 80px |
| `primary_color` | `brand.yaml.brand.primary_color` |
| `secondary_color` | `brand.yaml.brand.secondary_color` |
| `font_heading` | `brand.yaml.brand.font_heading` |
| `font_body` | `brand.yaml.brand.font_body` |

---

## Section F — Source material

| Field | Required? | Type | Example | What it is |
|---|---|---|---|---|
| `source_media` | yes | list of paths | `[clients/smith-kitchens/raw-media/jenny-project/IMG_0142.jpg, .../jenny-vo.wav]` | Real photos / video / audio the designer or factory MUST use. Real beats AI every time. |
| `testimonial_id` | conditional | string | `testimonials[2]` | Required if content_type is M2; references one of `brand.yaml.testimonials` |
| `reference_links` | optional | list of urls | `[https://pinterest.com/pin/..., https://www.instagram.com/p/...]` | Mood board, inspiration pins, competitor examples — the "look like this" vibe check |

---

## Section G — Compliance

| Field | Type | Example | What it is |
|---|---|---|---|
| `ai_content_mode` | enum | `real_photos_only` | `real_photos_only` \| `stylized_illustration` \| `anonymized_b_roll` \| `mixed`. **No photoreal AI faces allowed** — `compliance_check.py` blocks this. |
| `permissions_verified` | boolean | `true` | Did we confirm all testimonials referenced have `permission_granted: true` and `permission_evidence` in brand.yaml? |
| `disclaimers_required` | list | `[AIGC]` | Subset of `[AIGC, financing, advertising, before_after]`. Each maps to a watermark/legalese overlay applied at render. |

---

## Section H — Tonal direction (optional, premium-tier)

These fields elevate a brief from "spec" to "creative direction." Fill them when you want a specific feel.

| Field | Type | Example | What it is |
|---|---|---|---|
| `mood` | enum | `nostalgic` | `uplifting` \| `ominous` \| `playful` \| `authoritative` \| `nostalgic` \| `aspirational` \| `urgent` |
| `pace` | enum | `slow-build` | `slow-build` \| `steady` \| `fast-cut` \| `rhythmic` |
| `music_style` | enum | `acoustic-warm` | `acoustic-warm` \| `cinematic` \| `lo-fi` \| `silence-ambient` \| `upbeat-pop` \| `ASMR-no-music` |

If unspecified, AI/designer picks based on `content_type` defaults from the taxonomy.

---

## Section I — Workflow (auto, lifecycle fields)

| Field | Type | Example | What it is |
|---|---|---|---|
| `assigned_to` | enum | `designer` | `designer` \| `ai-factory` \| `hybrid` (designer does X, AI does Y) |
| `status` | enum | `in-production` | `draft` \| `briefed` \| `in-production` \| `pending-approval` \| `approved` \| `revision-requested` \| `rejected` \| `published` |
| `deadline` | string (ISO) | `2026-06-02T17:00:00` | Hard deadline — when this must be delivered for review |
| `revision_notes` | string | "v2: client asked for softer music, less corporate logo placement" | Free-text trail of revision changes; each revision appends |

---

## Full brief example (filled)

```yaml
---
# A — Identity
client_slug: smith-kitchens
piece_id: M2-jenny-001
content_type: M2
format: reel
month: "2026-06"

# B — Specs
dimensions: "1080x1920"
duration_sec: 22
platforms: [instagram_reels, facebook_reels, tiktok]
posted_at_local: "2026-06-04T19:00:00"

# C — Strategy
big_idea: "Jenny's $40K kitchen made her feel like family by the end — let her say it in her own words."
goal_metric: save_rate
hook: "[Close-up of Jenny's face, soft window light] 'I almost didn't hire them.'"
cta: "Book your free design consult — smithkitchens.com/quote"

# D — Content
structure:
  - id: B1
    time: "0-3s"
    visual: "ECU Jenny face, soft window light"
    audio: "Jenny VO line 1, no music"
  - id: B2
    time: "3-10s"
    visual: "B-roll of finished kitchen, slow push-in on island"
    audio: "Jenny continues, acoustic warm music swells"
  - id: B3
    time: "10-18s"
    visual: "Cut to Jenny with husband, cooking together"
    audio: "Jenny laughs, music breath"
  - id: B4
    time: "18-22s"
    visual: "Logo lockup + CTA card"
    audio: "Music resolve, end-card sound stinger"

voiceover_script: |
  I almost didn't hire them.
  Family business, 22 years — I figured we'd be just another job.
  But they walked us through every step. By the end, it felt like family.

on_screen_text:
  - "I almost didn't hire them."
  - "$40K kitchen."
  - "Smith Kitchens of Dallas"
  - "Book your free design consult"

caption: |
  Jenny almost didn't hire us. She's so glad she did. 🏡

  Real story, real kitchen, real family.

  Free design consult — link in bio.

hashtags:
  - "#dallaskitchen"
  - "#kitchenremodel"
  - "#kitchendesign"
  - "#customcabinets"
  - "#beforeandafter"
  - "#dallasdesigner"
  - "#kitchenrenovation"
  - "#smithkitchens"

# F — Source material
source_media:
  - "clients/smith-kitchens/raw-media/jenny-project/IMG_0142.jpg"
  - "clients/smith-kitchens/raw-media/jenny-project/IMG_0143.jpg"
  - "clients/smith-kitchens/raw-media/jenny-project/finished-walkthrough.mp4"
  - "clients/smith-kitchens/raw-media/jenny-vo/jenny-recording.wav"
testimonial_id: testimonials[2]
reference_links:
  - "https://www.pinterest.com/pin/123456789"
  - "https://www.instagram.com/p/AbCdEfG"

# G — Compliance
ai_content_mode: real_photos_only
permissions_verified: true
disclaimers_required: []

# H — Tonal direction
mood: nostalgic
pace: slow-build
music_style: acoustic-warm

# I — Workflow
assigned_to: hybrid              # designer: VO edit + cleanup. AI: assembly + music + captions.
status: in-production
deadline: "2026-06-02T17:00:00"
revision_notes: ""
---

# M2 — Jenny's Testimonial · Smith Kitchens · June 2026

## The big idea

Jenny K. left a 5-star GBP review three sentences long. She said the line that matters most for high-end-showroom positioning: "Felt like family." That's the post.

We're making a 22-second vertical reel that opens with her actual face, lets her own words carry beats 1-3, and ends on a soft logo + CTA. No music interferes with her voice in the first 3 seconds — silence is the pattern interrupt.

## What I want the designer to focus on

- **VO cleanup** — her recording has some HVAC hum in the background; clean it without making her sound robotic
- **Color grading on the B-roll** — finished kitchen footage is shot on iPhone in mixed lighting; warm it up slightly to match the testimonial's mood
- **End card** — logo + "Book your free design consult" + CTA URL. Use brand colors. NO stock-photo background.

## What I want the AI factory to focus on

- Assembly: stitch the 4 beats into a single mp4 per the `structure` field
- Music: acoustic warm bed, ducked under VO, swell at beat 2, resolve at beat 4
- Captions: burn-in on-screen text exactly as listed; never auto-translate or paraphrase
- Compliance: this is real footage — `ai_content_mode: real_photos_only` is the lock. Watermark only if any AI-augmented frames are added (none planned).

## Avoid

- Don't add the agency's logo (cabinetboost). Only client logo.
- Don't smooth-skin Jenny's face. She doesn't need it. Real reads.
- Don't add a financing offer to this piece. Trust-build only.

## References

See `reference_links` in frontmatter. Vibe: Studio McGee soft warmth + the "tell your friend a secret" Loom-recording feel.

## Revision history

(none — v1)
```

---

## Brief templates

Three starter templates live at:

- `templates/brief-reel.template.md` — for video pieces
- `templates/brief-static.template.md` — for image posts
- `templates/brief-carousel.template.md` — for multi-slide

Each template ships with the YAML frontmatter scaffolded and the markdown body pre-headed (## big idea, ## designer focus, ## AI focus, ## avoid, ## references, ## revision history).

---

## Designer workflow (what your team does)

1. **Receive brief** — `.brief.md` arrives via Notion/Drive/Slack with status `briefed`
2. **Read top to bottom** — markdown body gives the human-readable creative direction; YAML frontmatter gives the hard specs
3. **Produce in your tool of choice** (Figma / Adobe / Final Cut / Premiere)
4. **Deliver** — drop finished file(s) into `clients/<slug>/<YYYY-MM>/produced/<piece-id>/` and update the brief's `status: pending-approval`
5. **Revise** if needed — append to `revision_notes`, bump `status: in-production` again

---

## AI factory workflow (what I do)

1. **Receive brief** — `.brief.md` from `briefs/` directory with `assigned_to: ai-factory` or `hybrid`
2. **Parse frontmatter** — every field maps to a `lab/` script parameter
3. **Pre-flight checks** — `compliance_check.py` validates permissions, `source_media` paths exist, ai_content_mode is appropriate for content_type
4. **Render** — pipeline runs (refs → beats → VO → music → assembly → polish → disclose)
5. **Deliver** — same path as designer, status flips to `pending-approval`
6. **Revise** — same loop

---

## What makes a brief "great"

After 4 years your team has tacit signals. Codify them. A great brief includes:

1. **Big idea in one sentence** — if you can't say it in a sentence, you don't know the post yet
2. **Hook written verbatim** — not "something attention-grabbing"; the exact words/visual
3. **CTA written verbatim** — same
4. **Reference links that match the mood** — Pinterest pins, competitor IGs, mood-board screenshots
5. **What to AVOID section** — saves more time than what to do
6. **Source media named with full path** — never "find some photos"; always specific files
7. **Tonal direction filled (Section H)** — mood + pace + music_style takes seconds to fill and shapes 80% of the feel

A mediocre brief skips Section H and leaves `reference_links` empty. The output is mediocre to match.

---

## What I need from your design team to refine this spec

If something in this spec is **missing what your team actually needs**, tell me what and I'll add it. Likely candidates I might have under-specified:

- **Designer-side production notes** (file format requirements, color profile sRGB vs P3, layer naming conventions)?
- **Asset delivery format** (PSD layered, flat PNG, MP4 H.264 specific bitrate)?
- **Approval rubric** — what exactly does "great" look like vs "fix this"? Should we have an inline grading section?
- **Variant requests** — when a brief asks for 3 hook variants, should the brief have a `variants:` list or 3 separate briefs?
- **Music licensing** — does your team work with Epidemic, Musicbed, or other? Should that route through the brief?
- **Brand-pack overrides per piece** — sometimes a single piece needs to break the rule (e.g., black-and-white memorial post). Should we have an `overrides:` block?

Surface anything missing. The brief schema is a living spec — v1.1 ships the moment your team gives feedback.
