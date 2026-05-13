# Pre-Flight Protocol — Mandatory Checklist Before Every Render Batch

> Run this checklist BEFORE spending credits on any multi-shot render. `lab/preflight.py` enforces the auto-checkable rules; the manual rules are your responsibility.

This protocol exists because **every entry in [`cinematic-anti-patterns.md`](cinematic-anti-patterns.md) was a real failure**. The protocol catches them BEFORE credits are spent.

## When this protocol applies

- **MANDATORY** for any render batch with ≥ 2 shots (compare/batch/promote/replicate/multi-beat stories).
- **MANDATORY** for any `intended_use=ad` render, regardless of shot count.
- **OPTIONAL** for one-off `lab/render.py` exploratory single shots — but recommended.

## The 9-step pre-flight

### 1. Define the story / batch shape

- [ ] What framework am I using? (transformation / hook-story / monologue / proof-stack / pas-ad / product-demo / other)
- [ ] How many shots / beats? Total duration?
- [ ] What's the `intended_use`? (organic / ad / uat)
- [ ] Which platform(s)? (`ad_platforms`)
- [ ] If `intended_use=ad`: what's the `target_persona` (price-sensitive / status-driven / etc.)?

> **Fails if**: framework + shot count + intended_use unclear. Don't render until you can answer.

### 2. Pick ONE model for the entire batch

- [ ] Read [`higgsfield-model-matrix.md`](higgsfield-model-matrix.md) to pick the right model for THIS content type.
- [ ] All shots in the batch use the SAME model.

> **Fails if**: shotlist has multiple models. Mixing creates aesthetic drift (anti-pattern A3). Override only with a `style_bridge` justification.

### 3. Check content vs model compatibility (block fantasy on Veo)

- [ ] If prompts contain ANY of: `dragon`, `magic`, `wizard`, `fairy`, `mythical`, `unicorn`, `phoenix`, `troll`, `sorcerer`, `enchanted`, `mystical`, `fantasy creature` → **NEVER use Veo 3.1**. Route to Kling 3.0 pro or Seedance 2.0 `--genre epic`.
- [ ] If prompts contain text/logos/captions → strip from prompt; layer via ffmpeg drawtext.
- [ ] If prompts contain meta-intent words (`viral`, `scroll-stopping`, `engaging`) → strip; replace with concrete visuals.

> **Fails if**: fantasy keywords routed to Veo. Anti-pattern D1 (silent content substitution).

### 4. Lock master refs for recurring characters/objects

For any character that appears in 2+ beats:

- [ ] Generate `characters/<name>/master-<name>.png` via `nano_banana_2` if not already done.
- [ ] Verify the master ref's appearance is what you want (review the still).
- [ ] Note the path for use in step 6.

For any object that appears in 2+ beats:

- [ ] Generate `refs/master-<object>.png` via `nano_banana_2`.

> **Fails if**: any recurring entity lacks a master ref. Anti-patterns A1 + A2 (character/object drift).

### 5. Lint every prompt

For each beat's prompt:

- [ ] Single tone adjective only (not "cinematic AND dramatic AND epic")
- [ ] Concrete framing word (macro / wide / 3/4 / low angle / locked-off)
- [ ] Explicit motion verb if action is depicted (sliding / dragging / moving / falling)
- [ ] No text/logos described
- [ ] No meta-intent words
- [ ] Color palette explicitly named (warm tungsten / cold daylight / golden hour)

> **Fails if**: any beat fails any prompt-lint rule. Anti-patterns H1-H4.

### 6. Wire master refs into the shotlist

For every beat that contains a master-ref'd character or object:

- [ ] Add `--medias <master-X.png>` to the render command (or the `medias` field in the shotlist YAML).
- [ ] In the prompt, explicitly reference: *"the same [character] from the reference image"*.

> **Fails if**: master ref defined but not used in shots. Worse than not having it.

### 7. Cost-check the entire batch

- [ ] Run cost-check on every beat in parallel.
- [ ] Sum the total.
- [ ] Compare to `higgsfield account status` balance.
- [ ] **MUST have ≥ 2× quoted total available** (cost endpoint can be off by up to 2×, anti-pattern E1).

> **Fails if**: balance < 2× quoted total. Top up before rendering.

### 8. Spec consistency for concat

- [ ] All beats target same `aspect_ratio`
- [ ] All beats target same `duration` (per-model: Veo {4,6,8}, Seedance 1.5 {4,8,12}, others arbitrary)
- [ ] All beats target same `quality` if applicable

> **Fails if**: any beat differs. Different specs cause concat issues (anti-patterns B1-B3).

### 9. Audio plan

- [ ] Music bed selected (`music/<file>.mp3`)
- [ ] SFX plan: which beats need bespoke SFX? (egg crack, dragon roar, wing whoosh, etc.)
- [ ] Voice plan: any VO? File or ElevenLabs voice_id?
- [ ] Native audio decision: `--sound on` (Kling) vs `--sound off` + post-layered SFX

> **Fails if**: narrative content has no audio plan. Anti-pattern C1 (silent narrative). Internal-only renders MAY skip.

## Post-render verification (run after the batch)

### A. Per-shot visual review

- [ ] Extract a frame at t = mid-clip from each rendered beat.
- [ ] Visually verify the prompt was rendered (not silently substituted, anti-pattern D1).
- [ ] Visually verify recurring characters/objects look consistent (anti-patterns A1-A2).

> **Fails if**: any beat doesn't match its prompt. Re-render that beat.

### B. Spec match across beats

- [ ] `ffprobe` every output: codec, profile, level, width, height, fps, sar, pix_fmt.
- [ ] All beats must match across all fields.

> **Fails if**: any field differs. Anti-pattern B1 (concat-profile mismatch).

### C. Concat with re-encode (NEVER -c copy across models)

- [ ] Use `filter_complex concat` + `libx264 -profile:v high -level 4.0 -preset medium -crf 18`.
- [ ] Verify total duration = sum of beat durations (drift < 0.1s).
- [ ] Verify final output plays cleanly through all beats (sample frames at t=2 of each beat region).

> **Fails if**: `-c copy` was used across mixed-model sources, or duration drift > 0.1s, or playback freezes.

### D. Audio mix

- [ ] `lab/score.py` applied with `loudnorm I=-14 TP=-1 LRA=11`.
- [ ] Music + SFX + (optional) voice all layered, sidechain-ducked if voice present.
- [ ] Final loudness verified within ±1 LUFS of -14 (`ffmpeg loudnorm` print pass).

> **Fails if**: loudness off, or SFX missing on narrative content (anti-patterns C2-C3).

### E. AIGC disclosure (ad-intent only)

- [ ] `lab/disclose.py` ran on the final mp4.
- [ ] `ffprobe` round-trip verifies: keywords + comment-as-JSON + description + creator all present.
- [ ] Burn a watermark via `--burn-watermark` if the ad campaign is high-risk.

> **Fails if**: `intended_use=ad` and no `*-disclosed.mp4` sibling. Anti-pattern F1 (compliance fail).

### F. Schema-complete sidecar JSON

- [ ] `render-NNN.json` has all v3 schema fields populated where applicable.
- [ ] `intended_use`, `ad_platforms`, `ai_disclosure_required`, `target_persona`, `pas_phase`, `micro_hook_count`.
- [ ] After watching: `rating`, `hook_archetype`, `visual_archetype`, `self_thumbstop`, `predicted_hold_15s`, `vbench_axes`.

> **Fails if**: ad-intent renders missing disclosure fields. Soft-fails if rating fields blank — but rate before promoting.

## Programmatic enforcement

`lab/preflight.py <shotlist.yaml>` runs all auto-checkable rules:

- Step 2 (single model)
- Step 3 (fantasy-on-Veo block)
- Step 5 (prompt lint — adjective/framing/motion/meta)
- Step 6 (master refs wired)
- Step 7 (cost × 2 < balance)
- Step 8 (spec consistency)

Returns exit code 0 (green-light) or 1 (block, with reasoning per rule).

For batches with `intended_use=ad`, post-render the script also verifies:

- Step E (disclosure ran)
- Step F (schema complete)

## When to skip the protocol

Never on production work. Acceptable exceptions:

- One-off creative exploration (single beat, no batch context).
- A/B compares where the whole point is varying one dimension.
- Internal UAT renders (`intended_use=uat`).

But: **the moment you intend to ship the output**, run the protocol. Retroactively if needed.

## When the protocol is wrong

This protocol is the snapshot of what we know in May 2026. New failure modes will emerge. When you discover one:

1. Fix the immediate issue.
2. Add an entry to [`cinematic-anti-patterns.md`](cinematic-anti-patterns.md) with detection + fix.
3. Add a corresponding pre-flight rule here.
4. Implement the rule in `lab/preflight.py`.

The protocol compounds.
