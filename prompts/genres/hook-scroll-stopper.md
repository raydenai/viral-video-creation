---
genre: hook-scroll-stopper
version: 0.1
default_model: veo3_1
default_duration: 4
default_aspect: "9:16"
default_quality: basic
---

# Hook — Scroll Stopper Prompt Library

The first 1.5 seconds determine whether the video gets watched. Use this genre when generating *just the hook* — the opener of a longer story or a standalone short. Pair with [`frameworks/hook-story.yaml`](../../frameworks/hook-story.yaml) for the full 5-beat structure.

**Not for**: full-narrative pieces (use `cinematic.md` + `frameworks/transformation.yaml` instead).

## Style anchor (locked)

> *Vertical 9:16 framing. Single dominant visual element on neutral or contrast background. Strong color accent. Slight low angle. Photoreal.*

## The five hook archetypes

Every working hook is one of these. Pick one before writing the prompt.

1. **Visual-surprise hook** — show something that looks impossible / wrong / unexpected. Triggers "wait, what?"
2. **POV-curiosity hook** — first-person framing of a moment about to happen. Triggers "what happens next?"
3. **Pattern-interrupt hook** — frame composition or color that breaks platform aesthetic. Triggers "this is different."
4. **Stakes hook** — visualize a clear before/threat/loss in 1.5s. Triggers "I need to see how this resolves."
5. **Reveal hook** — open mid-action with the subject obscured (back, hands, object). Triggers "show me."

## 2-second hook bank (visual descriptions only)

Captions are layered separately — these describe what's *visible* in the first 1.5 seconds.

### Visual-surprise

- *A perfectly stacked tower of 47 espresso cups, single drop falling from above, frozen mid-air.*
- *A house plant violently growing 2 feet in slow motion, soil cracking outward.*
- *Hands placing a glowing ember directly onto white linen — no smoke yet, just glow.*

### POV-curiosity

- *POV: hand reaching for the door handle of a kitchen visible only as warm amber glow through the gap.*
- *POV: feet walking onto wet sand, water rushing up between toes, golden-hour light.*
- *POV: hand pressing the start button on an industrial coffee grinder, beans visible just before motion starts.*

### Pattern-interrupt

- *Single flame in pure black frame, bottom-third, no other visual element, no motion in first second.*
- *Subject in dead center, completely out of focus, surrounded by sharp foreground noise — wait for rack-focus.*
- *Title-card-like negative space, single small subject in upper-third, type cropped before camera reveals it.*

### Stakes

- *Hand catching a falling crystal glass mid-air, glass already cracked, 0.5s before impact.*
- *Tight on a hand turning a key in a lock — half-rotation visible, tense fingers.*
- *Macro on a sweating brow, heart-rate-jitter handheld camera, fluorescent overhead.*

### Reveal

- *Subject silhouetted against bright doorway, only contour visible — about to step into light.*
- *Back-of-head shot at workshop bench, subject's hands working off-frame, woodworking tools visible.*
- *Hands cupping something glowing softly between them — the glow is the entire frame's light source.*

## Camera & motion vocabulary

- **Locked-off, no motion**: pattern-interrupt and visual-surprise hooks. Movement steals attention from the subject.
- **Slow push-in (~5%)**: POV-curiosity and reveal hooks. Implies "we're going somewhere."
- **Whip-pan-into-static**: rare, but works for stakes hooks. Energy → stillness.
- **Slight low angle**: subject feels powerful / important.
- **Slight high angle**: subject feels small / vulnerable.

## Composition vocabulary

- **Negative space dominant**: 70% of frame is empty / single tone. Subject in lower-third or upper-third.
- **Rule of thirds**: standard, safe, slightly less stoppable than negative-space framing.
- **Dead-center**: only with locked-off camera AND a perfectly symmetrical subject. Pattern-interrupt move.
- **Macro**: closer than viewers expect — eye-level on a small object reads as "look at this detail you'd miss."

## Example prompts

### Example 1 — Visual-surprise + locked-off

```text
Vertical 9:16 framing. Single dominant visual element on neutral background. Strong color accent. Photoreal.
A perfectly stacked tower of 47 espresso cups, single drop of dark espresso falling from above, frozen mid-air just above the topmost cup. Pure white seamless background, single warm key light from upper-left. Locked-off camera, zero motion in first second. The drop is the only color in the frame.
```

- `--model veo3_1 --aspect 9:16 --duration 4 --quality basic`
- Tested: ☐ pending

### Example 2 — POV-curiosity + slow push-in

```text
Vertical 9:16 framing. POV first-person. Photoreal.
POV: hand reaching for the door handle of a workshop visible only as warm amber glow leaking through the gap. Cold blue-white light behind us, warm amber ahead. Slight slow push-in toward the door. Hand enters from bottom of frame at 0.5s.
```

- `--model veo3_1 --aspect 9:16 --duration 4 --quality basic`
- Tested: ☐ pending

### Example 3 — Reveal + low angle

```text
Vertical 9:16 framing. Photoreal documentary feel.
Back-of-head shot at workshop bench, subject's hands working off-frame on a piece of oak, woodworking tools visible on table. Slight low angle. Warm tungsten work light from overhead. Locked-off, subject's shoulders only motion.
```

- `--model veo3_1 --aspect 9:16 --duration 4 --quality basic`
- Tested: ☐ pending

## Common failure modes

- **Multiple subjects in the hook**: confuses the eye. ONE subject, even if context is rich.
- **Camera motion + subject motion + lighting change** all in 1.5s: the brain can't process it. Pick ONE thing that moves.
- **Generic "epic establishing shot"**: reads as stock footage. Specify the subject + framing concretely.
- **Caption text described in the prompt**: caption is a separate layer (ffmpeg drawtext); don't write "with text saying X" in the prompt — Veo will literally render misspelled text on the visual.
- **"Eye-catching" / "viral" / "scroll-stopping"** as prompt adjectives: Veo doesn't understand meta-level intent. Describe what's *visible*, not what effect you want.

## Tested variants (rated ★4+)

| render | hook archetype | rating | what worked |
| --- | --- | --- | --- |
| (none yet) | | | |

## References

- 5-beat full-story framework: [`frameworks/hook-story.yaml`](../../frameworks/hook-story.yaml)
- Upstream genre libraries: see `_references/` after `scripts/sync-genre-references.sh`
