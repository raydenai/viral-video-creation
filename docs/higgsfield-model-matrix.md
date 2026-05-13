# Higgsfield Model Matrix — Verified Facts on Every Model

> Empirical reference. Each entry has verified cost, params, strengths, weaknesses, and a "use when / don't use when" rule. Cost data current as of May 2026.

This is the source of truth for [`story-system.md`](story-system.md) Step 2 (model selection).

## Quick decision: 30 seconds

| You're rendering… | Use |
|---|---|
| Photoreal hands / faces / lifestyle | **`veo3_1` quality=high** |
| Fantasy / dragons / magic / mythical | **`kling3_0` mode=pro** |
| Cinematic action / drama / horror genre | **`seedance_2_0` --genre <genre>** |
| Talking-head AI-avatar ad | **`marketing_studio_video`** |
| Custom character with cross-shot consistency | **`soul_cast` (after Soul ID training)** |
| Image-to-video from a reference still | **`wan2_7`** |
| Still portraits / model-sheet refs | **`nano_banana_2`** |
| Cheapest possible drafts | **`veo3_1_lite`** or **`seedance1_5`** |

For the full decision logic, see below.

## Video models

### `veo3_1` — Google Veo 3.1

- **Verified cost**: 16.5 cr at 9:16 / 6s / quality=basic (single shot, single test)
- **Cost surprise**: `--quality high` quotes SAME as basic (16.5 cr) but produces 3-4× larger files with sharper texture / DOF / contrast. **Always use `quality=high` for Veo. Cost is flat.**
- **Cost-billing inconsistency**: First single-shot run on 2026-05-08 quoted 16.5, billed 33 (2x). Subsequent batch on 2026-05-09 quoted 82.5, billed 82.5 (1x). Treat quotes as lower bound; verify spend after.
- **Params**: aspect_ratio (16:9, 9:16), duration (4/6/8 only), quality (basic/high/ultra), input_image (image-to-video), prompt (required), model (veo-3-1-preview / veo-3-1-fast).
- **Aesthetic**: Photoreal documentary feel. Strong on hands, faces, natural lighting, real-world settings, slow motion.
- **STRONGEST when**: cabinet maker hands, kitchen lifestyle, restoration before/after, founder portraits, anything you'd shoot on a real 35mm camera.
- **CRITICAL FAILURE MODE**: **silently substitutes content** when prompts contain fantasy keywords (dragon, magic, fairy, wizard, mythical). Filter doesn't error — model produces unrelated photoreal scenes that vaguely match safe keywords ("golden hour", "young person", "wonder"). Real example from this lab: dragon-story beats 2-4 with Veo all produced fashion shots / kitchen scenes instead of dragons. **Never use Veo for fantasy content.**
- **Don't use when**: fantasy / mythical / animated / non-photoreal aesthetic.

### `veo3_1_lite` — Google Veo 3.1 Lite

- **Verified cost**: ~lower than veo3_1 (probe before use; not directly tested in this session).
- **Use when**: cheap exploratory drafts in the same aesthetic as Veo 3.1. Iterate prompt at lite cost, then re-render the winner at full Veo 3.1 quality=high.

### `kling3_0` — Kling 3.0

- **Verified cost**: 8.75 cr at 9:16 / 5s / mode=pro / sound=off (single shot, multiple verified renders).
- **Params**: aspect_ratio (16:9, 9:16, 1:1), duration (integer, default 5), mode (pro/std), sound (on/off), medias (array of image/video refs), prompt (required).
- **Aesthetic**: Cinematic motion, fantasy, Pixar-quality stylization. Strong on dragons, magic, mythical, dynamic camera moves.
- **STRONGEST when**: dragons, magical creatures, time-lapse fantasy growth, aerial hero shots, anything that needs convincing motion + fantasy aesthetic.
- **Verified working** for the dragon-story beats 2-4 after Veo failed silently. Same prompts (slightly reworded), Kling produced exactly what was described.
- **`mode=pro` vs `mode=std`**: pro is ~3× cost (still ~9 cr; cheaper than Veo). Pro produces visibly higher-quality output. Use pro for ad-intent / shippable content; std for exploratory drafts.
- **`--sound on`**: enables Kling's native audio generation per shot. Adds ambient + dialogue. Good for first-pass narrative; supplement with bespoke ElevenLabs SFX for hero moments.
- **Don't use when**: documentary photoreal feel is the priority (Veo wins here).

### `kling2_6` — Kling 2.6

- **Older version of Kling.** Slightly cheaper than 3.0 std. Use only if 3.0 has explicit issues for your use case.

### `seedance_2_0` — Seedance 2.0

- **Verified cost**: 18 cr at 9:16 / 4s / mode=std / resolution=720p (no genre); 45 cr at 1080p with genre=epic.
- **Params**: aspect_ratio (auto, 16:9, 9:16, 4:3, 3:4, 1:1, 21:9), duration (integer, default 5), mode (std/fast), resolution (480p/720p/1080p), genre (auto/action/horror/comedy/noir/drama/epic), medias (array), prompt (required).
- **Aesthetic**: Genre-driven cinematic. The `--genre` flag is the killer feature — Seedance interprets prompts through the chosen genre lens.
- **STRONGEST when**: explicit genre rendering. `--genre action` for chase scenes, `--genre noir` for moody detective scenes, `--genre epic` for fantasy battles.
- **Use case**: when you want a CONSISTENT genre tone across multiple shots in the same style. Other models drift between shots; Seedance with --genre keeps tone locked.
- **Don't use when**: cost-sensitive (45 cr at 1080p adds up fast). Or when you don't need explicit genre lock (Veo/Kling cheaper for general realism/fantasy).

### `seedance1_5` — Seedance 1.5

- **Param quirk**: duration only accepts `{4, 8, 12}`. Cost endpoint silently accepts `--duration 5` then render rejects.
- **Use when**: cheaper drafts in the Seedance aesthetic, when 4/8/12s duration works for the beat.
- **`lab/compare.py` `MODEL_PROFILES`** handles the duration snap automatically.

### `wan2_7` — Wan 2.7

- **Verified cost**: 12.5 cr at 9:16 / 5s / 1080p (one test, may have been transient 502).
- **Params**: aspect_ratio, duration (integer, default 5), resolution (720p/1080p), medias (array), prompt (required).
- **Aesthetic**: Image-to-video specialty. Strong when given a reference image to animate from.
- **Use when**: you have a perfect still and want to animate it cinematically.
- **Don't use when**: text-only prompt without an image ref. Wan is image-first.

### `wan2_6` — Wan 2.6

- Older Wan. Use 2.7 by default.

### `marketing_studio_video` — Marketing Studio Video

- **Cost**: variable (depends on mode + resolution + duration; check before rendering).
- **Params**: aspect_ratio (auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16), duration (integer, default 15), mode (ugc / ugc_unboxing / product_showcase / product_review / tv_spot / wild_card / virtual_try_on), resolution (480p/720p/1080p), generate_audio (boolean), avatars (array), product_ids (array), hook_id (object), web_product_ids, ad_reference_id, setting_id.
- **Aesthetic**: Purpose-built for ads. UGC-feel, talking-head, product-showcase, TV-spot, etc.
- **STRONGEST when**: structured ad with avatars/products/hooks pre-uploaded to your Higgsfield Marketing Studio. The mode flag drives the aesthetic.
- **Use when**: client ad campaigns where you've pre-trained avatars + uploaded products. Or when you want explicit `--mode ugc` to bias toward unpolished iPhone-style content.
- **Don't use when**: narrative storytelling (use Kling/Veo). Or when you don't have Marketing Studio assets pre-loaded.

### `soul_cast` — Soul Cast (the consistency model)

- **Cost**: budget-driven (default 50 credits per render).
- **Params**: aspect_ratio (1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 5:4, 4:5, 21:9, 9:21), budget (integer, default 50), prompt (object — structured input).
- **Aesthetic**: Soul-ID-driven character continuity. Render the SAME trained character across N shots without drift.
- **STRONGEST when**: you have a Soul ID trained (via `soul-id create`) and need the same face/body/voice across many shots. The dedicated consistency lane.
- **Use when**: brand mascot, recurring talent, founder content where the character must look identical across shots.
- **Don't use when**: no Soul ID trained yet (train first via `lab/soul_id.py`). Or when the soul_cast aesthetic doesn't match your style anchor — soul_cast has its own look that's different from veo/kling.

### `grok_video` — Grok Video

- **Newer model.** Less tested in this lab. Probe params + cost before use.

### `minimax_hailuo` — Minimax Hailuo

- **Older model.** Use Kling/Seedance/Veo for new work.

## Image models

### `nano_banana_2` — Nano Banana Pro (THE workhorse for refs)

- **Verified cost**: **2 credits per image** at 2k resolution. Effectively free.
- **Params**: aspect_ratio (auto, 1:1, 3:2, 2:3, 4:3, 3:4, 4:5, 5:4, 9:16, 16:9, 21:9), input_images (array — can pass refs to bias output), prompt (required), resolution (1k/2k/4k).
- **Use case**: master refs / model sheets. Generate one canonical image per character/object, use it as `--medias` ref for video shots.
- **STRONGEST when**: locked-in single-character portraits, product hero shots, scene composites, anything you'll reuse as a video reference.
- **Don't use when**: video. (It's an image model.)

## When to combine models in one batch

Default: don't (anti-pattern A3 — aesthetic drift). One model per story.

Acceptable mixing scenarios:

1. **`nano_banana_2`** for refs + **`kling3_0` / `veo3_1`** for video. The image model isn't part of the video aesthetic; it's just providing the character anchor.
2. **`veo3_1`** for documentary establishing shots + **`kling3_0` pro** for fantasy/transformation moments — but only if the story narratively justifies the aesthetic shift (e.g. character enters a dream world). Apply post-grade pass to harmonize palettes.
3. **A/B model compare** via `lab/compare.py` — explicitly testing models against each other. Output is per-model variants, not stitched.

## Cost-per-second cheat sheet (9:16 vertical, May 2026 prices)

| Model + config | Cost | $-ish equivalent (creator plan) |
|---|---:|---:|
| `nano_banana_2` 2k still | 2 cr | $0.04 |
| `kling3_0` mode=std 5s | ~6 cr | $0.12 |
| `kling3_0` mode=pro 5s sound=off | 8.75 cr | $0.18 |
| `veo3_1` quality=basic 6s | 16.5 cr | $0.33 |
| `veo3_1` quality=high 6s | 16.5 cr (flat!) | $0.33 |
| `seedance_2_0` 4s 720p std | 18 cr | $0.36 |
| `seedance_2_0` 5s 1080p genre=epic | 45 cr | $0.90 |
| `wan2_7` 5s 1080p | 12.5 cr | $0.25 |
| `soul_cast` (default budget) | 50 cr | $1.00 |

## Models we have NOT yet verified

- `veo3` (older Veo)
- `veo3_1_lite` (cost not directly probed)
- `kling2_6` (older Kling)
- `wan2_6` (older Wan)
- `grok_video`
- `minimax_hailuo`

When you use one for the first time: probe `higgsfield model get <model>`, run a single-shot test, document cost + aesthetic + strengths here.

## Update protocol

When you discover something new (new cost, new failure mode, new strength):

1. Update the relevant section above.
2. Add the empirical evidence (cost test, render result).
3. If it changes a model's "use when / don't use when", update [`story-system.md`](story-system.md) Step 2.
4. If it's a failure mode, add to [`cinematic-anti-patterns.md`](cinematic-anti-patterns.md).

The matrix compounds with usage.
