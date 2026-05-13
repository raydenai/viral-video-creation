---
genre: product-ad
version: 0.1
default_model: marketing_studio_video
default_duration: 8
default_aspect: "9:16"
default_quality: basic
---

# Product Ad — Prompt Library

Marketing-spot video for a specific product or service. Use when the goal is "make this thing look desirable" — UGC-feel, lifestyle integration, or hero-product shot. **Not for**: narrative storytelling (use `cinematic.md`), pure scroll-stoppers (use `hook-scroll-stopper.md`), or B-roll.

This genre is the entry point for UpMax client work — once a prompt template lands ★4+ here, it graduates into the agency platform's `video_creator_agent` library.

## Style anchor (locked)

> *Soft daylight, clean composition, photoreal product render with realistic surface detail. Vertical 9:16 framing. Subject centered or rule-of-thirds, never more than two visible objects.*

## Three product-ad archetypes

1. **Hero shot** — product alone, dominant in frame, controlled lighting. For brand pages, premium positioning.
2. **Lifestyle integration** — product in human hands or in-use context. For social ads, "I want this" moments.
3. **Process reveal** — close-up of the product working / being made / being used. For demos, education, trust.

## 2-second hook bank (product-specific)

### Hero-shot hooks

- *Single product centered on white seamless, soft top light, gentle slow rotation revealing all faces.*
- *Product in extreme low-angle "upskirt" shot, dramatic backlight, subject feels monumental.*
- *Product floating mid-frame against muted gradient background, no shadow — the dream-render.*
- *Product cluster of three identical units in tight triangle composition, single product in front lit warmer than the others.*

### Lifestyle-integration hooks

- *Hand placing the product on a kitchen countertop, soft window light, hand exits frame at 0.8s.*
- *Product visible in lower-third of frame on someone's desk, blurred subject working in background, product in sharpest focus.*
- *Product being unboxed, hands cropped at wrist, single overhead window light, focus on the unboxing motion not the face.*
- *Product in someone's hand, held up against a soft-lit interior, gentle natural movement.*

### Process-reveal hooks

- *Macro of the product mid-use — the action moment, not the result. e.g. blade entering wood, cream landing on skin, water hitting filter.*
- *Time-lapse compression of the product doing its thing — start and end visible in a single 4s clip.*
- *Cross-section / cutaway view: product visible from inside, showing the mechanism normally hidden.*

## Camera & motion vocabulary

- **Slow rotating turntable**: hero shots. Reads as "premium product-page hero."
- **Locked-off + subject motion**: lifestyle. Camera doesn't compete with the product.
- **Slow dolly-in**: process reveal. Mimics audience leaning in.
- **Top-down flat-lay**: editorial / minimal. Best for accessories, packaging.
- **Three-quarter angle**: most flattering for solid objects (cabinets, appliances, furniture). Avoid pure profile.

## Lighting vocabulary

- **Soft window light**: lifestyle, kitchen, bathroom contexts. Default safe.
- **Single key + soft fill, 3:1 ratio**: hero shots. Adds modeling without drama.
- **Backlit + bounced fill**: glassware, liquids, transparent products. Reveals form.
- **Edge-lit dark scene**: premium / nighttime mood. Risky on Veo basic — reserve for high.
- **Color temp**: warm (3200K) for cozy/kitchen/wood; daylight (5600K) for tech/medical/clean.

## Example prompts (cabinet/kitchen niche)

### Example 1 — Cabinet hero shot

```text
Soft daylight, clean composition, photoreal product render with realistic surface detail. Vertical 9:16 framing. Subject centered.
Hero shot of a custom oak cabinet with brass pulls, three-quarter angle, product alone in frame against muted neutral background. Soft window light from camera-left, 3:1 ratio, gentle modeling on the wood grain. Slow 6° camera dolly-in over 6s. No people, no other objects.
```

- `--model marketing_studio_video --aspect 9:16 --duration 6 --quality basic --mode product_showcase`
- Tested: ☐ pending

### Example 2 — Cabinet lifestyle integration

```text
Soft daylight, clean composition, photoreal product render with realistic surface detail. Vertical 9:16 framing.
Hand running fingertips along the surface of a finished oak cabinet door, soft natural window light, fingertips trail through the grain, cabinet in lower-two-thirds of frame, hand entering from upper right at 0.5s. Locked-off camera, only the hand moves. Subject's body is out of frame.
```

- `--model veo3_1 --aspect 9:16 --duration 6 --quality basic`
- Tested: ✅ render-004 (cabinet pilot beat 4, rating pending)

### Example 3 — Process reveal (sanding)

```text
Soft daylight, clean composition, photoreal product render with realistic surface detail. Vertical 9:16 framing.
Macro close-up of a hand sanding a piece of oak with fine-grit paper, sawdust scattering in slow motion, warm tungsten work light, fingers visible, the wood grain progressively revealing as it's sanded. Locked-off macro lens. The motion of the sanding is the story.
```

- `--model veo3_1 --aspect 9:16 --duration 6 --quality basic`
- Tested: ☐ pending

## Common failure modes

- **Don't show people's faces in product ads** unless the model has been Soul-ID-trained. Random AI faces read as fake and break trust.
- **Don't add brand text / logos to the prompt** — Veo will literally write garbled approximations on the product. Burn brand text in via ffmpeg drawtext post-render.
- **Don't combine "luxury" + "energetic" + "minimalist"** — pick one mood per ad. Mixing produces a confused aesthetic.
- **Don't use "product photography" as a prompt term** — too generic. Name the lighting setup and framing explicitly.
- **Don't show the product in motion AND the camera in motion** at the same time — pick one. Static product + camera move OR moving product + locked camera.

## Marketing Studio Video specifics

`marketing_studio_video` is Higgsfield's purpose-built ad model. It accepts more structured params:

- `--mode`: `ugc` / `ugc_unboxing` / `product_showcase` / `product_review` / `tv_spot` / `wild_card` / `virtual_try_on`
- `--avatars`, `--product_ids`, `--hook_id`, `--ad_reference_id` — you can wire pre-trained references
- `--generate_audio true` — model generates ambient + dialogue
- `--resolution 1080p` — bump only after the prompt is validated at 720p

Default for first-pass drafts: `--mode ugc --resolution 720p --generate_audio false`. Add audio + 1080p only when the prompt is locked.

## Tested variants (rated ★4+)

| render | archetype | rating | what worked |
| --- | --- | --- | --- |
| (none yet) | | | |

## Graduation to UpMax agent

When a prompt template hits ★4+ consistently across 3+ renders, copy the locked template into `src/graph/agents/layer2_marketing/video_creator_agent.py` as a tool description / example. Once 5 prompts have graduated, the agent has a real competence baseline.

## References

- Frameworks: none specific (product ads are usually single-shot, not story-arc)
- Upstream: `_references/beshuaxian-seedance2/skills/07-ecommerce-ad/`, `_references/akcodez-skills/` (UGC pipeline patterns)
- UpMax video agent: [`src/graph/agents/layer2_marketing/video_creator_agent.py`](../../../src/graph/agents/layer2_marketing/video_creator_agent.py)
