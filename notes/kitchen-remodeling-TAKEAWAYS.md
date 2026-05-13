# Kitchen Remodeling — Action Takeaways

**Source**: [research-kitchen-remodeling-2026.md](research-kitchen-remodeling-2026.md) (380 lines, full citations there)

> Quick-reference card. Open before any kitchen-remodeling render or client convo. Re-read source doc only when you need depth on a specific section.

---

## The 5 truths to remember

1. **Kitchen remodeling is TWO niches**, not one. Refacing ($20K, 1-5 days, 27% segment, **underserved**) needs a different ad arc than full remodel ($55-75K, 6-12 weeks, 68% segment, saturated). Don't blur them.

2. **Buyer journey is 8.3 months of planning + 4.5 months of construction.** Homeowners spend 2× more time researching than building. Build TWO content arcs:
   - **Top-of-funnel "dreaming phase"** — Pinterest-board-bait, save-worthy, retargeting fuel
   - **Bottom-of-funnel direct-response** — financing, free 3D consultation, deadline-driven

3. **Aging-in-place is the white-space play.** 53% of 2026 remodels addressed special needs (up from 48%). Almost no remodelers run dedicated accessibility ads. Cabinet pullouts, 36" pulls, lever faucets, accessible task lighting — first-mover lane.

4. **CPL benchmarks** lock the budget reality:

   | Channel | CPL Range |
   |---|---|
   | Meta Instant Form | $35-90 |
   | Meta Landing Page (CAPI to consultation) | $80-200+ |
   | TikTok Instant Form | $25-70 |
   | Google Search | $80-250+ |
   | Google LSA | $30-80 |

   Healthy client budget: **$5.5K-9.5K/month** across channels for 60-200 leads/month.

5. **Compliance is the silent killer.** AIGC labeling (Waves 1+4), state license # overlay, financing APR disclaimer, before/after timestamp, homeowner photo release. `lab/disclose.py` runs BEFORE upload — **non-negotiable**.

---

## The 6 YAML frameworks to build (1 hour total)

Drop into `frameworks/`:

1. `kitchen-before-after-reveal.yaml` — full remodel arc (5 beats, 20s)
2. `kitchen-refacing-fast.yaml` — refacing speed-flex (5 beats, 20s)
3. `kitchen-design-consult.yaml` — POV designer/consultative (5 beats, 22s)
4. `kitchen-aging-in-place.yaml` — white-space accessibility play (5 beats, 21s)
5. `kitchen-financing-explainer.yaml` — objection-handler ad (5 beats, 26s)
6. `kitchen-mistake-reveal.yaml` — top-funnel save-bait (5 beats, 20s)

Plus:
- `prompts/genres/kitchen-remodeling.md` — niche genre file
- `prompts/ad-hooks/kitchen-persona-bank.md` — persona-segmented hooks
- `notes/legal/kitchen-photo-release-template.md` — homeowner consent template

---

## The 10-render test queue (~280-330 cr)

| # | Framework | Hook | Model | Cost |
|---|---|---|---|---|
| 1 | before-after-reveal | "Imagine your kitchen looking like this." | veo3_1 6s | 16.5 cr |
| 2 | before-after-reveal | "We took a 1980s kitchen and made it 2026." | kling3_0 6s | ~17 cr |
| 3 | refacing-fast | "Refaced this kitchen in 3 days." | veo3_1 8s | 22 cr |
| 4 | refacing-fast | "No demo. Half the cost." | seedance1_5 6s | ~15 cr |
| 5 | design-consult | POV designer sketching | veo3_1 8s | 22 cr |
| 6 | aging-in-place | "Designed for the next 30 years." | veo3_1 6s | 16.5 cr |
| 7 | aging-in-place | Pullout cabinet demo | kling3_0 6s | ~17 cr |
| 8 | financing-explainer | "Most homeowners think kitchen remodels cost $50K." | veo3_1 12s | ~33 cr |
| 9 | mistake-reveal | "5 mistakes that kill kitchen remodels." | veo3_1_lite 8s | ~15 cr |
| 10 | mistake-reveal | "Pendant height — most installs are wrong." | seedance1_5 6s | ~15 cr |

Plus 50-80 cr for `lab/compare.py` cross-model A/B on top 2 = **~280-330 cr total**.

After rating winners feed `prompts/genres/kitchen-remodeling.md` as locked patterns.

---

## Real creators to swipe from (don't invent)

| Creator | Following | Why |
|---|---|---|
| **Chris Loves Julia** (Julia Marcum) | 1.4M+ | Authentic multi-property storytelling — model for client-creator collaborations |
| **Lindsay Dean** | varies | 2026 viral garage→kitchen series; explainer-format playbook |
| **The Sorry Girls** | large | Best at the "messy-middle" reveal format |
| **Deborah Lynn McDonald** | 115K | Heritage kitchen aesthetic — niche white-space |

Use Foreplay ($49/mo) or future `lab/swipe.py` to systematically save their swipe-worthy content.

---

## The 8 hook patterns winning in 2026

1. **Before/After Carousel** — Meta gold for kitchen, identical camera angles critical
2. **Dreaming Phase** — "Most homeowners don't realize their kitchen could look like this"
3. **Free 3D Design Consultation** — beats "Call for a Quote" decisively
4. **Financing Transparency** — "$0 down · $250/mo example · No prepayment penalty" (60s face-to-cam)
5. **Localized Map of Jobs** — static map + real job markers, neighbor-proof signal
6. **Mistake Reveal** — "5 mistakes that kill kitchen remodels" (DIY-curious audience hook)
7. **Refacing Speed-Flex** — "Day 1 demolition · Day 2 refaced · Day 3 done" (refacing-only)
8. **Aging-in-Place** — "Designed for the next 30 years in your home" (53% growth segment)

---

## Anti-patterns that waste credits

- "$50,000 production" beats "$500 phone-shot UGC" — **WRONG.** Polished corporate fails on TikTok regardless of budget. Phone-shot UGC wins.
- First spoken word "Hey" or "So" — instant scroll. Start mid-thought.
- Generic "Call for a Quote" CTA — beaten by every offer-led CTA.
- Cross-posting WITH watermarks — 30-50% reach penalty (Wave 3 finding).
- Direct-response with no awareness layer — burns leads on cold audiences still 6 months from buying.
- Wide-angle "after" with telephoto "before" — angle mismatch breaks the reveal.
- Single hook with no A/B — hook variance is 300%+; one variant ≠ a test.
- Hiding pricing entirely — 2026 buyer-journey research shows transparency outperforms.

---

## Sub-niche opportunity matrix

| Sub-niche | Demand | Saturation | UpMax fit |
|---|---|---|---|
| Cabinet refacing ($15-25K) | Growing | **Low** | ⭐ White space |
| Aging-in-place / accessibility | **53% growth** | **Very low** | ⭐ White space |
| Heritage / historic kitchens | Niche | Very low | Hyper-local play |
| Mid-range full remodel ($45-75K) | High | High | Where most clients live |
| Full luxury remodel ($75K+) | Stable | High | Premium positioning |
| Commercial kitchens | Stable | Low | B2B, different sales cycle |

**Recommended**: lead with refacing + aging-in-place hooks for differentiation. Don't fight saturation in mid-range full-remodel ads.

---

## Next action

```bash
# 1. Build the 6 YAML frameworks (1 hour)
# 2. Run the 10-render test queue (~280-330 cr, 30-60 min)
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --prompt "$(cat prompts/genres/kitchen-remodeling.md | head -50)" \
  --duration 6 --quality basic
# 3. Rate the renders, run learn.py, lock the winners into prompts/genres/kitchen-remodeling.md
```

Source for everything above: [research-kitchen-remodeling-2026.md](research-kitchen-remodeling-2026.md) — open it for source citations, full pattern detail, and the buyer-journey breakdown.
