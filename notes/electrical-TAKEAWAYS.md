# Electrical — Action Takeaways

**Source**: [research-electrical-2026.md](research-electrical-2026.md) (~450 lines, full citations there)

> Quick-reference card. Open before any electrical render or client convo. Re-read source doc only when you need depth on a specific section.

---

## The 5 truths to remember

1. **Electrical is THREE niches, not one.** Panel upgrade ($2-7.5K, hub niche, code-driven), EV charger ($1.5-6K, **time-boxed through June 30 2026**), generator ($8.5-25K, geographic FL/TX/LA/GA). One creative ≠ all three. Three personas, three CTAs, three platforms.

2. **June 30, 2026 is a real policy cliff.** Federal 30C credit ($1,000/port × 30%) terminates per One Big Beautiful Bill (signed July 2025) — was originally Dec 31, 2032. Front-load EV-charger creative inventory in Q1-Q2 2026; pivot to "ready for your next EV" / panel-upgrade angle after June 30.

3. **Panel upgrade is the funnel hub.** Every EV / heat pump / induction range / generator install eventually routes through "is your 100A panel ready?" Build that creative first. 200A is now the new-construction default; 100A homes are next decade's bottleneck. NEC 2023 + 2026 edition expanded AFCI/GFCI everywhere — every old panel is a future ticket.

4. **CPL benchmarks** lock the budget reality (2026 = +11.2% YoY):

   | Channel | Panel upgrade | EV charger | Generator |
   |---|---|---|---|
   | Meta Instant Form | $25-60 | $40-90 | $60-150 |
   | Meta Landing Page | $60-150 | $80-200 | $120-300 |
   | TikTok Instant Form | $25-70 | $30-80 | $50-120 |
   | Google Search | $80-180 | $50-150 | $80-250+ |
   | Google LSA | $30-70 | $35-80 | $50-130 |

   Healthy client budget: **$5K-9.5K/month** across channels for 80-200 leads/month. Add $2-4K seasonal April-Sept for FL/TX/LA/GA generator geo-targeting. **Concede service-call lane to LSA** — don't fight that fight on Meta.

5. **Compliance is the silent killer.** State license # overlay (most states), 30C census-tract eligibility disclaimer (only ~2/3 of US qualifies), NEC code citation must match jurisdiction (7 states still on NEC 2020 in 2026), no Generac trademark misuse, no FL-Building-Code generator install claims without engineer sign-off, AIGC labeling (Waves 1+4). `lab/disclose.py` runs BEFORE upload — **non-negotiable**.

---

## The 6 YAML frameworks to build (~1 hour total)

Drop into `frameworks/`:

1. `electrical-panel-upgrade.yaml` — hub niche, 200A upgrade arc (5 beats, 21s)
2. `electrical-ev-charger-install.yaml` — 30C deadline countdown (5 beats, 21s)
3. `electrical-generator-install.yaml` — FL/TX/LA/GA pre-storm urgency (5 beats, 21s)
4. `electrical-outlet-violation-listicle.yaml` — top-funnel save-bait (5 beats, 18s)
5. `electrical-arc-fault-explainer.yaml` — NEC 2023 AFCI authority (5 beats, 23s)
6. `electrical-smart-panel-tour.yaml` — SPAN/Lumin white-space (5 beats, 23s)

Plus:
- `prompts/genres/electrical.md` — niche genre file
- `prompts/ad-hooks/electrical-persona-bank.md` — 4 personas (service-call · EV-buyer · panel-upgrade · generator-FL/TX)
- `notes/legal/electrical-license-overlay-checklist.md` — per-state license # display rules
- `notes/legal/30c-tax-credit-disclaimer-template.md` — required overlay for EV ads

---

## The 10-render test queue (~280-330 cr)

| # | Framework | Hook | Model | Cost |
|---|---|---|---|---|
| 1 | panel-upgrade | "Your 100-amp panel can't do all this." | veo3_1 6s | 16.5 cr |
| 2 | panel-upgrade | "Heat pump + EV + induction = panel upgrade" | kling3_0 6s | ~17 cr |
| 3 | ev-charger-install | "$1,000 tax credit expires June 30, 2026." | veo3_1 8s | 22 cr |
| 4 | ev-charger-install | "Most homeowners don't know they qualify." | seedance1_5 6s | ~15 cr |
| 5 | generator-install | "Hurricane season starts June 1. Standby = 6 weeks." | veo3_1 8s | 22 cr |
| 6 | outlet-violation-listicle | "5 outlet mistakes that fail inspection." | veo3_1 8s | 22 cr |
| 7 | outlet-violation-listicle | "GFCI behind your fridge — this is why" | veo3_1_lite 6s | ~12 cr |
| 8 | arc-fault-explainer | "If you think AFCI breakers are just for bedrooms..." | veo3_1 8s | 22 cr |
| 9 | smart-panel-tour | "This is what your panel will look like in 5 years." | veo3_1 8s | 22 cr |
| 10 | smart-panel-tour | SPAN app live-circuit toggle demo | kling3_0 6s | ~17 cr |

Plus 60-80 cr for `lab/compare.py` cross-model A/B on top 2 = **~280-330 cr total**.

After rating, winners feed `prompts/genres/electrical.md` as locked patterns.

---

## Real creators to swipe from (don't invent)

| Creator | Followers | Why |
|---|---|---|
| **@the_fat_electrician** | 1.3M | Top electrician on TikTok; personality-driven authority — face-to-cam model |
| **@electricianmusk** | 910K | Day-in-life + technical B-roll quality |
| **@rdaviselectrical** | 491K | Best explainer format — one concept, 30-60s, well-structured |
| **@electricianu** | 445K | "Quit your job" pipeline narrative |
| **@promes_construction** | (verify) | Owner of 1.1M-like "homeowner special" video — proves listicle-shock-reveal works |
| **@electriciandad** | 87K | Family-man local-electrician — best regional/SMB-client model |
| **@tennessee_electrician** | 37K | TN Electrician LLC owner-operator — proves local can hit 35K+ at zero ad spend |

**No electrician >1.5M followers in 2026** — niche structurally less crowded than HVAC / plumbing. White space is real.

---

## The 8 hook patterns winning in 2026

1. **"Homeowner Special" DIY Disaster** — POV panel reveal → identify violation (proven: @promes 1.1M likes)
2. **"Code Just Changed"** — "If your panel is pre-2023, watch this before adding an EV charger"
3. **EV Charger 30C Deadline Countdown** — "Save $1,000 — expires June 30, 2026" (hard date overlay)
4. **Panel-as-Bottleneck Explainer** — "Your 100A panel can't do all this" [EV + heat pump + induction visual]
5. **Outlet Violation Listicle** — "5 outlet mistakes that fail inspection" (save-bait; listicle-shock-reveal port)
6. **Generator Pre-Storm Urgency + Lead Time** — "Hurricane season June 1. Standby = 6 weeks. Do the math."
7. **Smart Panel Walk-Through** — "This is what your panel will look like in 5 years" (SPAN/Lumin white-space)
8. **Knob-and-Tube / FPE / Zinsco Reveal** — "Insurance refused to underwrite. Here's what we found."

---

## Anti-patterns that waste credits

- Generic "we do residential electrical" creative — three personas need three ads
- Same EV charger creative in July as in March — 30C dies June 30; pivot the creative
- Generator ads outside FL/TX/LA/GA — 90% of demand is hurricane/grid-failure geographic
- Service-call ads on Meta — concede to LSA; $200 ticket can't absorb $40 CPL
- NEC citations without state-adoption check — 7 states still on NEC 2020 in 2026
- Generac logos without authorized-dealer status — trademark + MARS flag risk
- Polished corporate B-roll — $500 phone-shot UGC beats $50K production on TikTok
- Hiding "panel upgrade required" from EV ads — buyer learns at quote, kills trust
- Ignoring smart panels — Eaton's $75M SPAN investment makes this mainstream by EOY 2026
- One creative variant per hook — hook variance is 200-400% in trade content
- Cross-posting WITH IG watermark — same 30-50% TikTok reach penalty as kitchen
- Starting with "Hey guys" face-to-cam — lead with panel close-up or hard claim

---

## Sub-niche opportunity matrix

| Sub-niche | Demand | Saturation | UpMax fit |
|---|---|---|---|
| Panel upgrade 100→200A | Steady, code-driven | Medium | ⭐ Hub niche — every other routes through here |
| EV charger Level 2 | **Surge through June 2026** | Low-Medium | ⭐ Time-boxed land grab |
| Whole-home generator | High (FL/TX/LA/GA), growing AZ/CO/NV | Low | ⭐ Geographic high-ticket |
| Smart panel (SPAN/Lumin) | Growing fast post-Eaton | Very Low | ⭐ White space, early-mover |
| Service call (outlet/breaker) | Steady commodity | High | LSA only — don't fight on Meta |
| Knob-and-tube / FPE rewire | Growing (insurance refusing) | Low | Niche — pair with home-buyer content |
| Aging-in-place lighting | 53% growth segment | Very Low | White space — bundle w/ accessibility |

**Recommended**: lead with panel upgrade as hub, time-box EV charger inventory through Q2 2026, run generator only in hurricane belt, treat smart panels as the early-mover differentiator.

---

## Next action

```bash
# 1. Build the 6 YAML frameworks (1 hour)
# 2. Run the 10-render test queue (~280-330 cr, 30-60 min)
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --prompt "$(cat prompts/genres/electrical.md | head -50)" \
  --duration 6 --quality basic
# 3. Rate the renders, run learn.py, lock the winners into prompts/genres/electrical.md
# 4. Stand up the 30C-deadline campaign before March 2026 (4-month creative runway to June 30)
```

Source for everything above: [research-electrical-2026.md](research-electrical-2026.md) — open it for source citations, full pattern detail, and CPL channel breakdown.
