# Plumbing — Action Takeaways

**Source**: [research-plumbing-2026.md](research-plumbing-2026.md) (full citations there)

> Quick-reference card. Open before any plumbing render or client convo. Re-read source doc only when you need depth on a specific section.

---

## The 5 truths to remember

1. **Plumbing is THREE niches, not one.** Emergency repair ($180-489 avg, LSA-driven, volume), water heater replacement ($1.6K-5.5K, best margin/CPL ratio, considered purchase), sewer-line/repipe ($3K-20K, lowest creative saturation, highest ticket). Each gets its own ad arc, channel, and CPL target. Don't blur them.

2. **70-80% of plumbing demand is urgent** ([Linxup 2026](https://www.linxup.com/blog/plumbing-statistics)). The clogged-toilet-Sunday-night buyer is *not researching* — they're picking the first LSA result that picks up the phone. Trust signals in the first 3 seconds (license #, "answered in 90 sec," upfront price) decide the tap.

3. **The drain-reveal money shot is the single highest-leverage organic format in any home-services vertical.** Cold-open on the gross problem → tension during extraction → satisfying reveal payoff. Roger Wakefield: 595K TikTok followers, 100M+ YouTube views, all on this formula. Single videos hit 500K views and feed inbound brand search for a year ([Makacek Media 2026](https://www.makacekmedia.com/blog/tiktok-for-trades-how-toronto-contractors-are-going-viral-without-being-cringe)).

4. **CPL benchmarks lock the budget reality:**

   | Channel | Plumber CPL |
   |---|---|
   | Google LSA | $30-100 (avg $40-90) |
   | Google Search non-branded | $107-253 (median $168, avg $183) |
   | Google Performance Max | ~$82 |
   | Google Business Profile (organic) | $5-15 |
   | Meta lead form | $50-150+ |
   | TikTok organic | ~$0 + production time |

   Healthy client budget: **$5K-11K/month** for 80-300 leads. **Cost-per-booked-job is the only metric that matters** — $70 CPL × 50% booking = $140 per customer; $50 CPL × 20% booking = $250 per customer.

5. **Three white-space lanes most plumbers are NOT running yet**: (1) **Tankless water heater explainers** with real math + $600 federal tax credit, (2) **Flo/Phyn cross-sell** with 10% insurance discount from Nationwide/AIG/Amica/Chubb (96% claim reduction), (3) **LCRR/LCRI lead-pipe replacement** — 9.2M service lines on a mandatory 10-year clock (Nov 1, 2037 deadline). First-mover advantage in all three.

---

## The 6 YAML frameworks to build (1 hour total)

Drop into `frameworks/`:

1. `plumbing-emergency-clog.yaml` — Cold-open clog → extraction tension → gross-reveal payoff → "30 min away" CTA. The drain-money-shot framework.
2. `plumbing-water-heater-replacement.yaml` — Aging-heater symptom → tank-vs-tankless side-by-side → real numbers (27-50% fuel savings, 20yr life, $600 tax credit) → financing CTA.
3. `plumbing-never-flush-listicle.yaml` — "5 things ruining your pipes" → escalating reveals (wipes → grease → hair → cat litter → shock #1) → "save this, share with parents" CTA.
4. `plumbing-leak-detection.yaml` — $11K avg water claim → Flo/Phyn install demo → 96% claim reduction stat → 10% insurance discount cross-sell CTA.
5. `plumbing-sewer-line-cost.yaml` — Camera-pull reveal of root invasion → traditional dig vs trenchless side-by-side → cost ranges → financing CTA.
6. `plumbing-tankless-explainer.yaml` — "Most homeowners think tankless costs $8K" → real math overlay (upfront + 20yr fuel + $600 federal credit) → ENERGY STAR badge → consultation CTA.

Plus:
- `prompts/genres/plumbing.md` — niche genre file (mirrors existing pattern)
- `prompts/ad-hooks/plumbing-persona-bank.md` — persona-segmented hooks per §7
- `notes/legal/plumbing-license-overlay-template.md` — license # + "Lic. #XXXXXX" overlay specs per state

---

## The 10-render test queue (~280-340 cr)

| # | Framework | Hook | Model | Cost |
|---|---|---|---|---|
| 1 | emergency-clog | "You won't believe what was clogging this drain..." | veo3_1 6s | 16.5 cr |
| 2 | emergency-clog | Drain snake slow-mo extraction reveal | seedance1_5 6s | ~15 cr |
| 3 | water-heater-replacement | "Tankless saves 27-50% on fuel — here's the real math" | veo3_1 12s | ~33 cr |
| 4 | never-flush-listicle | "5 things ruining your pipes you flush every day" | veo3_1_lite 8s | ~15 cr |
| 5 | never-flush-listicle | "#1: flushable wipes are a lie. Here's proof." | seedance1_5 6s | ~15 cr |
| 6 | leak-detection | "$11K avg water claim. This $300 device prevents 96%." | veo3_1 8s | 22 cr |
| 7 | sewer-line-cost | Camera-pull reveal of tree roots in pipe | kling3_0 6s | ~17 cr |
| 8 | sewer-line-cost | Trenchless vs traditional side-by-side B-roll | veo3_1 8s | 22 cr |
| 9 | tankless-explainer | "Most homeowners think tankless costs $8K. It doesn't." | veo3_1 12s | ~33 cr |
| 10 | emergency-clog | "$1,600 in 3 hours — here's the job" (money-first) | veo3_1_lite 8s | ~15 cr |

Plus 50-80 cr for `lab/compare.py` cross-model A/B on top 2 = **~280-340 cr total**.

After rating, winners feed `prompts/genres/plumbing.md` as locked patterns.

---

## Real creators to swipe from (don't invent)

| Creator | Following | Why |
|---|---|---|
| **@therogerwakefield** | **595.6K TikTok / 12.9M likes** | The anchor creator. Reaction + destruction-test + "before you call" patterns. 40yr master plumber, 100M+ YouTube views. |
| **@plumberparts** (UK) | 14.7K | Tool-hero + DIY-Friday tutorials. Useful for tool-as-protagonist framing. |
| **Chuck Barron** | varies | Real job-site fundamentals + apprentice education. |
| **The Million Dollar Plumber** | varies | Systems + pricing + scale. B2B-trade-recruit lens. |

> **Verify-handle warning**: @bourqueplumbingjeff and @theplumbinguy follower counts couldn't be confirmed via search — manually verify before swiping their content.

Use Foreplay ($49/mo) or future `lab/swipe.py` to systematically save their swipe-worthy content. Also: [1-Tom-Plumber's swipe file compilation](https://www.1tomplumber.com/best-plumbing-tiktoks/) as a starting list.

---

## The 10 hook patterns winning in 2026

1. **Drain-Reveal Money Shot** — gross problem → extraction tension → reveal. Dominant TikTok format.
2. **Listicle-Shock-Reveal** — "Things you should never flush" (validated by DreamHomeReno case study).
3. **"Before You Call Me" Save-Money** — counterintuitive give-away earns saves. Roger Wakefield's #1 pattern.
4. **Cost-Breakdown Transparency** — "Most homeowners think tankless costs $8K. Here's the real math."
5. **"$X in Y Hours" Money-First** — "$1,600 in 3 hours" lead-hook from job-value reveal.
6. **Camera-Inspection Reveal** — sewer-line root invasion live on camera. The single most persuasive content for a $3K-15K sale.
7. **Tool-Hero Frame** — "Stubborn galvanized drain meets Super-Vee — watch this." Tool/material as protagonist.
8. **"Look What This Homeowner Did" DIY-Gone-Wrong** — cold-open on janky setup, walk through what's wrong.
9. **Insurance-Discount Cross-Sell** — Flo/Phyn install for free with water-line jobs, 10% insurance discount forever.
10. **Trade-Persona / Day-in-the-Life** — shaky cam, real job, real plumber narrating. The TikTok algorithm in 2026 explicitly rewards this format.

---

## Anti-patterns that waste credits

- **The handover shot** — staged "customer shaking the plumber's hand" reads as ad. Replace with homeowner running their now-clean drain.
- **Generic stock B-roll** — Shutterstock pipe wrenches, smiling stock plumbers. Unbeaten skip signal.
- **Polished corporate edits** — *$50K production loses to $500 phone-shot UGC.* Confirmed across home-services research.
- **First spoken word "Hey" / "So" / "Hi guys"** — instant scroll. Start mid-sentence, mid-action, mid-reveal.
- **Generic "Call for a Quote" CTA** — beaten by every offer-led CTA. Use "Same-day. Licensed. Upfront price."
- **No license # visible** — emergency creative dies in the first 3s without it.
- **Hiding pricing entirely** — "Most jobs $180-489" beats "call for pricing."
- **Direct-response with no awareness layer** — burns water-heater + repipe leads on cold audiences 30+ days from buying.
- **Watermarked cross-posting** — 30-50% reach penalty.
- **Single hook with no A/B** — hook variance is 300%+. One variant ≠ a test.
- **Shooting after the work is done** — most plumbers miss the money shot. Run the camera *during* extraction. The grossness is the asset.
- **Hooks longer than 3 seconds** — payoff at second 1, not second 5.

---

## Sub-niche opportunity matrix

| Sub-niche | Demand | Saturation | CPL | UpMax fit |
|---|---|---|---|---|
| Emergency repair (clog/leak/no-heat) | Massive (70-80% of calls) | Very high | $30-100 LSA | Volume workhorse — every plumber needs this |
| Water heater replacement | High & growing (7.8% CAGR) | Medium | $82-256 | ⭐ Best margin/CPL ratio in the trade |
| Sewer line / repipe | Steady, EPA-driven growth | **Low** | $150-300+ | ⭐ White space — most plumbers underinvest |
| Tankless explainers | Growing (10.2% CAGR N.A.) | Low | mid | ⭐ White space, $600 tax-credit angle |
| Flo/Phyn cross-sell | Emerging | Very low | low (organic) | ⭐ White space, insurance-discount hook |
| LCRR/LCRI lead-pipe replacement | Mandatory (10-yr clock) | Very low | mid | Hyper-local in pre-1940 metros |
| Commercial backflow / grease trap | Recurring revenue | Low | mid | B2B, different sales cycle, parking lot |

**Recommended**: lead with emergency-clog (volume) + tankless explainer (margin) + sewer-line camera-reveal (white-space differentiation). Don't fight saturation in generic "we're licensed and bonded" emergency creative.

---

## CPL economics shortcut

Cost-per-**booked**-job, not CPL, is the only number that matters:

| Scenario | CPL | Booking rate | Cost per booked job |
|---|---|---|---|
| Good LSA setup | $70 | 50% | **$140** ✅ |
| Cheap-CPL trap | $50 | 20% | **$250** ❌ |
| Premium Search | $180 | 60% | $300 (OK on $5K water-heater ticket) |
| Repipe Search | $250 | 40% | $625 (OK on $15K trenchless job) |

Match CPL ceiling to the ticket size — emergency clog ($300 avg) cannot absorb a $250 CPL.

---

## Compliance edges (plumbing-specific)

- **State license # overlay** required for licensed-claim ad copy.
- **AIGC labeling** (TikTok C2PA, Meta MARS) — `lab/disclose.py` runs BEFORE upload.
- **Financing APR + terms** — "$0 down · $X/mo" requires example APR + creditworthiness disclaimer.
- **Insurance discount claims** ("save 10% on home insurance") — must specify "with qualifying carriers — Nationwide, AIG, Amica, Chubb" + "varies by state and provider."
- **Tax credit claims** ("$600 federal tax credit") — must specify "ENERGY STAR-certified gas tankless with UEF ≥0.95" + "consult your tax advisor."
- **Photography rights** — if displaying homeowner property in B-roll, need release form.
- **City-specific contractor regs** — some states require disclosure of license type (Master vs Journeyman) on advertising.

---

## Next action

```bash
# 1. Build the 6 YAML frameworks (1 hour)
# 2. Run the 10-render test queue (~280-340 cr, 30-60 min)
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --prompt "$(cat prompts/genres/plumbing.md | head -50)" \
  --duration 6 --quality basic
# 3. Rate the renders, run learn.py, lock the winners into prompts/genres/plumbing.md
```

Source for everything above: [research-plumbing-2026.md](research-plumbing-2026.md) — open it for full citations, full pattern detail, and the buyer-journey breakdown for emergency vs water-heater vs sewer-line.
