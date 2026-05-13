# Hook Archetype Bank

Two complementary taxonomies. Tag every render with **at least one** archetype from each set. Together they cover the *psychological angle* (evidence-based, marketing) and the *visual mechanic* (cinematography, what's on screen).

## Why two taxonomies

The evidence-based set comes from 2026 viral-content research (TikTok algo data, Meta Andromeda guide, UGC ad-test studies). They describe **what the brain does** — pattern interrupt, curiosity, fear, contrast, social proof. These are angle-level.

The visual set was developed against our cabinet-pilot dogfooding. They describe **what the camera shows** — surprise, POV, interrupt, stakes, reveal. These are shot-level.

A single hook is typically one of each:

> *"POV: hand reaching for workshop door, glow leaking through gap"* = `pov-curiosity` (visual) + `curiosity-gap` (psychological)

`learn.py` aggregates by both fields independently. After 30 rated renders you'll see which combinations win in your niche.

## Set 1 — Psychological archetype (evidence-based)

Tag in render JSON as `hook_archetype` (one of these 5).

### A. pattern-interrupt (psychological)

Break the platform's expected rhythm in the first 0.5s. The brain's habituation engine flags discontinuity as worth attention.

**Counterintuitive 2026 finding**: silence in the first 0.5s on a music-dominated platform achieves ~40% higher completion than music-on openers (TikTok algo telemetry).

Examples:

1. *"Pure black frame for 0.5s, then sudden warm-amber light reveal of subject."*
2. *"Subject in dead center, completely out of focus, surrounded by sharp foreground noise — wait for rack-focus."*
3. *"Silent open: locked-off macro of single drop falling, no sound until impact."*
4. *"Hard cut from chaotic city footage to frozen hands in a quiet workshop."*
5. *"Subject in lower-third, 70% empty negative space, no motion in first 1s."*
6. *"Title-card-like negative space, single small subject in upper-third, type cropped before camera reveals it."*
7. *"Reverse motion at 0.3s — finger un-spreading paint back into the tube."*
8. *"Subject upside-down for the entire opener, camera rotates after 1.5s."*
9. *"Wide shot frozen for 0.5s, then sudden zoom-in to detail."*
10. *"Single flame in pure black frame, bottom-third, no other visual element, no motion in first second."*

### B. curiosity-gap (psychological)

State a knowledge gap the brain *needs* to close. Specific number + concrete subject + missing-piece structure.

Examples:

1. *"This one cabinet detail tripled my close rate — most builders never notice it."*
2. *"I tested 47 finishes. Only one survives a wet wipe."*
3. *"Three signs your contractor is overcharging you (the third is invisible)."*
4. *"The reason your kitchen renovation is over budget isn't what you think."*
5. *"What master craftsmen do AFTER hours that doubles the wood's lifespan."*
6. *"This $4 trick is what separates $30K kitchens from $200K kitchens."*
7. *"Watch what happens when I plane oak the way my grandfather did."*
8. *"The mistake every new cabinet maker makes in their first year."*
9. *"Three questions to ask before you sign a remodel contract."*
10. *"This is what's actually inside the cabinets you think are 'solid wood'."*

### C. loss-aversion (psychological)

**Stronger than desire on TikTok 2026 algo.** Fear of losing/breaking outperforms the promise of gaining. "Stop ruining your X" beats "Tips for better X."

Examples:

1. *"Stop installing your cabinets like this — you're voiding the warranty without knowing it."*
2. *"If your kitchen has these three things, you're losing $500/year in resale value."*
3. *"Don't buy custom cabinets until you've checked this one number."*
4. *"This common cleaning product is destroying your $20K oak finish right now."*
5. *"You're paying for 'soft-close' that doesn't actually close softly. Watch."*
6. *"The reason your renovation will go 30% over budget — and how to spot it before signing."*
7. *"If your contractor says these words, walk away."*
8. *"Stop trusting the 'lifetime warranty' — here's what they actually cover."*
9. *"Don't refinish your cabinets before reading this."*
10. *"This installer left a $40K mistake hidden behind a $4 piece of trim."*

### D. contrast (psychological)

Setup of conventional wisdom → contradiction. "Everyone says X. Here's why X is wrong." Inherently shareable.

Examples:

1. *"Everyone says solid wood is best. After 15 years, here's what I actually use."*
2. *"They told you to refinish. The right move is the opposite."*
3. *"Designers love this trend. Builders hate it. Here's why builders are right."*
4. *"This 'pro tip' from TikTok will ruin your countertops."*
5. *"The 'cheap' option my $200K clients keep choosing — and why I agree."*
6. *"Magazines say go bigger. Real kitchens get smaller. Here's the math."*
7. *"Your contractor is lying about which finish is more durable. Test results."*
8. *"Everyone obsesses over hardware. This $0 detail matters 10x more."*
9. *"The 'high-end' look that's actually a $12 trick from Lowe's."*
10. *"Your designer's least favorite kitchen layout is statistically the best one."*

### E. social-proof (psychological)

Concrete number + audience size in the first 2s. Authority-via-numbers shortcuts trust.

Examples:

1. *"2,847 contractors are switching to this finish. Here's why."*
2. *"After 47 kitchens, I never use these brands."*
3. *"Twelve of my last fifteen clients chose this — they're all millionaires."*
4. *"The renovation hack 30,000 builders agree on — and homeowners almost never hear about."*
5. *"I've installed 1,200 sets of cabinets. This is the only mistake worth making."*
6. *"My instagram has 18k builders. This is the question I get every week."*
7. *"The single most-saved post from our 24,000-follower account."*
8. *"3 out of 5 master cabinetmakers in our shop chose this finish for their own homes."*
9. *"Survey of 412 contractors: 87% will not work in a kitchen this size."*
10. *"I asked 50 master cabinet makers their best advice. They all said the same one thing."*

## Set 2 — Visual archetype (cinematography)

Tag in render JSON as `visual_archetype` (one of these 5). Optional but recommended for niche analysis.

### a. visual-surprise (visual)

Show something that looks impossible / wrong / unexpected in the first frame.

Examples — see [`prompts/genres/hook-scroll-stopper.md`](../genres/hook-scroll-stopper.md) bank "Visual-surprise" section.

### b. pov-curiosity (visual)

First-person framing of a moment about to happen. Hand entering frame, foot stepping into shot, gaze approaching subject.

Examples — see [`hook-scroll-stopper.md`](../genres/hook-scroll-stopper.md) bank "POV-curiosity" section.

### c. pattern-interrupt (visual)

Frame composition or color that breaks platform aesthetic. Confusingly empty negative space, dead-center symmetry, monochromatic palette in a saturated feed.

Examples — see [`hook-scroll-stopper.md`](../genres/hook-scroll-stopper.md) bank "Pattern-interrupt" section.

### d. stakes (visual)

Visualize a clear before/threat/loss in 1.5s. Cracked glass mid-air, sweating brow, key half-turned.

Examples — see [`hook-scroll-stopper.md`](../genres/hook-scroll-stopper.md) bank "Stakes" section.

### e. reveal (visual)

Open mid-action with the subject obscured. Back of head, silhouette, hands cropped from above.

Examples — see [`hook-scroll-stopper.md`](../genres/hook-scroll-stopper.md) bank "Reveal" section.

## How to use

1. **When generating**: pick one psych archetype + one visual archetype before writing the prompt. Note them in the render command via `--notes 'hook_archetype=loss-aversion;visual_archetype=stakes'` (or fill the JSON manually after).
2. **When rating**: confirm the archetype tag matches what the rendered output actually feels like. Override if the rendered video drifted.
3. **When learning**: `learn.py` aggregates by `hook_archetype`. After ~30 rated renders, you'll see which psychological angles win in your niche. Cross-tabulate with `visual_archetype` once you have ~50.

## Anti-patterns

- **Don't combine 3+ archetypes in one hook.** Cognitive load. The brain processes one frame quickly; multiple competing signals smear into "AI slop."
- **Don't use `social-proof` without a real number.** Made-up stats read as fake within 2 seconds. If you don't have a real "2,847 customers" — pick a different archetype.
- **Don't pair `pattern-interrupt` with energetic music.** The whole point is rhythm-break. Music ruins it.
- **Don't use `loss-aversion` for B2C broad-market.** Fear-of-loss works for niche/expert audiences ("contractors", "homeowners renovating"). For mass-market lifestyle content, `curiosity-gap` and `contrast` outperform.

## Active fields in `learn.py` (schema_version 2)

Every new render now writes these fields to its JSON, defaulting to `null` until you fill them at rating time:

- `hook_archetype` — psychological set (this doc): pattern-interrupt | curiosity-gap | loss-aversion | contrast | social-proof
- `visual_archetype` — visual set: visual-surprise | pov-curiosity | pattern-interrupt | stakes | reveal
- `self_thumbstop` — `0.0-1.0`. "Would I scroll past this in 3 seconds?" Target ≥0.30. Estimate honestly during a muted-feed test.
- `predicted_hold_15s` — `0.0-1.0`. Predicted retention at the 15s checkpoint. Target ≥0.60 for viral pickup, ≥0.85 for aggressive push.
- `vbench_axes` — 5-axis VBench-2.0 subset, each `1-5`:
  - `subject_consistency` — does the subject look the same across frames?
  - `motion_smoothness` — natural physics or weird artifacts?
  - `imaging_quality` — sharpness, color, lighting fidelity
  - `physics_plausibility` — can this happen in the real world?
  - `creativity` — visual originality vs trope

`learn.py` aggregates by:

- Per archetype: avg rating, win rate (★≥4), cost-per-winner
- By thumbstop bucket: 5-tier (≥45% / 30-45% / 20-30% / 10-20% / <10%)
- By 15s-hold bucket: 5-tier (≥85% / 70-85% / 60-70% / 40-60% / <40%)
- VBench: per-axis avg + Pearson correlation with overall rating (revealed once ≥3 axis-rated renders exist)
- Cross-model head-to-head wins from `compare.py` batches
- Graduation candidates (★4+ at quality=basic → re-render at quality=high)

Self-scoring is honest-system. The point isn't to deceive yourself; it's to **make your gut a measurable input**. After 30 rated renders, your `self_thumbstop` correlation with rating tells you whether your gut is calibrated to the algo. If correlation < 0.4, your gut is wrong about thumbstop — recalibrate by watching top-100 in your niche.

Once a publish pipeline lands (TikTok / IG / YT Shorts auto-post with analytics readback), these manual fields get **replaced** by the actual platform metrics — but until then, self-scoring is the load-bearing signal.

## Sources

- TikTok 3-Second Rule + retention checkpoints (TikAdSuite + TikTok Algo data)
- Meta Andromeda algorithmic shift toward structured-but-human (Hustler Marketing 2026)
- Loss-aversion vs desire in UGC ads (Billo UGC research)
- 84.3% of viral TikTok hooks fall into 5 archetypes (cited in `notes/research-best-of-2026.md` — single-source claim, treat the framework as load-bearing, the percentage as directional)
- Hook fatigue 14-18 day lifespan (Billo)
