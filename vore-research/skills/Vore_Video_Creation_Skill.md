---
name: vore-video-creation
description: End-to-end practical skill for producing high-quality commercial vore videos in 2026 using AI models (Seedance 2.0, Kling 3.0, Wan 2.7+). Covers full idea-to-finished-MP4 pipeline with emphasis on realistic physics, character consistency, image-to-video workflows, physics handling for swallowing/bulges/internal views, continuity, editing, audio design, iteration, and commercial packaging. Integrates with the project's lab tools, pre-flight protocol, story system, and existing vore research foundation. Use for any actual vore asset production (short traffic teasers or premium fetish clips).
category: vore-production
triggers:
  - vore video
  - make vore video
  - produce vore clip
  - vore production
  - oral vore scene
  - giantess vore
  - unbirth video
  - belly vore
  - create vore content
  - vore shotlist
  - seedance vore
  - wan vore physics
  - vore prompting
references:
  - ../guides/Vore_Video_Production_Pipeline.md
  - ../models/2026_AI_Video_Models_for_Vore.md
  - ../models/Model_Specific_Vore_Prompting.md
  - ../prompts/Effective_Vore_Prompting_Guide.md
  - ../techniques/Cinematic_Techniques_for_Vore_Videos.md
  - ../guides/Common_Mistakes_in_AI_Vore_Videos.md
  - ../tropes/Top_Vore_Tropes_and_Scenes.md
  - ../tropes/Vore_Sub_Niches_Guide.md
  - ../../docs/pre-flight-protocol.md
  - ../../docs/cinematic-anti-patterns.md
  - ../../docs/higgsfield-model-matrix.md
  - ../../docs/story-system.md
  - ../../lab/montage.py
  - ../../lab/sfx.py
  - ../../lab/render.py
schema_version: "1.0"
---

# Vore Video Creation Skill

**Version:** 2026-05 (Optimized for commercial high-quality output)  
**Goal:** Consistent, physics-realistic, sellable vore videos that command premium prices and drive traffic.  
**Core Mantra:** Strong locked references + physics-heavy prompting + model-per-shot-type + slow deliberate pacing + audio = professional results.

---

## Overview

This skill is the **production execution layer** for vore content. It turns a creative concept into finished, packaged MP4 files ready for:

- Premium paid clips / fan platforms / subscription sites
- Viral traffic teasers (X, TikTok verticals, etc.)
- Series and variations (different outcomes, angles, prey types)

It builds directly on the high-level [Vore Video Production Pipeline](../guides/Vore_Video_Production_Pipeline.md) and all prior vore research. It incorporates the project's proven production infrastructure (lab tools, pre-flight, story system, anti-patterns) while adding vore-specific depth for realistic swallowing mechanics, belly deformation, internal views, and commercial optimization.

**Do not use** this skill for pure research, scripting-only, or non-vore video. Route general viral production to the main `viral-video-creator` skill.

---

## When to Activate This Skill

Activate for any request involving actual generation or assembly of vore video files:

- "Create a vore video of [concept]"
- "Produce a 60-second oral vore scene with belly focus"
- "Make variations of this vore clip"
- "Build a shotlist and render a giantess swallowing scene"
- "Fix the physics on this swallowing shot"
- References to Seedance/Kling/Wan + vore, bulges, internal POV, etc.

**Do NOT activate** when:
- User only wants prompts, research, or market advice → route to appropriate vore-research docs or prompting guide
- Pure non-vore content

Always confirm: concept/tone/niche, target length & use (traffic vs paid), number of variations, and any character refs provided.

---

## Core Principles for High-Quality Commercial Vore (2026)

1. **References before motion** — Never skip high-quality locked character keyframes. Consistency is 70% of perceived quality.
2. **Physics is the fetish** — Viewers pay for weight, resistance, stretching, bulging, and settling. Fast clean slides look cheap.
3. **Slow is premium** — 8–14 second swallows and deliberate belly movement outperform fast cuts.
4. **Multi-shot + montage > one-shot** — Complex physics fails in single long generations.
5. **Audio multiplies value 2–3×** — Wet sounds, gulps, gurgles, burps, and voice turn good visuals into must-buy content.
6. **Model routing per shot** — Wan for raw physics, Seedance for cinematic polish + consistency, Kling for mythic/fantasy.
7. **Variations are the business model** — One good scene yields 5–10 sellable products (angles, states, outcomes, lengths).
8. **Pre-flight and anti-pattern discipline** — Follow the project's proven safeguards (see references).

---

## End-to-End Workflow: Idea to Finished Commercial Video

### Phase 0: Intake & Scoping (2–5 min)
- Clarify: sub-niche (oral/unbirth/tail/etc.), tone (seductive dominant, reluctant prey, mythic, intimate endo, etc.), outcome (fatal/soft, reformation, weight gain), target length (15–30s teaser vs 45–90s premium scene), platforms/use case.
- Ask for or create character references (pred + prey).
- Decide primary model family and whether local Wan is available for physics shots.

### Phase 1: Research, Concept & Scripting
- Review [Vore_Sub_Niches_Guide](../tropes/Vore_Sub_Niches_Guide.md) and [Top_Vore_Tropes_and_Scenes](../tropes/Top_Vore_Tropes_and_Scenes.md).
- Choose highest-performing combination: Female pred + soft oral vore + reluctant/unwilling prey + heavy belly focus (best commercial starter).
- Break story into 4–8 beats (recommended for 45–75s scenes).
- Produce a `shotlist.yaml` (see templates below and [story-system](../../docs/story-system.md) + the-devouring example).

**Recommended Beat Structure for Premium Oral Vore Scene (≈60s total)**

1. Teasing / licking / size difference reveal (8–12s)
2. Mouth entry / internal POV tease (6–10s)
3. Slow swallowing with throat bulge (10–15s) — physics critical
4. Prey descent / external belly expansion (8–12s)
5. Belly close-up + squirming + pred hand interaction (8–12s)
6. Pred reaction / burp / settling / aftermath (6–10s)

**For traffic teasers (15–25s):** Beats 1 + 3 + 5 only, cut hard on first visible bulge.

### Phase 2: Keyframe / Reference Image Creation (Most Critical Step)

**Best Practices for Realistic Vore Keyframes (2026)**

- Primary tools: Nano Banana 2, Seedream, Pony-based NSFW fine-tunes, or any high-fidelity character model.
- Generate a **master character sheet** first:
  - Pred: full body front/side, face close-up, open-maw reference (multiple expressions: seductive, satisfied, dominant), clothed and progressively undressed/wet states.
  - Prey: full body, face (fear/arousal/reluctant), different body angles, clothing states (intact → wet → strained → partially removed).
- Specific vore states to lock:
  - Pred open mouth with visible tongue, saliva, throat entrance.
  - Pred with slight throat/neck distension (pre-swallow).
  - Pred with heavy, sagging, human-shaped belly bulge (multiple sizes/stages).
  - Prey partially inside mouth (hands gripping lips, legs kicking).
  - Internal maw/stomach wall references (for img2vid guidance).
- **Lock everything**: face identity, hair, skin tone, exact outfit details, body proportions, scale difference (giantess vs tiny or same-size).
- Generate **progression series**: same pred in "empty" → "just swallowed" → "digesting" → "weight gain curves" states.
- Use consistent seed / character ID if the platform supports (or train `soul_id.py` for recurring series characters).
- Save refs in `refs/` or per-story folder. Name them clearly: `pred_maw_open_ref.png`, `belly_full_side_ref.png`, etc.
- **Quality gate**: If the ref itself looks off (bad hands, melted anatomy, inconsistent scale), regenerate. Bad refs poison every downstream shot.

**Checklist — Reference Images**
- [ ] Face and body identity locked across all refs
- [ ] Multiple angles + expression + clothing state variants
- [ ] Explicit vore-state refs (open maw, throat, belly bulge progression)
- [ ] High resolution, good lighting, sharp detail on textures (skin, saliva, fabric stretch)
- [ ] Scale difference clearly visible in wide shots
- [ ] Saved with descriptive filenames and used as `--medias` or input_image in every video generation

**Never** rely on text description alone for character consistency in multi-shot vore.

### Phase 3: Video Generation — Model Selection & Prompting (Image-to-Video Preferred)

**2026 Model Routing Decision Tree (Vore-Specific)**

| Shot Type                        | Recommended Model          | Why                                      | Image Ref? | Notes / Filters |
|----------------------------------|----------------------------|------------------------------------------|------------|-----------------|
| Cinematic beauty, consistent characters, seductive lighting | **Seedance 2.0** (genre=epic/drama or auto) | Best motion coherence + character lock + polish | Strongly recommended | Excellent with refs; use for hero shots |
| Raw physics, extreme swallowing mechanics, heavy belly deformation, uncensored | **Wan 2.7** (local/open-weight NSFW fine-tunes preferred) | Superior body stretching, weight simulation, deformation | Required for best results | Image-to-video king for fetish physics |
| Mythic/fantasy (dragon, naga, monster girl vore), stylized | **Kling 3.0** mode=pro | Strong fantasy performance, scale, atmosphere | Recommended | Use stylization/silhouette to survive filters on explicit beats |
| Quick drafts / cheap tests       | Seedance 1.5 or Veo lite   | Cost control                             | Optional   | Avoid for final physics shots |

**Golden Rule**: For any shot involving visible swallowing, throat travel, or belly expansion → **always use a strong locked reference image + Wan or Seedance img2vid**.

**Image-to-Video Best Practices (All Models)**

- Upload the single best matching keyframe as the starting image / media reference.
- In prompt, describe **what changes** from that exact frame (motion, deformation, camera move), not the whole scene.
- Duration: 5–8s for physics shots (longer possible with Seedance + good refs).
- Strength / influence: High on reference for character lock; allow motion freedom for physics.
- Always include camera direction in prompt.

**Seedance 2.0 Prompting for Vore (from research + enhancements)**

Strengths: Cinematic quality, consistency across takes, good response to "cinematic slow motion", "highly detailed physics".

**Template**:
```
Cinematic [genre], photoreal / hyper-detailed textures, slow deliberate motion. [Pred description with locked traits] with [prey description], [exact action from reference image]. Visible [specific physics: throat bulge traveling downward, neck and upper chest visibly stretching and distending under the prey's mass and weight, realistic resistance as prey is pulled deeper]. Heavy glistening saliva, wet skin, strained fabric. [Camera: slow side profile tracking shot / low angle power shot / internal POV looking up from inside the glistening maw toward the open jaws]. Highly detailed body deformation and weight simulation, 8-second take, natural lighting with strong rim light on curves and saliva.
```

**Kling 3.0 Prompting**

Use softer or stylized language on public instances to reduce filter risk. Good for narrative beats.

**Wan 2.7 Prompting (Physics King)**

Be extremely direct and physical. Excellent when seeded with a perfect still.

**Template**:
```
Photoreal, extreme body physics and deformation. From the exact reference image, the [pred] slowly and laboriously swallows the [prey]. The predator's throat and neck massively stretch and bulge with a clear human-shaped outline moving downward. The prey's body has real weight and resistance — the predator's body visibly reacts, head tilting, muscles straining. Belly pouch expands and sags heavily with visible squirming movements and outlines pressing from inside. Wet saliva, stretched glistening skin and clothing. [Specific camera]. Slow 6–8 second motion, maximum physical realism.
```

**Internal POV / Stomach Shots Prompting (Critical for Sales)**

"Strong first-person POV looking upward from deep inside the predator's open, wet maw / glistening pink throat tunnel / fleshy stomach chamber. The prey is being slowly pulled deeper, hands gripping the edges of the jaws or pressing against contracting walls. Thick saliva strands, glistening mucous textures, powerful slow peristaltic contractions, realistic throat/stomach wall movement and bulging. The opening to the outside world visible above as a bright circle of light with the predator's tongue and teeth framing it. Highly detailed wet organic textures, cinematic internal lighting, slow deliberate swallowing motion."

**Pro Prompt Techniques (All Models)**

- Keywords that work: "visible human-shaped bulge", "throat distension", "neck stretching under weight", "belly sagging heavily", "peristaltic motion", "resistance", "labored swallowing", "predator struggling with the size", "slow powerful gulping", "internal glistening walls contracting".
- Always specify **slow** and **deliberate**.
- Describe the **predator's body reacting** to the prey's mass.
- For every shot: start with camera + angle, then the exact physics change from the reference frame.
- Avoid the word "vore" in prompts (models understand "swallowing", "taking inside", "disappearing into the maw" better).
- Generate 3–5 variants of difficult physics shots; keep the best 1–2.

**Duration & Pacing Guidance**: Favor 5–8s shots for physics beats. Use longer (10–12s) only with excellent references on Seedance.

### Phase 4: Continuity & Physics Execution Across Shots

- **Reference discipline**: Every single video generation for a scene must include the exact same core character reference images (or the same Soul ID).
- **State progression tracking**: Explicitly note in shotlist and prompts the clothing/appearance state for that beat (e.g., "same red bikini now soaked and riding up").
- **Lighting & camera continuity**: Match key light direction, color temperature, and overall palette across shots. Use similar camera language (e.g., all low-angle dominance shots share the same hero angle).
- **Cross-shot anti-pattern prevention**: Follow [cinematic-anti-patterns.md](../../docs/cinematic-anti-patterns.md) especially A1 (character drift), A3 (aesthetic drift), B-series (motion continuity), and D1 (filter substitution).
- Run the project's [pre-flight-protocol.md](../../docs/pre-flight-protocol.md) adapted for vore before any batch:
  - Lock one primary model family per scene unless bridging with explicit style notes.
  - Verify all prompts avoid triggering silent substitution on Veo (no fantasy keywords on Veo).
  - Confirm all refs are loaded for recurring characters.
- For internal ↔ external transitions: plan the exact moment of cut (e.g., prey's face disappearing past the uvula on internal, then cut to external throat bulge progressing).

### Phase 5: Editing, Montage & Visual Polish

**Recommended Tools**:
- Primary: `lab/montage.py --shotlist stories/[slug]/shotlist.yaml --output gallery/[date]-[slug]-rough.mp4`
- Always re-encode and normalize (prevents stutter between different model outputs).
- Add cross-fades or subtle morph transitions between internal and external shots (dreamy/organic feel).
- Hold on strong physics moments (bulge travel, belly squirm, first burp) — extend 1–2 seconds in edit if needed.
- Final aspect: Master in 9:16 vertical for maximum platform reach. Derive 16:9 / 1:1 via smart crop (face + bulge saliency) using project tools.
- Polish pass: `lab/polish.py` or manual grade for consistent color/lighting across shots.

**Montage Rules Specific to Vore**:
- Cut on the action peak (e.g., gulp visible, bulge moving).
- Never let a static belly shot run >4s without movement or interaction.
- Use slow push-ins or tracking during swallowing for immersion.
- After rough cut, review on phone muted first (hook test).

### Phase 6: Audio, SFX & Final Sound Design

Audio is one of the highest-ROI upgrades for commercial vore.

**Must-Have Layers for Premium Clips**:
- Wet mouth / licking / saliva sounds (continuous during tease & swallow)
- Powerful, wet, multi-layered gulps (sync exactly to visible throat movement)
- Stomach gurgles, churning, low rumbles (during belly beats)
- Muffled prey struggling / breathing / voice (if dialogue)
- Predator breathing, soft moans, teasing lines ("You taste so good...", "Down you go...", satisfied sighs)
- Iconic burp(s) — one of the strongest conversion drivers in paid content
- Subtle digestion sounds for aftermath

**Implementation**:
- Use `lab/sfx.py` or equivalent for layering.
- Record or source high-quality foley (or use ElevenLabs / advanced TTS for voice lines with emotional delivery).
- Music: Low, sensual, ominous drone or custom dark ambient (never overpowering the fetish sounds). Duck under key audio events.
- Sync is everything — a gulp 200ms off the visual destroys immersion.

Even "good enough" visuals + excellent audio outsells pristine-silent video in this niche.

### Phase 7: Iteration, QC, Variations & Commercial Packaging

**Iteration Loop**:
1. Generate per-shot (3–5 takes on physics beats).
2. Side-by-side review (`lab/compare.py` or manual).
3. Select winners → assemble rough montage.
4. Watch full scene on target device (phone vertical) multiple times.
5. Fix weakest shot and re-montage (cheap because only one beat changes).
6. Add audio → final render.
7. Package variants.

**Per-Video / Per-Scene QC Checklist (Vore Edition)**

- [ ] Hook stops scroll (first 3s: strong tease or size difference + motion)
- [ ] No shot >5s without meaningful physics or interaction
- [ ] Throat bulge and belly deformation clearly visible and moving in at least 2–3 shots
- [ ] Character identity consistent (face, body, outfit state progression logical)
- [ ] No melting / collapsing anatomy on physics shots
- [ ] Internal POV (if present) reads as inside the body, not abstract
- [ ] Audio synced and impactful (test with sound on and off)
- [ ] Total length matches target (trim if needed)
- [ ] Pre-flight passed; anti-patterns avoided
- [ ] File size / specs correct for target platforms

**Commercial Packaging (Turn One Scene Into Multiple Products)**:
- Full 50–75s premium scene (highest price)
- 20–30s vertical teaser (traffic)
- Isolated "best bulge" / "internal POV" / "burp" 8–12s micro-clips
- Different camera angles (new renders from same refs)
- State variants: more/less clothing, different prey expression, fatal vs reformation/endo ending
- Audio variants (ASMR-heavy vs voice-heavy)
- Still thumbnails: best frame from bulge or maw shot (high conversion)

Store masters in `gallery/[date]-[slug]/` and final deliverables in client or release folders.

---

## Shotlist.yaml Template for Vore (Adapt from the-devouring example)

```yaml
slug: seductive-oral-vore-demo-01
framework: custom-vore
created: 2026-05-18
intended_use: commercial-premium   # or "traffic-teaser"
aspect: "9:16"
total_duration: 58

style_anchor: "Cinematic seductive lighting, hyper-detailed wet skin and fabric textures, slow inevitable motion, dominant female predator, reluctant prey, photoreal body physics, strong rim lighting on saliva and curves, 9:16 vertical."

consistency:
  predator: "tall athletic seductive woman, long dark hair, green eyes, tanned skin, black micro-bikini, exact face and body from master refs"
  prey: "petite beautiful woman, light brown hair, blue bikini, reluctant fearful expression, exact face and proportions from master refs"
  refs:
    - refs/pred_maw_open_hero.png
    - refs/pred_belly_full_side.png
    - refs/prey_partial_in_mouth.png
    - refs/prey_face_reluctant.png

beats:
  - id: 1
    name: teasing-lick
    duration: 10
    model: seedance_2_0
    mode: std
    prompt: |
      Cinematic seductive, slow deliberate motion. Tall seductive female predator in black micro-bikini leans over a smaller reluctant woman in blue bikini. The predator's long tongue slowly licks up the prey's neck and face with heavy saliva. The prey squirms but is held firmly. Low angle power shot emphasizing size difference and dominance. Highly detailed wet glistening skin and tongue texture, cinematic rim lighting. Physics of saliva and skin contact.
    notes: Establish tone, size difference, and wetness. Use pred face + open mouth refs.

  - id: 2
    name: maw-entry-internal
    duration: 8
    model: wan2_7
    mode: std
    prompt: |
      Strong internal POV looking up from inside the giantess predator's open glistening maw. The reluctant prey in wet blue bikini is being slowly pulled deeper, her hands gripping the edges of the jaws, legs still outside kicking. Heavy saliva strands, pink wet flesh walls, powerful tongue. Slow deliberate motion, realistic throat entrance visible below. Maximum texture detail on mucous and saliva.
    notes: Physics + internal fetish shot. Wan with strong maw reference.

  # ... continue for all beats with physics-focused prompts on 3 and 4 especially

  - id: 3
    name: throat-bulge-swallow
    duration: 12
    model: wan2_7   # or seedance with excellent ref
    mode: std
    prompt: |
      Side profile cinematic. From the exact reference, the predator slowly swallows the prey head-first. Clear visible human-shaped bulge travels down the stretched throat and into the upper chest. The predator's neck and body visibly distend and stretch under the prey's real weight and resistance. The prey's legs kick outside the lips as she is pulled deeper. Slow, labored, powerful gulping motion. Highly detailed stretching skin and muscle.
    notes: THE MONEY PHYSICS SHOT. Multiple takes. Hold on bulge travel.

  # ... belly expansion, pred reaction, burp/aftermath

audio:
  mode: post_production
  music_vibe: "low sensual ominous drone with subtle organic pulses, dark and intimate"
  sfx:
    - wet_licking_saliva
    - powerful_wet_gulps_multi_layer
    - stomach_churning_gurgles
    - predator_breathing_moans
    - prey_muffled_struggle
    - deep_satisfied_burp
    - fabric_strain_wet

notes: |
  Commercial-grade seductive oral vore. Focus on slow physics and audio. Generate physics beats (2,3,4) with extra variants. Use same master refs for every generation.
```

---

## Common Failure Modes & Exact Fixes (Vore 2026)

**1. Prey slides in too fast / no visible resistance or weight**
- Fix: Add "slow deliberate labored swallowing", "predator visibly struggling with the mass", "real weight and resistance", "body does not slide cleanly". Use Wan + strong ref. Extend duration.

**2. Throat/belly bulge appears then vanishes or looks fake between shots**
- Fix: Same locked reference images + explicit state in every prompt. Re-render the weak shot using the best bulge frame from a neighboring shot as additional reference if supported. Edit holds longer on good moments.

**3. Character identity drift (pred or prey changes face/body)**
- Fix: Never generate without the master refs uploaded. Use soul_id training for series. Add "exact same woman as in reference image [describe key traits]" in every prompt.

**4. Internal POV collapses into abstract goo or wrong anatomy**
- Fix: Use very specific "looking up from inside the open maw / down the throat tunnel / in the stomach chamber". Seed with internal wall reference images. Wan tends to handle organic internals better.

**5. Model refuses or censors the shot**
- Fix: Stylize (silhouette, heavy rim light, mythic language), soften wording for Kling, move to local Wan, or split the explicit moment across two milder shots with clever editing.

**6. Inconsistent lighting / color across montage**
- Fix: Run pre-flight style lock. Use polish pass or manual grade. Choose one hero lighting reference and describe it in all prompts.

**7. Audio out of sync or too quiet**
- Fix: Re-edit in timeline with visual markers for each gulp/burp. Layer 2–3 versions of key sounds. Test at low volume.

**8. One-shot entire scene fails on physics**
- Fix: Break into 4–7 shots. Accept the multi-shot workflow.

**Prevention**: Always run adapted pre-flight + reference the full [Common_Mistakes_in_AI_Vore_Videos.md](../guides/Common_Mistakes_in_AI_Vore_Videos.md) and project anti-patterns before spending credits.

---

## Pre-Generation Vore Pre-Flight Checklist (Mandatory for Batches)

- [ ] Concept, sub-niche, tone, outcome, and target length clearly defined
- [ ] Master reference images generated, reviewed, and locked (multiple states)
- [ ] Shotlist.yaml created with per-beat model, duration, prompt, and ref list
- [ ] Model routing decided per shot type (Wan for physics, Seedance for polish)
- [ ] Prompts reviewed for "slow", "physics", "bulge", "weight", "resistance", "internal POV" language
- [ ] Pre-flight protocol (project) executed — no Veo on fantasy, refs loaded, one primary aesthetic
- [ ] 3–5 variant budget allocated for the 1–2 hardest physics shots
- [ ] Audio plan defined (layers needed)
- [ ] Storage folders prepared (`stories/[slug]/`, `gallery/[date]-[slug]/`)

---

## S-Tier Tactics Specific to Commercial Vore (2026)

- **The Burp Close-up** — A well-timed, wet, satisfying burp after the belly settles is one of the highest-converting moments in paid vore clips. Plan and render it.
- **Internal POV as the differentiator** — Most free AI vore skips or botches it. A strong one makes your paid content obviously superior.
- **Weight gain / curve transfer payoff** — Aftermath where the pred's body visibly changes (fuller breasts/hips/belly) converts extremely well as a "safe" or post-digestion variant.
- **Series power** — Same predator across multiple prey/scenes builds attachment and repeat buyers. Invest in soul_id or master refs early.
- **Test 3 endings** — Fatal digestion / reformation / endo-safe. Same visuals, different audio/VO/tags = three products.
- **Vertical first** — All hero renders in 9:16. Horizontal derivatives lose the intimate scale that sells vore.
- **Audio is your moat** — Competitors copying visuals is easy; high-quality synced fetish audio is harder and worth the investment for premium pricing.

---

## Tooling & Project Integration

- **Shotlist & story tracking**: `stories/[slug]/shotlist.yaml`
- **Reference images**: `refs/` or per-story folder; feed into every generation
- **Generation**: Higgsfield CLI / platform UIs or `services/higgsfield_cli.py`; `lab/render.py` patterns
- **Comparison**: `lab/compare.py`
- **Montage**: `lab/montage.py --shotlist ...`
- **Audio**: `lab/sfx.py` + manual layering
- **Polish & final**: `lab/polish.py`, `lab/disclose.py` (AIGC metadata if required)
- **QC & review**: gallery folders + manual phone playback
- **Pre-flight & anti-patterns**: Always consult the docs/ versions before batches

This skill is designed to compose cleanly with the existing lab and vore-research systems.

---

## Next-Level Evolution

Once fundamentals are mastered:
- Train custom LoRAs / fine-tunes for signature predators
- Local ComfyUI + Wan for maximum physics control and zero censorship
- Procedural variation systems (different prey faces on same pred body via face swap techniques)
- Full digestion timelapse series and reformation loops for subscription content

Master this playbook and you will produce vore video that stands out in both free traffic and paid markets in 2026.

---

*This document is the living practical companion to the broader vore research corpus. Update with new model capabilities, discovered prompt patterns, and project tooling improvements as they are validated.*

**End of Vore Video Creation Skill**
