# Story System — How to Pick Framework, Model, and Consistency Layer

> The decision tree from "I have an idea" to "I have a shippable mp4". Read once, then reference the cheat-sheet at the bottom for every project.

## The 3 questions you must answer before generating

1. **What kind of content is this?** (story arc / ad / demo / hook / explainer / replication)
2. **What audience awareness state?** (cold / warm / customer)
3. **Does it need consistent characters or objects across shots?** (yes / no)

The answers determine your framework, model, and consistency strategy. Skip these and you'll get the dragon-story problem (kid changes gender mid-arc).

## Step 1 — Pick a framework

| Content type | Audience state | Framework | When to use |
|---|---|---|---|
| Narrative story | Warm/customer | [`transformation.yaml`](../frameworks/transformation.yaml) | Before-after-style brand stories, founder origin, client journey |
| Narrative story | Cold | [`hook-story.yaml`](../frameworks/hook-story.yaml) | TikTok-native 5-beat (hook→setup→tension→turn→payoff) |
| Talking head | Any | [`monologue.yaml`](../frameworks/monologue.yaml) | Founder explains, expert teaches, character tells story to camera |
| Cold ad | Cold | [`pas-ad.yaml`](../frameworks/pas-ad.yaml) | Direct-response Problem→Agitate→Solution→Proof→CTA |
| Product demo | Cold | [`product-demo.yaml`](../frameworks/product-demo.yaml) | Payoff in first 3s, context after — TikTok 2026 winner pattern |
| Brand video | Warm | [`proof-stack.yaml`](../frameworks/proof-stack.yaml) | Andromeda-aware, structured-but-human, evidence-heavy |
| Fantasy / narrative magic | Any | Custom 4-beat | Story arcs that aren't business — see "Fantasy / creative" below |

### Fantasy / creative (no canonical framework yet)

For narrative-magic content (the dragon-story type), build a custom shotlist with these beats:

1. **Discovery** — character finds the inciting object/creature
2. **Reveal** — the object's true nature unfolds
3. **Transformation** — change in character/object/world
4. **Payoff** — emotional climax + visual reward

Each beat 5-6s. Total 20-24s. Vertical 9:16. Use **Kling 3.0 pro** as the model (see Step 2).

If you find yourself rendering 3+ fantasy stories of the same shape, codify a `fantasy-arc.yaml` framework.

## Step 2 — Pick the model

This is the single biggest decision. Wrong model → silent content substitution (anti-pattern D1) or wrong aesthetic.

### Decision tree

```
Is the content fantasy / magical / mythical / animated?
├─ YES → kling3_0 (mode=pro)
│        Or seedance_2_0 with --genre epic for action-fantasy
│
└─ NO ↓

Is the content a structured ad with avatars/products/hooks?
├─ YES → marketing_studio_video
│
└─ NO ↓

Is the content cinematic real-world action / drama / noir / horror?
├─ YES → seedance_2_0 with appropriate --genre flag
│
└─ NO ↓

Is the content photoreal documentary / lifestyle / hands-doing-things?
├─ YES → veo3_1 (quality=high — flat cost, sharper output)
│
└─ NO ↓

Default → veo3_1 quality=high
```

### Quick reference

| You want… | Model |
|---|---|
| Photoreal hands working oak | `veo3_1` quality=high |
| A baby dragon in a child's palm | `kling3_0` mode=pro |
| A talking-head ad with an AI avatar | `marketing_studio_video` |
| An action-movie chase scene | `seedance_2_0` --genre action |
| Soft warm kitchen lifestyle | `veo3_1` quality=high |
| A character flying through clouds | `kling3_0` mode=pro |
| A still portrait for the model sheet | `nano_banana_2` |
| Ultra-cheap fantasy drafts | `kling3_0` mode=std |
| Custom-character video with consistency | `soul_cast` (after training a Soul ID) |

For full model details (params, costs, strengths/weaknesses), see [`higgsfield-model-matrix.md`](higgsfield-model-matrix.md).

## Step 3 — Pick the consistency layer

This is what separates "AI-generated noise" from "shippable story".

### When you need consistency

- Same character across 2+ beats (e.g. same kid in 4 dragon-story beats)
- Same object across 2+ beats (e.g. same egg in beat 1 + beat 2)
- Same setting across 2+ beats (e.g. same workshop)

### Tier 1: Master ref via image (cheapest, broadest)

**Cost**: ~2 cr per master image (one-time).

**Workflow**:

1. Generate `nano_banana_2` master image of each recurring character/object.
2. Save to `characters/<name>/master-<name>.png` or `refs/master-<thing>.png`.
3. Pass to every video shot: `--medias <path>` (Kling) or `--image <path>` (Veo image-to-video, Seedance).

**Strengths**: Cheap, fast, works across ALL Higgsfield video models that accept image input.

**Weaknesses**: Bias-toward-ref, not lock. Models can still drift, especially in dynamic motion.

**When to use**: First-pass production, prototyping, low-stakes content, content where slight drift is tolerable.

### Tier 2: Trained Soul ID (highest consistency, requires investment)

**Cost**: ~50 cr one-time training. Per-render unchanged.

**Workflow**:

1. Drop 15-20 reference photos into `characters/<name>/refs/`. (See [`characters/marcus/CHARACTER.md`](../characters/marcus/CHARACTER.md) for sourcing rules.)
2. `lab/soul_id.py train --character <name>` — trains a Soul ID, saves the ID to `soul_id.txt`.
3. Use `--soul-id <id>` (or `soul_cast` model with structured `prompt`) for video renders.

**Strengths**: Highest possible character continuity. Same face, same body, same exact look across N shots.

**Weaknesses**: Higher upfront cost. `soul_cast` model has different aesthetic than veo/kling — may not match your style anchor.

**When to use**: High-stakes content (founder content, ad-intent renders), brand mascots, recurring talent across long campaigns.

### Tier 3: Description-only consistency (cheapest, weakest)

**Cost**: 0 cr (just prompt engineering).

**Workflow**: Lock physical description in every prompt: *"a 7-year-old boy with curly chestnut-brown hair, light olive skin, large hazel eyes, wearing a beige tunic and brown leather boots."*

**Strengths**: No setup cost.

**Weaknesses**: **Unreliable.** Models interpret descriptions independently → drift is common. Use only when other layers are unavailable.

### Decision matrix

```
Is this a one-shot single render?
└─ YES → No consistency layer needed. Skip to render.

Is this a multi-shot story?
└─ Cost-sensitivity?
   ├─ Cheapest: Tier 3 (description only) — accept drift risk
   ├─ Balanced: Tier 1 (master ref) — recommended default
   └─ Highest quality: Tier 2 (Soul ID) — recurring content / brand
```

**Default**: Tier 1 master ref unless you have a specific reason to go cheaper or more expensive.

## Step 4 — Audio plan

Silent narrative content reads as low-budget. Plan audio BEFORE rendering, not after.

### Three audio sources to combine

| Source | What it gives | Cost |
|---|---|---|
| **Music bed** | Emotional spine | $0 (synth) / $9.99/mo (Epidemic Sound) / per-track (Suno) |
| **Native model audio** (Kling `--sound on`, Veo audio) | Ambient + dialogue per shot | flat per-render (no extra cost) |
| **Bespoke SFX** (ElevenLabs Sound Effects API) | Signature sounds (egg crack, wing flap, magic shimmer) | ~$0.01-0.05 per SFX |
| **Voice over** (ElevenLabs TTS or pre-recorded) | Narration | ~$5/mo for 30k chars |

### When to use what

- Silent / mood-only → music bed only (cheapest)
- Narrative story → music bed + bespoke SFX layered at beat-start moments
- Talking-head ad → music bed + voice + sidechain ducking (handled by `lab/score.py`)
- Action / fantasy → music bed + Kling `--sound on` for ambient + bespoke SFX for hero moments

### Loudness target (mandatory)

- TikTok 2026: ~-14 LUFS integrated, -1 dB true peak.
- `lab/score.py` handles this automatically with `loudnorm=I=-14:TP=-1:LRA=11`.

## Step 5 — Composition (cuts, captions, finishing)

### Cuts

- Hard cuts > dissolves for 2026 short-form. Hides AI micro-drift between shots.
- Beat boundary every 4-6s for narrative; every 2-3s for high-energy ads.

### Captions (mandatory for shippable narrative)

- Burn captions via ffmpeg drawtext (see existing scripts/produce-story.sh for the pattern).
- Helvetica Bold 64px white with 5px black stroke is the safe default.
- Position: center-bottom for stories; center-top for hooks/ads (avoids platform UI overlap).

### Finishing

- ffmpeg concat with re-encode (NEVER `-c copy` across mixed-model sources)
- `+faststart` for streaming
- AAC audio at 192 kb/s
- mp4 container, h264 High profile, level 4.0 (max compatibility)

## End-to-end cheat sheet

```
1. Idea → "What kind of content?"
2. Pick framework from Step 1 table
3. Pick model from Step 2 decision tree
4. List recurring characters/objects → pick consistency tier (Step 3)
5. If recurring entities exist: generate master refs via nano_banana_2
6. Write shotlist (one prompt per beat, with motion verbs + concrete framing)
7. Run lab/preflight.py shotlist.yaml — fix anything it flags
8. Cost-check entire batch via `higgsfield generate cost`
9. Generate beats in PARALLEL (use `&` + `wait`)
10. Visually verify every beat matches its prompt (extract frame, read it)
11. Concat with filter_complex concat + re-encode to single profile
12. Score: music + SFX + (optional) voice via lab/score.py
13. If intended_use=ad: lab/disclose.py for compliance
14. Rate the result honestly (1-10 → 1-5 schema, fill self_thumbstop / hold / vbench)
15. Run lab/learn.py to update winners.json
16. If ★4+: graduation candidate. Re-render at quality=high (Veo) or mode=pro (Kling).
17. If intended ad: lab/promote.py to generate Layer 2 (message variants) + Layer 3 (visual variants)
```

## Worked example (the dragon-story you'd want to render)

Goal: 21s vertical fantasy story. Kid finds egg → dragon hatches → grows → kid flies on it.

```
1. Content type: narrative-fantasy (custom 4-beat)
2. Audience state: any (entertainment, no commercial intent yet)
3. Recurring entities: kid (4 beats), egg (2 beats), dragon (3 beats)

→ Framework: custom 4-beat (no canonical .yaml; build inline)
→ Model: kling3_0 mode=pro (fantasy → never Veo)
→ Consistency: Tier 1 master refs
   - characters/dragonkid/master-kid.png  (~2 cr)
   - refs/master-egg.png                   (~2 cr)
   - refs/master-dragon.png                (~2 cr)
→ Audio: music bed + Kling --sound on + ElevenLabs SFX (egg crack, wing flap, magic shimmer)

Shotlist beats:
  beat-1 (egg-find):  --medias master-kid.png master-egg.png  prompt: "the boy from ref discovers the egg from ref in tall grass at golden hour..."
  beat-2 (hatch):     --medias master-kid.png master-egg.png master-dragon.png  prompt: "the same boy holds the egg as it cracks open and the dragon from ref emerges as a baby..."
  beat-3 (grow):      --medias master-kid.png master-dragon.png  prompt: "the same boy steps back as the same dragon grows large..."
  beat-4 (fly):       --medias master-kid.png master-dragon.png  prompt: "the same boy rides the same dragon through golden-hour clouds..."

Cost estimate: 6 cr (refs) + 4 × 8.75 (kling pro) + ~$0.05 (4 ElevenLabs SFX) = ~41 cr + a few cents.
```

## When you find a new framework or model

Codify it. Add a YAML to `frameworks/`. Update this doc's tables. The system improves every time you ship.
