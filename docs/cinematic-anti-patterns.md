# Cinematic Anti-Patterns — Errors That Wreck AI Video Output

> Empirical catalog from real failures. Every entry is a bug we hit (or would have hit), with detection criteria and the fix. Read this BEFORE every multi-shot render.

This doc pairs with:

- [`pre-flight-protocol.md`](pre-flight-protocol.md) — the checklist that catches these
- [`story-system.md`](story-system.md) — the decision tree that prevents them
- [`higgsfield-model-matrix.md`](higgsfield-model-matrix.md) — the model-by-content-type reference

## How to use this doc

Every anti-pattern below has the same shape:

- **Symptom** — what the broken output looks like
- **Root cause** — why the system produced that output
- **Detection** — how to catch it (auto or manual)
- **Fix** — concrete remediation
- **Prevention** — pre-flight rule that stops it from recurring

When you hit a new failure mode, **add it here** with the same shape. This doc compounds over time — each entry is a permanent immune-system response.

---

## A. Cross-shot consistency failures (the dragon-story killer)

### A1. Character drift across shots

- **Symptom**: The "same kid" looks different in beat 1 vs beat 4. Hair color shifts, age shifts, gender presentation flips. (Real example from this lab: dragon-story beat 1 had a young boy with dark curls; beat 4 had a long-haired teen rider.)
- **Root cause**: Each shot is generated independently. Models have no shared identity anchor. Text descriptions like "a young child" produce a different individual every time.
- **Detection**: Side-by-side frame review at t=2 of every beat. If you can't say "that's the same person" with confidence in 2 seconds, you have drift.
- **Fix**:
  1. Generate a master character portrait via `nano_banana_2` (~2 cr, one-time).
  2. Pass that portrait as `--medias <master-kid.png>` to EVERY video shot featuring the character.
  3. In the prompt, explicitly reference the master image: *"the same boy from the reference image, now [doing X]"*.
- **Prevention** (pre-flight):
  - Any multi-shot story with a recurring character MUST have `characters/<name>/master-<name>.png` defined.
  - `lab/preflight.py` blocks the render batch if a recurring `target_persona` lacks a master ref.

### A2. Object drift across shots

- **Symptom**: The egg in beat 1 is teal-blue striped; the egg in beat 2 is plain white shell fragments. The product packaging color shifts.
- **Root cause**: Same as A1 — independent generation, no shared anchor.
- **Detection**: Frame-by-frame visual review of the recurring object across all shots that contain it.
- **Fix**: Same as A1, but with `master-<object>.png`. Use `--medias <master-egg.png>` for every beat that contains the egg.
- **Prevention**: pre-flight rule — every named object referenced in 2+ beats requires a master ref.

### A3. Style/aesthetic mismatch across shots

- **Symptom**: Beat 1 looks photoreal documentary (Veo 3.1); beats 2-4 look stylized Pixar (Kling 3.0 pro). Cuts feel like 2 different shows spliced.
- **Root cause**: Different models have different aesthetics. Mixing models in one story without a reason produces aesthetic schizophrenia.
- **Detection**: Color-grade + lighting-style consistency check — same warm/cool palette, same grain, same DOF treatment across all beats?
- **Fix**:
  - Pick ONE model for an entire story unless you have a specific narrative reason to switch.
  - If you must mix (e.g. Veo refuses fantasy content per E1 below), apply post-grade pass: ffmpeg `colorchannelmixer` or `eq` to match palettes. Or re-render the photoreal shot in the stylized model.
- **Prevention**: pre-flight rule — single `model` field in the shotlist; switching mid-story requires a `style_bridge` justification line.

### A4. Lighting/color continuity break

- **Symptom**: Beat 3 ends in cold blue; beat 4 opens in warm amber with no transition. Reads as "wrong scene" not "deliberate shift".
- **Root cause**: Each shot prompt specified lighting independently without a continuity rule.
- **Detection**: Compare the LAST frame of beat N to the FIRST frame of beat N+1. The eye should accept the color shift as motivated (sunset arriving, character entering new space) — if it reads as random, fix.
- **Fix**: In every shotlist, add a `color_palette_arc` field describing the intended cold→warm or single-tone progression. Each beat's prompt names its target palette explicitly.
- **Prevention**: shotlist YAML schema must include `color_palette_arc` field.

---

## B. Concat / encoding failures (the lagging-mp4 killer)

### B1. H.264 profile/level mismatch on `-c copy` concat

- **Symptom**: Final video plays beat 1 fine, then freezes/glitches. Some players show only the first scene. (Real example from this lab — Veo wrote `High`/level 40 + Kling pro wrote `Main`/level 50; concat played beat 1 then froze.)
- **Root cause**: `ffmpeg -f concat -c copy` splices mp4 atoms without re-writing SPS/PPS NAL units. Players choke at the profile boundary.
- **Detection**: `ffprobe -v error -show_entries stream=profile,level $f` per source. If profile or level differs across sources → guaranteed playback issue.
- **Fix**: Re-encode through `filter_complex concat`:

  ```bash
  ffmpeg -i a.mp4 -i b.mp4 -i c.mp4 \
    -filter_complex "[0:v]setsar=1,fps=24,format=yuv420p[v0];
                     [1:v]setsar=1,fps=24,format=yuv420p[v1];
                     [2:v]setsar=1,fps=24,format=yuv420p[v2];
                     [v0][v1][v2]concat=n=3:v=1:a=0[out]" \
    -map "[out]" \
    -c:v libx264 -profile:v high -level 4.0 -preset medium -crf 18 \
    -pix_fmt yuv420p -movflags +faststart \
    out.mp4
  ```

- **Prevention**: NEVER use `-c copy` concat across shots from different models. Default to `filter_complex concat` + re-encode.

### B2. SAR / PAR mismatch

- **Symptom**: Some scenes look subtly stretched or squished. Squares aren't square in some clips.
- **Root cause**: One source has `sample_aspect_ratio` not 1:1; another has 1:1. Player applies SAR per-clip → visual distortion at the boundary.
- **Detection**: `ffprobe -v error -show_entries stream=sample_aspect_ratio` — anything other than `1:1` or `N/A` is suspect.
- **Fix**: Add `setsar=1` to every input filter chain.
- **Prevention**: pre-flight rule — `setsar=1` is mandatory in every concat filter.

### B3. fps mismatch causing audio desync

- **Symptom**: Video plays but audio drifts after a cut. Lipsync wrong on talking-head ads.
- **Root cause**: One clip is 24 fps, another is 30 fps. ffmpeg picks one and the other gets re-timed wrong.
- **Detection**: `ffprobe -show_entries stream=r_frame_rate` per source.
- **Fix**: Add `fps=24` (or `fps=30`) explicitly in every input filter chain. Pick ONE rate per project.
- **Prevention**: pre-flight rule — all sources must share `r_frame_rate`; mixed rates require explicit `--target-fps` override.

### B4. `-shortest` audio-truncation footgun

- **Symptom**: Final mp4 is 3 seconds shorter than expected. Last 3 seconds of dialog/SFX missing.
- **Root cause**: `-shortest` truncates output to the shortest input stream. If music ends before video, video gets cut.
- **Detection**: Compare output duration to expected video duration. Drift > 0.2s = bug.
- **Fix**: Use explicit `-t <duration>` + `atrim=duration=<seconds>` filter. NEVER rely on `-shortest`.
- **Prevention**: `lab/score.py` already does this correctly. Any new ffmpeg pipeline must follow the same pattern.

### B5. Boundary duplication lag (P1)

- **Symptom**: Story plays but a 1-2 second segment around a beat boundary feels like a freeze, even though every individual frame is moving. Diagnosed in dragon-story-final.mp4 v3 (2026-05-09).
- **Root cause**: AI generators (Kling, Veo, Seedance) often render the same pose at the END of beat N and the START of beat N+1. With end-frame chaining (`--start-image` from beat N's last frame), Beat N+1 begins almost identical to where N left off. Viewer perceives ~1s of static hold.
- **Detection**: Extract frames at `t = cut - 0.2`, `t = cut`, `t = cut + 0.5`, `t = cut + 1.0`, `t = cut + 1.5`. If poses are near-duplicate across the boundary for >1s, you have boundary lag.
- **Fix**: `lab/polish.py --trim-lag CUT:DURATION`. Drops the duplicated frames. Pose-match guarantees the cut stays invisible.
- **Prevention**: When chaining beats with `--start-image`, prompt beat N+1 to START with a DIFFERENT action than beat N ended with. Don't let both beats hold the same pose.

### B6. Hard cut feels flat between two static close-ups (P5)

- **Symptom**: After fixing B5 lag, the hard cut still feels jumpy because both sides are static framings. Viewer notices the cut.
- **Root cause**: The eye reads change-without-motion as a "jump." Cinema solves this with motion across cuts.
- **Detection**: If both `t = cut - 0.1` and `t = cut + 0.1` are static framings (no camera motion in either side), the cut will feel flat.
- **Fix**: `lab/polish.py --motion-bridge CUT:LEAD:TRAIL:ZOOM` (e.g., `5.04:0.5:0.5:1.10`). Push-in 1.0→1.10 over LEAD seconds before cut, settle 1.10→1.0 over TRAIL seconds after. Eye reads as continuous camera lunge.
- **Prevention**: Don't add visible xfade dissolves to "fix" this — they read amateur and break TikTok pacing. Motion-bridge is the right tool.

---

## C. Audio failures

### C1. Silent narrative content

- **Symptom**: Story video is video-only, no music, no SFX. Reads as "internal proof of concept" rather than "shippable content". (Per 2026 TikTok research, audio carries ~40% of viewer engagement.)
- **Root cause**: Forgetting to score, or assuming "captions cover the silence". They don't.
- **Detection**: `ffprobe -show_streams` — if no `audio` stream OR audio stream is silent (mean volume < -60 dB) on a narrative piece → fail.
- **Fix**: Run `lab/score.py` with at minimum a music bed. Add SFX where the visuals demand it (egg crack, wing whoosh, magic shimmer).
- **Prevention**: pre-flight rule — `intended_use=organic|ad` shipping renders MUST have audio. Internal/UAT renders MAY be silent.

### C2. Missing diegetic SFX

- **Symptom**: Dragon flies but you don't hear wings. Egg cracks but no sound. Music alone carries the audio. (Real example: dragon-story v1 had only synth music — no egg crack, no hatch bubble, no roar, no wing flap.)
- **Root cause**: Music bed without SFX layer. Veo/Kling can generate native audio (`--sound on`) but it was disabled. No bespoke SFX layered after.
- **Detection**: Per-beat checklist — does each beat have a *signature* SFX matching the on-screen action?
- **Fix**:
  - **Option A**: Re-render with `--sound on` on Kling. Generates ambient + dialogue automatically.
  - **Option B**: Generate bespoke SFX via ElevenLabs Sound Effects API (text → 1-3s SFX). Layer at beat-start timestamps with `lab/score.py --sfx`.
  - **Option C**: Free libraries (Freesound.org, Pixabay) — manual download + mix.
- **Prevention**: pre-flight rule — narrative renders require either `--sound on` per beat OR explicit `sfx_layer` entries in the shotlist.

### C3. Loudness too high or too low for platform

- **Symptom**: TikTok/Meta normalizes audio at upload. If you ship at -8 LUFS, platform clips you. If you ship at -20 LUFS, platform boosts unevenly and SFX punch is lost.
- **Root cause**: No loudness normalization in the score pipeline.
- **Detection**: `ffmpeg -i in.mp4 -af "loudnorm=I=-14:print_format=summary" -f null -` — check `Output Integrated`. Should be -14 LUFS ± 1.
- **Fix**: Apply `loudnorm=I=-14:TP=-1:LRA=11` filter in the mix. (Already done in `lab/score.py`.)
- **Prevention**: enforce loudness target in `score.py`. Reject mixes outside ±1 LUFS of -14.

### C4. Music drowns voice

- **Symptom**: VO is hard to hear over music. The hook line gets lost.
- **Root cause**: Music + voice mixed at equal volume; no sidechain ducking.
- **Detection**: Listen on phone speaker (not studio monitors). If you can't make out every VO word at -10 dB output, fix.
- **Fix**: `score.py` already applies sidechain compression (threshold=0.05, ratio=8:1, attack=20ms, release=300ms) when both music + voice present.
- **Prevention**: any voice + music mix must use sidechaincompress. Music-only is fine.

---

## D. Model-specific content failures

### D1. Veo 3.1 silently substitutes content for fantasy/magical prompts

- **Symptom**: Prompt asks for "dragon hatching from egg in a child's hand"; Veo outputs a man in a leather jacket walking down an alley. NO error. Just billed for unrelated content. (Real example from this lab: dragon-story beats 2-4 with Veo all produced fashion shots / kitchen scenes instead of dragons.)
- **Root cause**: Veo 3.1's content filter doesn't reject fantasy keywords — it sanitizes by latching onto safe-keyword combinations ("golden hour", "young person", "wonder") and producing a benign photoreal scene.
- **Detection**: Visual review of every fantasy-prompt output. If the rendered content doesn't contain the named subject (dragon, magic, etc.), it failed silently.
- **Fix**: Pivot fantasy/magical content to **Kling 3.0 pro** (handles dragons, magic, cinematic motion correctly) or **Seedance 2.0 with `--genre epic`**. Both render fantasy content as prompted.
- **Prevention**: `higgsfield-model-matrix.md` rule — fantasy content goes to Kling/Seedance, never Veo. `lab/preflight.py` blocks Veo if the prompt contains fantasy-keyword triggers (dragon, magic, fairy, wizard, mythical, etc.) and routes to Kling instead.

### D2. Veo writing literal text into the visual

- **Symptom**: Prompt mentions "a sign saying 'open'" → Veo renders a sign with garbled approximated letters. Brand logos render as deformed text.
- **Root cause**: Veo treats text descriptions as visual content.
- **Detection**: Any prompt mentioning specific words/text/logos.
- **Fix**: Remove all text references from the prompt. Burn caption/text via `ffmpeg drawtext` post-render.
- **Prevention**: pre-flight rule — strip prompts of text-rendering language; any caption goes via the burned-caption layer.

### D3. Seedance duration constraint

- **Symptom**: `seedance1_5 --duration 5` errors with "duration=5 not allowed (4,8,12)". Quote endpoint accepts; render rejects.
- **Root cause**: Seedance 1.5 only accepts duration in `{4, 8, 12}`. Cost endpoint doesn't validate.
- **Detection**: `higgsfield model get seedance1_5` shows `supported_durations`.
- **Fix**: Snap duration to `{4, 8, 12}` for Seedance 1.5. `lab/compare.py` already does this via `MODEL_PROFILES`.
- **Prevention**: pre-flight rule — every model has `supported_durations`; reject batches with unsupported values.

### D4. Veo `--quality high` cost endpoint quotes same as basic

- **Symptom**: Cost endpoint says 16.5 cr; actual billing matches but file is 3-4× larger. Surprise: HIGH gives more quality at no extra cost.
- **Root cause**: Higgsfield's pricing for Veo is currently flat across quality tiers (or cost endpoint has a quality-blind bug).
- **Detection**: ffprobe file size + bitrate after render.
- **Fix**: Always use `--quality high` for Veo. Cost is identical; output is sharper.
- **Prevention**: default `--quality high` in `render.py`/`batch.py`/`compare.py` profiles.

### D5. mp4 muxer drops custom metadata keys

- **Symptom**: ffmpeg `-metadata ai_generated=true` writes nothing; `ffprobe` shows no `ai_*` fields. Disclosure metadata silently lost. (Real example: lab/disclose.py first attempt failed verification.)
- **Root cause**: mp4 (ISO BMFF) muxer only persists a fixed set of iTunes/QuickTime tags. Custom keys are dropped.
- **Detection**: ffprobe round-trip after muxing — read back what you wrote.
- **Fix**: Pack custom data into supported tags: `keywords`, `comment` (as JSON), `description`, `creator`. (Already fixed in `lab/disclose.py`.)
- **Prevention**: any new metadata-writing tool must round-trip-verify before declaring success.

---

## E. Cost / budget failures

### E1. Cost endpoint accuracy drift

- **Symptom**: Quote 16.5 cr; bill 33 cr (2× actual). Or quote 82.5; bill 82.5 (1×). Inconsistent across runs.
- **Root cause**: Higgsfield's cost endpoint is documented as best-effort; can be wrong by up to 2× under load or for certain configs.
- **Detection**: `higgsfield account status` before + after batch; compare quoted total to balance delta.
- **Fix**: Treat the quote as a **lower bound**. Always have ≥2× quoted credits available before a batch.
- **Prevention**: pre-flight rule — batch cost quote × 2 must be ≤ available balance.

### E2. Failed-render still bills

- **Symptom**: HTTP 504 from server, render fails, yet credits decremented.
- **Root cause**: Higgsfield bills on submission, not on success. Server-side timeout doesn't refund.
- **Detection**: `account status` delta vs successful render count.
- **Fix**: Higgsfield support ticket; not auto-recoverable.
- **Prevention**: avoid retry storms. Single retry max per failed beat.

### E3. Spending without rating

- **Symptom**: 30 renders generated, 0 rated. `learn.py` shows nothing useful. Money spent for no signal.
- **Root cause**: No discipline on the rating step.
- **Detection**: `learn.py` rated-vs-rendered ratio. < 50% = problem.
- **Fix**: Block new render batches when rated coverage falls below threshold.
- **Prevention**: pre-flight rule — soft-block batches when rating coverage is < 80% on the last 14 days of renders.

---

## F. Compliance / distribution failures

### F1. Missing AIGC disclosure on ad-intent renders

- **Symptom**: Ad approved internally, then rejected by TikTok/Meta for missing AI-content disclosure. Penalty: account-wide compliance review, all campaigns paused.
- **Root cause**: Forgetting to run `lab/disclose.py` before launch.
- **Detection**: Sidecar check — every render with `intended_use=ad` should have a `*-disclosed.mp4` sibling.
- **Fix**: Run `lab/disclose.py` for every ad-intent render before upload.
- **Prevention**: pre-flight rule — `intended_use=ad` cannot be marked publish-ready without a disclosed sibling file.

### F2. Forgetting platform-side AI toggle

- **Symptom**: Even with `disclose.py` ran, ad rejected because the platform's upload-time "Made with AI" toggle wasn't checked.
- **Root cause**: `disclose.py` is layer 2 (file-level metadata). The platform UI toggle is layer 1 (canonical disclosure). Both required for full compliance.
- **Detection**: Manual upload-checklist verification.
- **Fix**: Always check the AI-content toggle in TikTok Ads Manager / Meta Business Manager before submitting.
- **Prevention**: include the toggle step in the publish runbook (separate doc, not lab-side).

### F3. Wrong aspect for platform

- **Symptom**: 16:9 horizontal video uploaded to TikTok → black bars, algo demotes.
- **Root cause**: Single source render at one aspect ratio, distributed cross-platform without per-platform reframing.
- **Detection**: target platform vs source aspect ratio.
- **Fix**: Re-render or re-frame per platform. TikTok/IG Reels/YT Shorts → 9:16. YouTube long-form → 16:9. LinkedIn → 1:1.
- **Prevention**: pre-flight rule — `ad_platforms` field cross-checked against source `aspect_ratio`. Mismatched → warn.

---

## G. Workflow / rating failures

### G1. Single-rater bias

- **Symptom**: All renders rated by Claude on stills. Real audience (mute scroll on a phone) reacts differently. `learn.py` correlations don't predict actual virality.
- **Root cause**: Self-rating is a calibration tool, not ground truth.
- **Detection**: Compare `learn.py` win-rate to actual platform analytics once published. Correlation < 0.5 → self-rating is mis-calibrated.
- **Fix**: Real platform analytics integration (Tier 2 in the strategic plan). Until then, multi-human rating + occasional human gut-check on Claude's ratings.
- **Prevention**: don't deploy taste-driven decisions without at least one human rating. Self-rating is a speed tool, not an authority.

### G2. Rating from stills, not motion

- **Symptom**: Render gets ★4 on still review; on full motion review it's a ★2 because the motion is glitchy.
- **Root cause**: Single-frame rating misses motion plausibility, character drift mid-shot, anatomical errors that only appear in motion.
- **Detection**: Spot-check 3-5 random renders monthly with full motion review. If still-rating ≠ motion-rating consistently → recalibrate.
- **Fix**: For high-stakes renders (anything intended_use=ad), require full-clip review.
- **Prevention**: ratings on `intended_use=ad` renders MUST come from full-clip review, not stills.

### G3. Skipping the muted-feed test

- **Symptom**: Render rated highly with audio playing; flops on TikTok where 80% of views are muted-default.
- **Root cause**: Audio carries the emotion in the rating context but won't on the platform.
- **Detection**: Ratings done on phone with sound off.
- **Fix**: Always rate on phone with audio muted. Audio-on review is a separate calibration pass.
- **Prevention**: rating runbook (separate doc) must specify "sound off, phone screen, room ≤ ambient noise".

---

## H. Prompt-engineering failures

### H1. Adjective stacking

- **Symptom**: Prompt has "cinematic AND dramatic AND epic AND moody" → Veo over-saturates lighting; result reads as fake.
- **Root cause**: Multiple competing tone adjectives confuse the model.
- **Detection**: Count tone adjectives in prompt. > 1 = risk.
- **Fix**: Pick ONE tone adjective per prompt.
- **Prevention**: pre-flight prompt-lint — flag prompts with > 2 cinematography/tone adjectives.

### H2. Generic framing

- **Symptom**: "Cinematic shot of a kitchen" → generic stock-photo output.
- **Root cause**: "Cinematic shot" is meta-description; models need concrete framing (macro, wide, 3/4, low angle, etc.).
- **Detection**: Prompt review — does it specify framing concretely?
- **Fix**: Replace "cinematic shot" with explicit framing word.
- **Prevention**: prompt-lint — flag generic terms ("cinematic", "amazing", "viral", "scroll-stopping") that the model can't render.

### H3. Meta-intent in the prompt

- **Symptom**: Prompt says "make this scroll-stopping" or "viral hook" — model can't render meta-level intent; produces nothing useful from those tokens.
- **Root cause**: Models render visual descriptions, not strategic goals.
- **Detection**: Prompt contains "viral" / "scroll-stopping" / "engaging" / similar.
- **Fix**: Translate meta-intent into concrete visual directives. "Scroll-stopping" → "single subject in dead-center frame against pure-black background".
- **Prevention**: prompt-lint — block meta-intent words in the visual prompt.

### H4. Motion implied, not stated

- **Symptom**: Prompt asks "hand running smoothly along oak surface, fingertips trailing through grain" → render shows hand resting flat. Motion lost. (Real example: dragon-story render-004.)
- **Root cause**: Model defaults to static when motion isn't stated with explicit verbs.
- **Detection**: Visual review — is the action described actually happening on-screen?
- **Fix**: Use imperative motion verbs (sliding, dragging, moving, running, falling, in motion). Add explicit direction (frame-left to frame-right, top-down).
- **Prevention**: prompt template requires a motion-verb field for any beat that depicts an action.

---

## I. Distribution / scale failures

### I1. No UTM tracking

- **Symptom**: Ad runs, gets clicks; you can't attribute leads back to specific render templates. No CPL data.
- **Root cause**: Forgetting UTM tags on the link distributed.
- **Fix**: UTM-tag every distributed URL with `utm_campaign=<render_id>`. Build attribution via short URL with redirect tracking.
- **Prevention**: any `intended_use=ad` published render must have a UTM-tagged URL recorded in its sidecar.

### I2. Cross-platform monoculture

- **Symptom**: Same exact creative posted to TikTok + IG + YT Shorts. Each platform rewards different aesthetics; one-size-fits-all underperforms.
- **Root cause**: Re-using the same MP4 across platforms.
- **Fix**: Per-platform variants — TikTok prefers raw/lo-fi, IG prefers polished, YT Shorts prefers narrative.
- **Prevention**: shotlist `ad_platforms` field triggers per-platform render variants if `len(ad_platforms) > 1`.

---

## When you find a new pattern

Add it. Use the same shape. Reference the real failure case (which render? which date? which model?).

This doc compounds. Every entry stops one bug forever — across all clients, all niches, all future sessions.
