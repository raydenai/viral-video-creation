---
# ─── A · Identity ─────────────────────────────
client_slug: ""
piece_id: ""                             # e.g. M2-jenny-static
content_type: ""                         # T1-B5
format: static                           # or carousel (use brief-carousel.template.md)
month: ""

# ─── B · Specs ────────────────────────────────
dimensions: "1080x1350"                  # 1080x1350 IG feed | 1080x1080 square | 1080x1920 story
duration_sec: null
platforms: [instagram_feed, facebook_feed]
posted_at_local: ""

# ─── C · Strategy ─────────────────────────────
big_idea: ""
goal_metric: save_rate                   # save_rate | engagement | ctr | leads
hook: ""                                 # for static: the visual hook + headline that stops the scroll
cta: ""

# ─── D · Content ──────────────────────────────
layout: ""                               # references a brand_render.py template (testimonial-card | trend-list-card | before-after-card | quote-card | lead-magnet-card) OR a Figma frame name
headline: ""                             # the single biggest text element
body_copy: ""                            # supporting text (quote, stat, supporting sentence)
caption: |
  (Social post caption — pasted into IG/FB upload field.)

hashtags:
  - "#"
  - "#"
  - "#"
  - "#"
  - "#"

# ─── F · Source material ──────────────────────
source_media: []                         # photos from clients/<slug>/raw-media/
testimonial_id: null                     # only if M2
reference_links: []

# ─── G · Compliance ───────────────────────────
ai_content_mode: real_photos_only        # real_photos_only | stylized_illustration | anonymized_b_roll | mixed
permissions_verified: false
disclaimers_required: []

# ─── H · Tonal direction (optional) ───────────
mood: ""
# pace/music_style not applicable for static

# ─── I · Workflow ─────────────────────────────
assigned_to: ai-factory                  # designer | ai-factory | hybrid
status: draft
deadline: ""
revision_notes: ""
---

# [piece_id] — [short title] · [client_name] · [month]

## The big idea

(Two paragraphs max.)

## What I want the designer to focus on

- (Photo touch-up. Layout balance. Typography refinement. Hero-image cleanup.)
- (Logo placement decisions that need human judgment.)

## What I want the AI factory to focus on

- (Composing the card via brand_render.py.)
- (Auto-applying brand colors, fonts, logo.)
- (Compliance watermark if applicable.)

## Avoid

- (Style or content landmines.)

## References

See `reference_links` in frontmatter. Vibe: (one phrase)

## Revision history

(none — v1)
