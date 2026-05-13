---
name: viral-video-creator
description: End-to-end production of viral short-form videos for TikTok, Reels, and Shorts — script → TTS voiceover → stock/AI footage → captions → render → multi-platform publish. Also reverse-engineers competitor viral videos into replicable prompts with 4 asset-replacement modes (clone, face-swap, outfit-swap, full-swap). Use when producing actual video files (not just scripts), replicating a competitor's viral video, generating UGC ads at scale, or running a faceless content factory. Triggers include "make this video," "produce a TikTok," "viral video pipeline," "replicate this video," "reverse engineer," "UGC ad," "faceless content," "shorts factory," "video automation," "Veo," "Seedance," "Sora," or "render and publish."
category: leads
oslo: L
triggers:
  - producing actual video files end to end
  - rendering a tiktok or reel or short
  - replicating a competitor viral video
  - generating ugc ads at scale
  - running a faceless content factory
  - make this video
  - produce a tiktok
  - viral video pipeline
  - replicate this video
  - reverse engineer this video
  - ugc ad generator
  - faceless content
  - shorts factory
  - video automation
  - veo
  - seedance
  - sora
  - render and publish
references: []
schema_version: "1.0"
---
# Viral Video Creator

## Overview

This skill is the **production orchestration layer** for viral short-form video. It owns the pipeline from approved script through rendered MP4 ready to publish — including reverse-engineering existing viral videos into replicable prompts.

It composes with the existing copy skills:

- [`short-form-video`](../short-form-video/SKILL.md) — writes the script (input to this skill)
- [`ad-creative-writer`](../ad-creative-writer/SKILL.md) — writes the paid-ad version of the script
- **`viral-video-creator`** (this skill) — turns the script into an actual produced video file

If the user only wants a script, route to `short-form-video`. Activate this skill only when actual production, replication, or batch automation is the goal.

**Keywords**: viral video, short-form video, TikTok, Instagram Reels, YouTube Shorts, UGC ad, faceless content, video pipeline, video automation, TTS, captions, B-roll, stock footage, Veo, Seedance, Sora, video rendering, multi-platform publishing, reverse engineer, video replication, hook analysis, ad library extraction.

## When to Activate

Activate when user says any of:

- "make this video" / "produce this video" / "render this"
- "create a TikTok / Reel / Short" (they want the file, not the script)
- "replicate this video" / "reverse engineer" / "analyze this viral video"
- "UGC ad generator" / "make 10 UGC ads"
- "faceless content" / "shorts factory" / "video automation"
- They reference Veo, Seedance, Sora, Pika, Runway, or "AI video model"
- They paste a competitor URL and ask "make me one like this"
- They ask for batch production ("generate 7 videos for this week")

**Do NOT activate when:**

- User wants only a script → route to [`short-form-video`](../short-form-video/SKILL.md)
- User wants only ad copy → route to [`ad-creative-writer`](../ad-creative-writer/SKILL.md)
- User wants pure video editing/trimming with no AI → standard editor task, this skill doesn't apply
- User wants long-form (>3 min) educational content → out of scope; recommend a different pipeline

## Three Operating Modes

This skill runs in one of three modes — pick the right one before doing any work.

### Mode A — Greenfield Production
> "I have a script (or topic), produce me a finished video."

Runs the full pipeline: script → TTS → footage → captions → render → publish.
Best for: weekly content batches, faceless niche channels, scaling an organic strategy.

### Mode B — Replication
> "Here's a competitor's viral video. Make me one like it."

Reverse-engineers the reference: frame extraction → vision-LLM analysis → structural breakdown → replication prompt → 4-mode asset swap.
Best for: copying validated viral structures, swiping a winning ad in a new niche, scaling a proven format.

### Mode C — Batch Variation
> "Take this winning video and produce 10 variants."

Takes one approved master and produces hook variations, voice variations, B-roll variations, or aspect-ratio variations.
Best for: ad creative testing (3-5 hooks per concept rule), localization, A/B campaigns.

Always confirm the mode in your first response before continuing.

## The Production Pipeline (Mode A)

```
[Script]  →  [TTS]  →  [Footage]  →  [Captions]  →  [Render]  →  [Publish]
   1            2          3            4            5            6
```

### Step 1 — Script Validation
Inputs accepted:
- A finalized script from [`short-form-video`](../short-form-video/SKILL.md)
- A topic + audience (will route to `short-form-video` first, then resume here)
- A reference video URL (will route to Mode B replication first)

Validate the script has: explicit `[HOOK]` `[BODY]` `[CTA]` markers, total length 15/30/60s, and is in a single supported language.

### Step 2 — Voice Synthesis (TTS)
| Provider | Best for | Notes |
|---|---|---|
| **ElevenLabs** | Premium, brand voices, voice cloning | Most natural; required for client-facing UGC |
| **Azure Speech** | Multi-language, professional VO | Cost-efficient at scale |
| **Edge TTS** | Free, fast, "good enough" tier | Default for high-volume faceless channels |
| **OpenAI TTS** | English, conversational | Good fallback when others rate-limit |
| **gTTS** | Last-resort fallback | Quality drop is noticeable |

Default: ElevenLabs for paid client work, Edge TTS for internal/test batches. Always preserve raw audio + timestamps for caption alignment.

### Step 3 — Footage Sourcing
Pick ONE strategy per video. Mixing strategies mid-clip looks amateur.

| Strategy | When | Sources |
|---|---|---|
| **Stock B-roll** | Talking-head/voiceover-led | Pexels, Pixabay (royalty-free, no attribution) |
| **AI generation** | High-concept, custom scenes | Veo 3, Seedance 2, Sora, Runway, Pika, Fal AI |
| **Subway Surfers / gameplay overlay** | Brainrot/Gen-Z formats | Local clip library, randomized seek |
| **Screen recording** | Tutorials, software demos | Loom, OBS, native tools |
| **Avatar / lip-sync** | Faceless founder-style | HeyGen, Akool, D-ID |
| **User uploads** | UGC ads, product demos | Pull from client asset folder via Drive integration |

Each clip must match the script segment timecode within ±200ms. Prefer 5-8s shots; cuts every >8s lose attention.

### Step 4 — Captions / Subtitles
Always produce captions. >85% of mobile feeds are watched muted.

| Provider | Quality | Speed |
|---|---|---|
| **Whisper (large-v3)** | Best accuracy, multilingual | Slow without GPU |
| **faster-whisper** | Near-Whisper accuracy, 4x faster | Default for batch jobs |
| **Edge / Azure ASR** | Decent for clean audio | Fast cloud option |
| **Direct from script** | Highest accuracy | Use when TTS timestamps are reliable |

Style: word-by-word karaoke for TikTok/Reels, line-by-line for YouTube Shorts. Bold sans-serif (Inter, Montserrat, Bebas Neue). 2-line max, 36-44 px on a 1080×1920 canvas, 4-6 px stroke for readability.

### Step 5 — Render
- **1080×1920** (9:16) for TikTok / Reels / Shorts
- **1920×1080** (16:9) for landscape / YouTube long-form derivatives
- **1080×1080** (1:1) for IG feed posts derived from the same master

Always render the 9:16 master first, then derive others by smart-cropping with face/saliency tracking — never letterbox or pillarbox.

Background music: max -18 dB ducking under voiceover, jump-cut transitions on the beat where possible.

### Step 6 — Publish
Stagger by 30-90 minutes across platforms to avoid duplicate-content penalties.

- **TikTok**: caption ≤150 chars, hashtag bundle of 3-5 niche-specific tags
- **Instagram Reels**: caption ≤2200 chars, alt-text required, post via API or scheduler
- **YouTube Shorts**: title <60 chars, `#shorts` in title or description
- **X (Twitter)**: ≤140s, vertical OK but landscape often gets more reach
- **LinkedIn**: 60-90s sweet spot, native video preferred over linked

Default: schedule via the existing `social_media_agent` (see [Integration Points](#integration-points) below).

## The Replication Pipeline (Mode B)

Models the open-source `viral-video-replicator` pattern but generalized beyond fashion.

### Phase 1 — Reference Acquisition
- User provides a URL (TikTok / IG / YT / Douyin) OR a downloaded MP4
- Verify length (≤90s ideal, ≤180s max), aspect ratio, audio presence
- Run `ffmpeg -version` early. If missing, guide install (`brew install ffmpeg` on macOS).

### Phase 2 — Structural Decomposition
Extract:
- **Frames** at 3 fps → contact-sheet grids (360×640 thumbnails)
- **Audio** track separately for ASR (only if dialogue present)
- **Onscreen text** via OCR pass over the frame grids
- **Transcript** via Whisper from the audio track

Pass the contact sheet + transcript to a Vision LLM (Claude Sonnet 4.6 with vision, GPT-4o, or doubao-seed-1-6-vision) and request structured analysis:

```yaml
hook:
  duration_seconds: <float>
  visual_pattern: <text>      # e.g. "creator stares at camera, no cut"
  spoken_line: <text>
  pattern_interrupt: <text>   # e.g. "shock claim", "POV setup"
body:
  beat_count: <int>
  segments:
    - timecode: <mm:ss>
      camera: <static|cut|zoom|pan>
      onscreen_text: <text|null>
      shot_purpose: <proof|tutorial|reaction|story>
cta:
  timing: <mm:ss>
  type: <follow|comment|dm|link|none>
  text: <text>
audio:
  voice_style: <narrator|to-camera|skit>
  music: <bed|hook|none>
  sfx: <list>
```

### Phase 3 — Replication Prompt Assembly
Convert the structured analysis into a prompt for the chosen video model. Example targets:

- **Veo 3 / Seedance 2** — strong for cinematic, motion-coherent shorts
- **Sora 2** — best for narrative continuity across cuts
- **Runway Gen-3 / Gen-4** — best for stylized/edited looks
- **Pika 2** — fast iteration, good for B-roll variants

### Phase 4 — Four Replacement Modes

| Mode | User uploads | What's replaced | Use case |
|---|---|---|---|
| `clone` | Nothing | Nothing — pure structural copy | Verify the structure works in your niche before customizing |
| `face_swap` | Face/body reference image | Person; clothing & scene preserved | Brand creator inserted into a viral format |
| `outfit_swap` | Garment/product image | Wardrobe/product; person preserved | E-commerce, fashion, product UGC |
| `full_swap` | Both | Both | New creator + new product on a proven format |

Auto-determine mode from uploads:
```
has_person_ref AND has_product_ref → full_swap
has_product_ref only               → outfit_swap
has_person_ref only                → face_swap
neither                            → clone
```

## Discovery & Planning Questions

Ask only what's missing. Don't over-interview.

1. **Mode**: greenfield, replicate, or batch variation?
2. **Source material**: script ready? topic only? reference video URL? client asset folder?
3. **Length**: 15s / 30s / 60s (or specify)?
4. **Platform mix**: TikTok / Reels / Shorts / X / LinkedIn — one or many?
5. **Aspect ratios**: 9:16 only, or also derive 16:9 / 1:1?
6. **Voice**: brand-voice clone, named talent, or generic TTS? Which provider?
7. **Footage strategy**: stock B-roll / AI-generated / avatar / user-uploaded?
8. **Caption style**: word karaoke / line / hard-baked / soft (CC-track)?
9. **Music**: licensed bed, brand library, viral-trending, or none?
10. **Publish**: render only, or schedule via social agent? Which client/account?

## S-Tier Tactics (must do)

- **Hook is the only thing that matters until it doesn't.** Spend 50% of production effort on the first 3 seconds.
- **Caption every video.** Muted feeds are the default — uncaptioned video gets skipped.
- **Master 9:16 first, derive others.** Never letterbox into 9:16 from a horizontal source.
- **Cut every 1.5-3 seconds.** Static shots over 5s lose ~40% of viewers per second after that.
- **Render and publish in the same agent run.** Splitting them into two human steps is where viral velocity dies.
- **Always test 3-5 hook variations** for a single body. Same Mode-C body, different opens.

## A-Tier Tactics (highly effective)

- **Native-style over polished.** Selfie-shot UGC outperforms studio production by 1.5-3× on TikTok/Reels for direct response.
- **Punchy, on-beat captions.** Captions that pop with the speech cadence beat smooth subtitles.
- **Sound on, sound off — both work.** Caption + voiceover + music ducking = same video plays well in either mode.
- **Localize, don't translate.** For multi-language batches, regenerate the hook idiomatically in each language; don't run scripts through Google Translate.
- **Reuse winning structures across niches.** A hook that worked in fitness often works in finance with a 30% rewrite.

## B-Tier Tactics (good to have)

- **Sweep face-tracking smart-crops** when deriving 1:1 / 16:9 from a 9:16 master.
- **Build a "swipe pack" of structures** — hooks that worked, cut-cadences that worked, CTA formats that converted.
- **Pre-render lower thirds and brand frames** so the per-video pipeline only handles the variable middle.
- **Keep a per-client voice profile** (ElevenLabs voice ID + brand tone notes) so every video sounds consistent.

## D-Tier (avoid)

- **Producing without an organic-validated hook.** Burning Veo/Seedance credits on an unvalidated hook is how you go broke.
- **One-shot uncut talking heads >30s.** Even good talent loses the audience without cuts.
- **Generic "subscribe / follow" CTAs.** Always specify the next action with a reason.
- **Mixing footage strategies mid-clip.** Stock + AI + screen-record in one 30s clip looks like noise.
- **Skipping captions to save 5 minutes.** This single shortcut kills more views than any other.

## Step-by-Step Workflow

1. **Identify mode** (A/B/C). Confirm with user.
2. **Gather/validate inputs** — script, reference URL, brand assets, voice profile.
3. **For Mode B only**: extract frames + audio, run vision-LLM analysis, build structured breakdown.
4. **Generate or compose video segments** per the footage strategy.
5. **TTS voiceover** with timestamp track.
6. **Caption generation + style application.**
7. **Compose timeline** — voiceover + footage + captions + music + transitions.
8. **Render 9:16 master.** Derive 16:9 / 1:1 if requested.
9. **QC pass**: hook test (does it stop the scroll on muted phone view?), caption sync, audio levels, brand-safe check.
10. **Publish or hand off** — direct schedule via social agent OR drop in client review folder.

## Templates

### Replication Prompt Skeleton (Mode B)
```
You are reverse-engineering a viral video. Output a Veo 3 / Seedance 2 / Sora 2 prompt
that reproduces the structure faithfully while substituting the assets specified below.

REFERENCE STRUCTURE (extracted):
- Hook (0-3s): {hook.visual_pattern} | spoken: "{hook.spoken_line}"
- Body beats: {body.segments}
- CTA ({cta.timing}): {cta.text}
- Audio: {audio.voice_style} + {audio.music}

REPLACEMENT MODE: {clone | face_swap | outfit_swap | full_swap}
- @image1 = {garment_or_face_reference}
- @image2 = {face_or_garment_reference if full_swap}

TARGET NICHE: {niche}
TARGET CTA: {our_cta}
PROHIBITIONS: {brand_safety_constraints}

Output a single ready-to-execute prompt for {model_name}.
```

### Hook A/B Variation Template (Mode C)
```
MASTER: <approved-video-id>
BODY (locked): seconds 4-25 unchanged
CTA (locked): seconds 26-30 unchanged

HOOK VARIANTS (regenerate seconds 0-3 only):
1. Question:    "Are you still {common_mistake}?"
2. Bold claim:  "{specific_result} in {timeframe}."
3. Contrarian:  "Everyone says {common_belief} — they're wrong."
4. Curiosity:   "This one change {outcome}. Most people miss it."
5. Social:      "{N} {audience} are using this. Here's why."
```

### Per-Video QC Checklist

- [ ] Hook stops scroll on muted phone view (test it on yourself)
- [ ] Captions present, on-beat, readable on a phone screen
- [ ] No clip >5s static
- [ ] Voiceover clean, no clipping, no hiss; music ≤ -18 dB under VO
- [ ] Aspect ratio matches platform (9:16 master, smart-cropped derivatives)
- [ ] CTA specific and actionable (not "follow for more")
- [ ] Brand-safety pass: no copyrighted music, faces, or logos unless licensed
- [ ] Renders cleanly under 10 MB for X / under 287 MB for TikTok / under 4 GB for IG Reels

## Integration Points (UpMax repo)

This skill is designed to compose with existing UpMax infrastructure:

| What this skill produces | Where it goes in UpMax |
|---|---|
| Approved script (Mode A input) | Receives from [`short-form-video`](../short-form-video/SKILL.md) skill |
| Structural breakdown (Mode B output) | Stored as JSON in `tenant_knowledge` for reuse across campaigns |
| Rendered MP4 + captions | Uploaded via Drive integration to client asset folder |
| Publish action | Calls `social_media_agent` ([src/graph/agents/layer2_marketing/social_media_agent.py](../../src/graph/agents/layer2_marketing/social_media_agent.py)) — uses existing scheduler tools |
| Performance feedback | Read from analytics agent, fed back into Mode C variation generation |

For implementation of an actual `video_creator_agent` with concrete tools, see [`docs/research/moneyprinter-turbo-teardown.md`](../../docs/research/moneyprinter-turbo-teardown.md).

## Pro Tips

- **Hook → variant → publish in <60 minutes.** If your pipeline takes longer, you've over-engineered it.
- **Treat captions as a creative layer, not a transcript.** Bold the punchline word. Color-shift the CTA.
- **Replicate winners ruthlessly.** A viral structure works in 4-6 niches before saturating.
- **Don't ask for permission to cut.** Aggressive cutting (1.5s avg shot) wins. Boring polite cuts (4s avg) lose.
- **The best AI-generated B-roll is the one nobody notices.** If a viewer is admiring the visuals, they're not converting.
- **Clone yourself in voice once, use it forever.** A single ElevenLabs voice clone amortizes across thousands of videos.
