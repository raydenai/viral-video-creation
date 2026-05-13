---
genre: cinematic
version: 0.1
default_model: veo3_1
default_duration: 6
default_aspect: "9:16"
default_quality: basic
---

# Cinematic — Prompt Library

Film-look, photoreal, documentary-feel video. Use when you want the output to feel like a slow-cinema short, not a marketing spot. Reads as "premium" without overtly trying. **Not for**: fast-cut energy edits, anime, motion-design, or anything cartoony.

## Style anchor (locked)

The phrase that opens every cinematic prompt:

> *Cinematic 35mm, naturalistic film grain, shallow depth of field, photoreal documentary feel.*

Use this verbatim. Validated across 5 shots in the cabinet-transformation pilot (gallery render-001..005, 2026-05-09). Producing predictable lighting + lens behavior.

## 2-second hook bank

The opening 1.5 seconds. Each entry is a complete first-shot description.

- *Macro close-up of weathered hands gripping a hand tool, sawdust scattering, warm tungsten light, deep shadows.*
- *A hand pushes open a heavy wooden door, sunlight pouring through warm amber, dust particles drifting in a sunbeam.*
- *A weary hand on a computer mouse in a corporate cubicle, fluorescent overhead light flickering, gray fabric walls.*
- *Tight on a single drop of water hitting still surface — perfect circular ripple, slow motion, monochromatic cool palette.*
- *Wide hero shot of a stunning custom interior at golden hour, dust motes drifting through tall windows.*
- *Ember-lit close-up of a hand pouring whisky into a heavy crystal glass, deep amber glow, single practical lamp.*
- *POV shot of feet walking on weathered hardwood, morning light streaming sideways across floorboards.*
- *Macro of fingers turning the page of a leather-bound notebook, soft window light, shallow depth.*

## Camera & motion vocabulary

- **Slow push-in**: lock or barely-perceptible dolly-in. Default for cinematic close-ups. Reads as "deliberate."
- **Locked-off**: zero camera movement. Use when subject motion is the story.
- **Slow handheld**: subtle breathing camera. Use for intimate scenes; avoid for product shots (reads jittery).
- **Slow dolly-in / pan**: 4-8s smooth move across subject. Reads as "establishing" or "reveal."
- **Macro / 3/4 / wide hero**: pick one explicitly. Don't say "cinematic shot" — name the framing.

## Lighting vocabulary

- **Warm tungsten + window-light dyad**: workshop, kitchen, study scenes. Cabinet pilot palette.
- **Cold blue-white fluorescent**: corporate, sterile, "before" states. Pilot beat 1.
- **Golden hour through tall windows**: hero shot for "after" states. Pilot beat 5.
- **Amber sunbeam with dust particles**: catalyst / transition moments. Pilot beat 2.
- **2:1 contrast ratio**: deep shadows, modeling on subject. Avoid 4:1 flat for this genre.

## Example prompts (proven)

### Example 1 — Master craftsman hands (struggle beat)

```text
Cinematic 35mm, naturalistic film grain, shallow depth of field, photoreal documentary feel. Vertical 9:16 framing.
Macro close-up of weathered hands gripping a hand plane on rough oak, sawdust scattering, pushing through resistance, knuckles tense. Warm tungsten work light, deep shadows, sweat on skin. The wood is fighting back. Determined, focused energy.
```

- `--model veo3_1 --aspect 9:16 --duration 6 --quality basic`
- Tested: ✅ render-003 (rating pending), 16.5 credits

### Example 2 — Workshop hero shot (after beat)

```text
Cinematic 35mm, naturalistic film grain, shallow depth of field, photoreal documentary feel. Vertical 9:16 framing.
Wide hero shot of a stunning custom kitchen with floor-to-ceiling oak cabinets, marble counters, golden hour light streaming through tall windows, dust motes drifting. The space feels expensive, calm, masterful. Static or extremely slow dolly-in. Room at the bottom of frame for end-card text.
```

- `--model veo3_1 --aspect 9:16 --duration 6 --quality basic`
- Tested: ✅ render-005 (rating pending), 16.5 credits

### Example 3 — Catalyst moment (door opening)

```text
Cinematic 35mm, naturalistic film grain, shallow depth of field, photoreal documentary feel. Vertical 9:16 framing.
A hand pushes open a heavy wooden door, sunlight pouring through warm amber, dust particles drifting in golden light, the silhouette of a workshop visible beyond. The light shifts from cold blue to warm amber as the door opens. Slow, decisive motion.
```

- `--model veo3_1 --aspect 9:16 --duration 6 --quality basic`
- Tested: ✅ render-002 (rating pending), 16.5 credits

## Common failure modes

- **Don't stack adjectives**: "cinematic AND dramatic AND epic AND moody" → Veo over-saturates lighting, result reads as fake. Pick ONE adjective per prompt.
- **Don't use "cinematic shot" generically**: name the framing (macro / wide hero / 3/4). Generic = generic output.
- **Don't add VFX language** ("lens flare", "anamorphic streaks", "letterbox bars") to prompts — they get added literally as glitch artifacts on Veo basic. Reserve for `--quality high`.
- **Don't request "high motion" + "shallow depth of field"** in the same prompt — fast motion blurs the subject out of the focal plane. Pick slow OR shallow, not both.

## Tested variants (rated ★4+)

| render | model | duration | rating | what worked |
| --- | --- | --- | --- | --- |
| (rate the cabinet-tx batch above to populate this table) | | | | |

## References

- Upstream genre libraries (read-only, in `_references/`): `beshuaxian/higgsfield-seedance2-jineng/skills/01-cinematic`, `OSideMedia/higgsfield-ai-prompt-skill`
- Cabinet pilot story metadata: [`gallery/2026-05-09/story-001-cabinet-transformation.json`](../../gallery/2026-05-09/story-001-cabinet-transformation.json)
- Frameworks using this genre: [`frameworks/transformation.yaml`](../../frameworks/transformation.yaml)
