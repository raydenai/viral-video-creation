# Research: Best of GitHub + Internet for Viral Video Labs (May 2026)

**Goal**: Map every actionable signal from GitHub stars + the 2026 web playbook into our lab. Anything not actionable for us is omitted.

---

## 1. The hard numbers we should be self-scoring against

These are the **2026 algorithmic targets**. Bake them into `learn.py` and `gallery_index.py` as columns the rater fills in.

| Metric | Target | Source |
|---|---|---|
| **Thumbstop Rate** (3s views / impressions) | **>30%** | Meta Andromeda + TikTok ads guide |
| **Hook retention at 3s** | **>70%** for viral pickup; >85% = aggressive push | TikTok algo data |
| **Hold rate at 15s** | **>60%** | TikTok multi-checkpoint targets |
| **Completion rate at 30s** | **>50%** | TikTok multi-checkpoint targets |
| **Hook variance** | **300%+** between strong/weak hooks | UGC ad-test research |
| **Optimal length** | **21-34s** (organic), 60s+ for monetization | TikTok 2026 |
| **Hook fatigue lifespan** | **14-18 days** before swap | Billo UGC research |
| **Variations per testing cycle** | **15-20 minimum** | Meta creative testing |

**Implication for the lab**: our gallery JSON needs new fields:

```json
{
  "self_thumbstop": 0.45,        // "would I scroll past this in 3s?" — manual estimate
  "predicted_hold_15s": 0.7,
  "hook_archetype": "pattern-interrupt | curiosity-gap | loss-aversion | contrast | social-proof",
  "vbench_axes": {
    "subject_consistency": 4,
    "motion_smoothness": 5,
    "imaging_quality": 4,
    "physics_plausibility": 3,
    "creativity": 5
  }
}
```

`learn.py` then surfaces "renders predicted to thumbstop > 30%" as graduation candidates.

---

## 2. The 5 hook frameworks that actually move the algo (2026)

84.3% of viral TikTok videos use one of these in the first 3 seconds. Lock these into `prompts/hooks/` as our canonical taxonomy.

### A. Pattern Interrupt (visual)
Break expected rhythm in the first 0.5s. **Counterintuitive 2026 finding**: silence in a music-dominated platform achieves **40% higher completion** than music-on openers.

### B. Curiosity Gap
"This one change doubled my..." — creates a knowledge gap the brain needs to close.

### C. Loss Aversion
**Stronger than desire.** "Stop ruining your X with this mistake" beats "3 tips for better X." Fear of missing/breaking > promise of gaining.

### D. Contrast / Contradiction
"Everyone says X. Here's why X is wrong." — inherently shareable, drops CAC.

### E. Social Proof Flash
Concrete number + audience size in the first 2s. "2,847 creators are using this..."

**Add to `prompts/hooks/archetype-bank.md`** (don't have this yet) — 5 sections, 10 examples each, rated by archetype. Then `learn.py --by archetype` becomes meaningful.

---

## 3. The 3-Layer UGC testing framework (Meta + VideoAI.me)

This is the methodology the parallel agent's `batch.py` already implements at Layer 1. Layers 2 and 3 are still gaps.

```
Layer 1: PSYCHOLOGICAL TRIGGERS via hooks  ← batch.py covers this
   ↓ (winners promote up)
Layer 2: MESSAGE + ANGLE testing            ← NOT YET BUILT
   ↓ (which value prop converts, not just gets watched)
Layer 3: VARIATION OF WINNERS               ← NOT YET BUILT
   ↓ (fight fatigue, expand reach)
```

**Implication**: build a `lab/promote.py` that takes a ★4+ render and:
- L1→L2: re-renders the winning hook against 3-5 different value-prop messages (same visual style)
- L2→L3: takes a Layer-2 winner and produces 5+ stylistic variations to extend its 14-18 day lifespan

This **does NOT exist in any public Higgsfield repo**. It's our second moat.

---

## 4. Top GitHub repos by category (≥1k⭐ unless noted)

### Long-form-to-shorts (highlight detection + auto-crop)

| Repo | ⭐ | Why it matters |
|---|---|---|
| [SamurAIGPT/AI-Youtube-Shorts-Generator](https://github.com/SamurAIGPT/AI-Youtube-Shorts-Generator) | **3.5k** | Open-source Opus Clip alternative. LLM highlight detection + Whisper + auto vertical crop + face tracking. **Borrow the smart-crop algorithm.** |
| [alecm20/story-flicks](https://github.com/alecm20/story-flicks) | **2.3k** | One-click prompt → HD story video. AI assembles visuals + timing + narration. **Borrow the story assembly orchestration pattern.** |
| `mcbiggins/forge-shorts` | small | Whisper + Claude + NVENC pipeline. Shows the right model split. |

### Faceless production pipelines (already covered earlier)

- `harry0703/MoneyPrinterTurbo` (56.9k⭐) — TTS + stock + caption + render. Reference architecture.
- `FujiwaraChoki/MoneyPrinterV2` (30.4k⭐) — full faceless content factory.
- `ddean2009/MoneyPrinterPlus` (6.3k⭐) — multi-platform auto-publish.

### OSS video generation models (alternatives to Higgsfield, in case we add a fallback later)

| Model | Why |
|---|---|
| **Wan 2.2** (top recommendation 2026) | MoE image-to-video, no watermarks, runs on consumer GPU |
| **LTX-Video** (Lightricks, 9.3k⭐) | Speed-optimized, 30fps at 1216×704, real-time on RTX A6000 |
| **CogVideoX-5B** | Lightweight 6-second clips at 720×480, good for short drafts |
| **SkyReels V2** | Cinematic human-centric, 14-43GB VRAM |
| **Mochi 1** (Genmo) | Open text-to-video, customizable |
| **MAGI-1** | Long-form coherence, autoregressive chunked generation |
| **Open-Sora 2.0** | 11B params, benchmark-competitive with HunyuanVideo |

**Recommendation**: don't switch. Higgsfield with creator-plan credits is faster than self-hosting any of these. But document them in `notes/oss-fallback.md` — useful if we hit a rate limit or burn through credits unexpectedly.

### Higgsfield-specific (already mapped earlier)

- [beshuaxian/higgsfield-seedance2-jineng](https://github.com/beshuaxian/higgsfield-seedance2-jineng) (478⭐) — 15 genre skills with 2-second hook framework
- [AKCodez/higgsfield-claude-skills](https://github.com/AKCodez/higgsfield-claude-skills) (98⭐) — Playwright UGC pipeline
- [OSideMedia/higgsfield-ai-prompt-skill](https://github.com/OSideMedia/higgsfield-ai-prompt-skill) (60⭐) — MCSLA formula + 20 sub-skills
- [higgsfield-ai/cli](https://github.com/higgsfield-ai/cli) (109⭐) — official CLI
- [higgsfield-ai/higgsfield-client](https://github.com/higgsfield-ai/higgsfield-client) (42⭐) — Python SDK (worth studying for the integrated UpMax path)
- [robonuggets/higgsfield-skill](https://github.com/robonuggets/higgsfield-skill) (11⭐) — MCP, 30+ models

### Quality benchmarks (we should adopt one)

- **VBench / VBench-2.0** — 16 axes (subject consistency, motion smoothness, temporal flickering, dynamic degree, aesthetic, imaging, object class, multi-objects, human action, color, spatial, scene, style, alignment) plus VBench-2.0's 5 new (Human Fidelity, Controllability, Creativity, Physics, Commonsense). **Add a 5-axis subset to render-NNN.json as a self-rated rubric.**
- **GMI Cloud ModelMatch** — 6 commercial dimensions (aesthetic, background consistency, dynamic degree, imaging quality, motion smoothness, subject consistency).
- **Industry Stability Scorecards** — Temporal Consistency Index, Geometric Persistence Score, Background Lock Rating, Motion Fluidity Percentile.

**Practical**: pick 5 axes from VBench, add them to the JSON metadata, rate 1-5 after watching. Then `learn.py --by axis` shows which axis fails most often per model.

---

## 5. Andromeda-aware UGC (Meta's 2026 algo shift)

**The "raw iPhone authentic" era is over.** Meta's Andromeda update detects and demotes:
- Weak hooks
- Chaotic storytelling
- "Just film something authentic" without retention structure

**What replaces it**:
- Structured creative that *still feels human*
- Hook → proof → CTA explicit beats
- Polished captions
- Consistent style anchor (we already have this — locked across all 5 cabinet shots)

**Our advantage**: the parallel agent's frameworks (`transformation.yaml`, `hook-story.yaml`, `monologue.yaml`) are **exactly** the structured-but-human format Andromeda rewards. We're aligned without realizing it.

**Add**: `frameworks/proof-stack.yaml` — a 5-beat scaffold for proof-heavy ads. Beat 1 hook, beat 2 problem, beat 3 transformation evidence, beat 4 specific result number, beat 5 CTA.

---

## 6. Soul ID best practices (Higgsfield official + community 2026)

**Our `characters/marcus/CHARACTER.md` says 5-8 photos. The official guide says 10-50, ideally 15-25 varied.**

Update the CHARACTER.md template to reflect:

| Setting | Recommendation |
|---|---|
| Min photos | 15 (not 5) |
| Sweet spot | 15-25 varied angles |
| Max | 70 |
| Diversity > quantity | 25 varied >> 50 identical front-facing |
| Order | Front + profiles first, then 3/4 angles, then full-body |
| Avoid | Sunglasses, hats, heavy makeup that varies, partially cropped faces |
| Lighting | Consistent across photos (don't mix studio + selfie + outdoor) |

**Workflow integration**: `lab/soul_id.py` (not yet built) should:
1. Validate input image count ≥ 15
2. Verify aspect-ratio consistency
3. Quote the training cost (~50 credits for soul-2)
4. Confirm before training
5. Wait + poll status
6. Save the returned `soul_id` to `characters/<name>/soul_id.txt`
7. Update `characters/<name>/CHARACTER.md` with `Status: ✅ trained on YYYY-MM-DD`

This is missing today. Marcus is still a placeholder.

---

## 7. The 7 highest-leverage adds for the lab (post-research)

Ranked by leverage, given what's already built:

| # | Add | Why | Effort |
|---|---|---|---|
| 1 | `archetype-bank.md` (5 hook archetypes × 10 examples) | Locks our hook taxonomy. `learn.py --by archetype` becomes meaningful immediately. | 30 min |
| 2 | New JSON fields: `self_thumbstop`, `hook_archetype`, `vbench_axes{}` (5 axes 1-5) | Quantifies what we currently rate by gut. Compounds with every render. | 30 min |
| 3 | `frameworks/proof-stack.yaml` (Andromeda-aware) | The format that wins post-2026 algo shift. Maps cleanly to our existing scaffold style. | 30 min |
| 4 | `lab/soul_id.py` (full training workflow) | Marcus is stuck without it. Unlocks character-consistent stories. | 1 hr |
| 5 | `lab/promote.py` (Layer 1→2→3 UGC promotion) | Nobody has this. Turns winners into 5+ Layer-3 fatigue-fighters automatically. | 1.5 hr |
| 6 | `notes/oss-fallback.md` (Wan 2.2 / LTX-Video setup notes) | Insurance. Document the path before we need it. | 30 min |
| 7 | `lab/replicate.py` (Mode B from the original skill) | Still nobody has it. Paste a viral URL → frame analysis → replication prompt. | 2-3 hr |

Total: ~7 hours. Or pick (1)+(2)+(3) for ~1.5 hours of pure additive value.

---

## 8. What ALREADY exists that we should learn from

### From `SamurAIGPT/AI-Youtube-Shorts-Generator` (3.5k⭐)

Their **face-tracking smart-crop** algorithm. When we add Mode B (replication) or want to derive 1:1 / 16:9 from a 9:16 master, we'll need this. Read [their cropping logic](https://github.com/SamurAIGPT/AI-Youtube-Shorts-Generator).

### From `alecm20/story-flicks` (2.3k⭐)

The **story-assembly orchestration pattern** — taking a story prompt, generating multiple shots, stitching with timing. We already have this in concept; their codebase shows production patterns to verify.

### From `OSideMedia/higgsfield-ai-prompt-skill` (60⭐)

The **MCSLA formula** (Model · Camera · Subject · Look · Action). Add this as a section in our `prompts/genres/_TEMPLATE.md`. Every prompt fills in MCSLA before we render.

### From their `seedance_lint.py` (60⭐ repo)

**Preflight prompt linter** — checks for common content-filter triggers, anti-slop phrases, missing physics language. **Borrow this**. Saves credits by catching prompts that will fail or rate ★1-2 before we spend.

### From `OSideMedia`'s `db/quality-memory.json`

A separate **failure memory DB** that learns "these phrases consistently fail." Different from our `db/winners.json` (which learns success). Add `db/failures.json` written by `learn.py` for renders rated ★1-2.

---

## 9. The compounding loop we should be running

```
Session N renders 10-20 variants
    ↓
Self-rate each on: rating, archetype, 5 vbench axes, predicted thumbstop
    ↓
gallery_index.py — visual review
    ↓
learn.py — surfaces:
    • by-archetype average rating
    • by-model rating × cost-per-★4+
    • graduation candidates (★5 + predicted thumbstop > 35%)
    • failure clusters (★1-2 patterns to add to db/failures.json)
    ↓
notes/learnings.md — write 3-5 sentences about WHY winners worked
    ↓
prompts/genres/<niche>.md — add the validated pattern as a "S-tier locked"
    ↓
Next session pulls from validated patterns → higher hit rate
    ↓
Compound for 2-3 weeks → integrate into UpMax with proven prompt library
```

**This is the moat.** Three weeks of disciplined dogfooding produces a prompt library nobody else has, because nobody else captures the data.

---

## 10. Sources

### GitHub
- [SamurAIGPT/AI-Youtube-Shorts-Generator](https://github.com/SamurAIGPT/AI-Youtube-Shorts-Generator) (3.5k⭐) — long-form to shorts
- [alecm20/story-flicks](https://github.com/alecm20/story-flicks) (2.3k⭐) — story video orchestration
- [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (56.9k⭐) — full pipeline reference
- [beshuaxian/higgsfield-seedance2-jineng](https://github.com/beshuaxian/higgsfield-seedance2-jineng) (478⭐) — genre skills
- [AKCodez/higgsfield-claude-skills](https://github.com/AKCodez/higgsfield-claude-skills) (98⭐) — UGC pipeline
- [OSideMedia/higgsfield-ai-prompt-skill](https://github.com/OSideMedia/higgsfield-ai-prompt-skill) (60⭐) — MCSLA + preflight linter
- [higgsfield-ai/cli](https://github.com/higgsfield-ai/cli) (109⭐) — official CLI
- [higgsfield-ai/higgsfield-client](https://github.com/higgsfield-ai/higgsfield-client) (42⭐) — Python SDK
- [VBench](https://vchitect.github.io/VBench-project/) — video gen benchmark suite

### Web (2026 algorithmic playbook)
- [TikTok 3-Second Rule (TikAdSuite)](https://tikadsuite.com/blog/tiktok-3-second-rule/) — Andromeda thresholds
- [TikTok Viral Retention 70% Rule (Socialync)](https://www.socialync.io/blog/tiktok-viral-retention-rate-2026) — checkpoint targets
- [50+ Viral Hook Templates (MarketingBlocks)](https://www.marketingblocks.ai/50-viral-hook-templates-for-ads-reels-tiktok-or-captions-2026-frameworks-examples-ai-prompts-included/) — framework taxonomy
- [TikTok Hook Frameworks 2026 Playbook (ViralRot)](https://viralrot.com/blog/tiktok-viral-video-hook-frameworks-2026)
- [Psychology of First 3 Seconds (Hangryfeed)](https://www.hangryfeed.com/insights/posts/the-psychology-of-the-first-3-seconds-mastering-tiktok-hooks-for-maximum-retention)
- [3-Layer UGC Framework (VideoAI.me)](https://videoai.me/blog/meta-ads-creative-ugc-framework-roas-2026)
- [Ad Creative Testing 2026 (Koro)](https://getkoro.app/blog/koro-tips-for-ad-creative-testing)
- [Meta Andromeda UGC shift (Hustler Marketing)](https://www.hustlermarketing.com/blog/how-metas-andromeda-update-changed-what-good-ugc-ads-look-like/)
- [Faceless YouTube Automation 2026 (Flowshorts)](https://flowshorts.app/blog/best-ai-tools-faceless-youtube-channel)
- [Higgsfield Soul ID Tutorial (Digital Zoom Studio)](https://digitalzoomstudio.net/2026/03/train-a-consistent-character-in-higgsfield-soul/)
- [Higgsfield Soul ID Official Blog](https://higgsfield.ai/blog/sould-id-best-character-consistency)
- [VBench-2.0 Paper](https://www.mdpi.com/1424-8220/25/15/4668) — quality eval framework
- [GMI Cloud ModelMatch](https://www.gmicloud.ai/en/blog/modelmatch-technical-overview) — commercial-grade quality eval
- [AI Video Stability Scorecards 2026 (Digen)](https://resource.digen.ai/ai-video-scene-stability-scorecards-2026/)
- [Open Source AI Video 2026 (Pixazo)](https://www.pixazo.ai/blog/best-open-source-ai-video-generation-models)
- [Hyperstack — Top 7 OSS Video Models](https://www.hyperstack.cloud/blog/case-study/best-open-source-video-generation-models)
