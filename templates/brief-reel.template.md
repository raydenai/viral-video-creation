---
# ─── A · Identity ─────────────────────────────
client_slug: ""                          # kebab-case, matches clients/<slug>/
piece_id: ""                             # e.g. T3-kitchen-reveal-01
content_type: ""                         # T1-B5 (see content-taxonomy-14.md)
format: reel
month: ""                                # YYYY-MM

# ─── B · Specs ────────────────────────────────
dimensions: "1080x1920"                  # 1080x1920 reel, 1080x1350 IG feed
duration_sec: 25                         # 15-30 typical
platforms: [instagram_reels, facebook_reels, tiktok]
posted_at_local: ""                      # ISO datetime in client's timezone

# ─── C · Strategy (most important) ────────────
big_idea: ""                             # ONE sentence. The post's reason for existing.
goal_metric: save_rate                   # save_rate | watch_through_rate | engagement | ctr | leads
hook: ""                                 # 0-3s exact text + visual description
cta: ""                                  # default pulls from brand.yaml.brand.cta_text

# ─── D · Content ──────────────────────────────
structure:
  - id: B1
    time: "0-3s"
    visual: ""
    audio: ""
  - id: B2
    time: "3-10s"
    visual: ""
    audio: ""
  - id: B3
    time: "10-18s"
    visual: ""
    audio: ""
  - id: B4
    time: "18-25s"
    visual: ""
    audio: ""

voiceover_script: |
  (Exact words. Line breaks are sentence breaks.)

on_screen_text:
  - ""                                   # every text overlay verbatim, in order

caption: |
  (Social post caption — what gets pasted into the IG/TikTok/FB upload field.)

hashtags:
  - "#"
  - "#"
  - "#"
  - "#"
  - "#"
  - "#"
  - "#"

# ─── F · Source material ──────────────────────
source_media: []                         # paths to real photos/videos under clients/<slug>/raw-media/
testimonial_id: null                     # only if content_type is M2
reference_links: []                      # Pinterest/IG/competitor mood-board urls

# ─── G · Compliance ───────────────────────────
ai_content_mode: real_photos_only        # real_photos_only | stylized_illustration | anonymized_b_roll | mixed
permissions_verified: false              # MUST flip to true before render
disclaimers_required: []                 # subset of [AIGC, financing, advertising, before_after]

# ─── H · Tonal direction (optional) ───────────
mood: ""                                 # uplifting | ominous | playful | authoritative | nostalgic | aspirational | urgent
pace: ""                                 # slow-build | steady | fast-cut | rhythmic
music_style: ""                          # acoustic-warm | cinematic | lo-fi | silence-ambient | upbeat-pop | ASMR-no-music

# ─── I · Workflow ─────────────────────────────
assigned_to: ai-factory                  # designer | ai-factory | hybrid
status: draft                            # draft | briefed | in-production | pending-approval | approved | revision-requested | rejected | published
deadline: ""                             # ISO datetime
revision_notes: ""
---

# [piece_id] — [short title] · [client_name] · [month]

## The big idea

(Restate `big_idea` here with enough context that a designer who's never seen this client can produce on intent. Two paragraphs max.)

## What I want the designer to focus on

- (Specific creative judgment calls only a human should make. Examples: color grading, VO cleanup, custom illustration moments.)
- (Asset-specific production notes.)
- (End-card or transition treatments that need human craft.)

## What I want the AI factory to focus on

- (Mechanical assembly steps.)
- (Music + mix decisions.)
- (Captions / on-screen-text rendering rules.)
- (Compliance gates that must pass before delivery.)

## Avoid

- (Things explicitly NOT to do. This is often more valuable than the do list.)
- (Visual / brand / legal landmines.)

## References

See `reference_links` in frontmatter. Vibe: (one phrase that captures the mood — e.g. "Studio McGee soft warmth + Loom-recording intimacy")

## Revision history

(none — v1)
