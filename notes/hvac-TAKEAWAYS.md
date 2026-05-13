# HVAC — Action Takeaways

**Source**: [research-hvac-2026.md](research-hvac-2026.md) (full citations there)

> Quick-reference card. Open before any HVAC render or client convo. Re-read source doc only when you need depth on a specific section.

---

## The 5 truths to remember

1. **HVAC is THREE businesses sharing a truck**, not one. Emergency repair ($250-700 ticket, hours-to-72h decision, **very saturated**) is the acquisition channel. System replacement ($8K-35K, 2-12 weeks decision) is the margin event. Maintenance contracts ($180-550/yr, **near-zero saturation**) are the LTV multiplier. Build all three arcs — never blur them.

2. **Maintenance contracts are the white-space play.** 12-25% of repair customers convert to membership post-touchpoint; member homes show 40-60% fewer emergency calls. Almost no contractor runs **dedicated** membership ads. Build this framework first — it's the only thing that turns paid HVAC into a profitable channel at scale.

3. **The 2026 regulatory shocks change creative.** **25C federal heat-pump tax credit expired Dec 31 2025** — any ad still claiming "30% federal credit" is FALSE and a policy risk. Use state rebates (Mass Save, Xcel RENU, NY Clean Heat) only. **R-410A → A2L (R-32 / R-454B)** is the biggest refrigerant transition since R-22 — new equipment Jan 1 2026+, mandatory leak detectors. Massive homeowner confusion = massive content opportunity.

4. **CPL benchmarks** lock the budget reality:

   | Channel | CPL Range |
   |---|---|
   | Google LSA | $25-75 ($75-150 in hot metros) |
   | Google Search — non-branded | $149 median |
   | Google Search — heating repair segmented | $144 |
   | Google Search — general HVAC blended | $198 |
   | Google Performance Max | $72 |
   | Meta Lead Form | $35-90 |
   | TikTok Lead Gen | ~$25-70 |
   | Industry blended | ~$153 |

   Healthy client budget: **$5.5K-12K/month** across channels for 60-200 leads/month. **$90 CPL × 10% close = $900 CAC** — only works if you convert emergency lead → membership.

5. **Trust is the actual product.** r/HVACAdvice is full of $29K-$33K quotes flagged as overpriced. Hook patterns that lean into "what your contractor doesn't want you to know" earn saves and build organic distribution faster than any product hook. Mr. Fat Cheeto (877K followers, 23.1M likes) built his whole brand on this.

---

## The 6 YAML frameworks to build (1 hour total)

Drop into `frameworks/`:

1. `hvac-emergency-call.yaml` — same-day availability (Persona A, 5 beats, 20s)
2. `hvac-heat-pump-rebate.yaml` — state rebate explainer (Persona B, 5 beats, 24s; template per state)
3. `hvac-maintenance-contract.yaml` — membership offer (Persona C / post-touchpoint, **build first**, 5 beats, 24s)
4. `hvac-furnace-mistake-reveal.yaml` — top-funnel save-bait (5 beats, 20s)
5. `hvac-ac-summer-prep.yaml` — pre-season tune-up offer (Q2 + Q4 variant, 5 beats, 21s)
6. `hvac-indoor-air-quality.yaml` — IAQ health-language upsell (white space, 5 beats, 22s)

Plus:
- `prompts/genres/hvac.md` — niche genre file
- `prompts/ad-hooks/hvac-persona-bank.md` — persona-segmented hooks
- `prompts/ad-hooks/hvac-state-rebate-bank.md` — state variants (MA, CO, NY, CA, OR, WA, MN)
- `notes/legal/hvac-license-disclosure-checklist.md` — per-state compliance card

---

## The 10-render test queue (~280-330 cr)

| # | Framework | Hook | Model | Cost |
|---|---|---|---|---|
| 1 | emergency-call | "It's 96° in [city]. Your AC just died. Now what?" | veo3_1 8s | 22 cr |
| 2 | emergency-call | "Furnace out at 11pm. We're already in your driveway." | kling3_0 6s | ~17 cr |
| 3 | heat-pump-rebate | "MA homeowners: $10K to swap oil heat" | veo3_1 12s | ~33 cr |
| 4 | maintenance-contract | "$19/month. Two visits. We call you." | veo3_1 8s | 22 cr |
| 5 | maintenance-contract | "We caught a $4K issue with a $19 visit." | seedance1_5 6s | ~15 cr |
| 6 | furnace-mistake-reveal | "5 mistakes that wreck a furnace replacement." | veo3_1_lite 8s | ~15 cr |
| 7 | furnace-mistake-reveal | "A homeowner just got quoted $29K. Here's what they missed." | veo3_1 10s | ~28 cr |
| 8 | ac-summer-prep | "Summer's 6 weeks out. Here's what your AC needs." | veo3_1 8s | 22 cr |
| 9 | indoor-air-quality | "Wildfire smoke is in your house. Your filter isn't catching it." | veo3_1 8s | 22 cr |
| 10 | indoor-air-quality | "Does your AC smell like dirty socks? Here's why." | kling3_0 6s | ~17 cr |

Plus 50-80 cr for `lab/compare.py` cross-model A/B on top 2 = **~280-330 cr total**.

After rating, winners feed `prompts/genres/hvac.md` as locked patterns per persona + season.

---

## Real creators to swipe from (don't invent)

| Creator | Handle | Following | Why |
|---|---|---|---|
| **Mr. Fat Cheeto** | @mrfatcheeto | **877K / 23.1M likes** | Comedy + low-fi tone calibration; 14.6M-view pinned |
| **HVAC Tactical** (Ben Poole) | @hvactactical (IG) | Industry-leading | Strategic/trade-media tier; 35-40% Gen Z audience |
| **AC Service Tech** (Craig Migliaccio) | @acservicetech | Multi-platform | Best technical-tutorial pattern |
| **Jan The Man** | @jantheman____ | 171.5K | Top general HVAC TikTok |
| **DIY HVAC Guy** | @diy.hvac.guy | 105K | DIYer-targeted; Persona C lookalike model |
| **HVAC Know It All** | @hvacknowitall | 60K | Tool reviews + troubleshooting B-roll style |
| **Mr. Air Repair** | TikTok (Detroit) | local | Best example of *local* HVAC TikTok done right |

Use Modash / Foreplay to scrape last 30 days of posts → tag hook pattern → rank by engagement velocity.

---

## The 8 hook patterns winning in 2026

1. **Tech-on-camera "Here's why..."** — parasocial trust, problem reveal (dirty coil, mold, capacitor)
2. **Same-day availability flex** — "17 minutes to your zip" (Persona A only)
3. **The $29K quote teardown** — r/HVACAdvice-style trust play, builds saves
4. **Cost-breakdown / financing transparency** — disarm Persona B sticker shock
5. **Pre-season tune-up offer** — Q2/Q4 deploy, -25% CPL vs generic
6. **R-454B / A2L explainer** — hot topic, near-zero competition, save-bait
7. **State rebate explainer** — hyper-local, high-intent ("MA: $10K via Mass Save")
8. **IAQ health-language** — "wildfire smoke," "dirty socks smell," coil mold visual

Bonus:
- **"Day in the life"** — recruiting + brand parasocial (Mr. Fat Cheeto pattern)
- **Contrarian "Don't replace yet"** — counter-positioning trust play

---

## Anti-patterns that waste credits

- "30% federal heat-pump tax credit!" — **FALSE IN 2026.** 25C expired Dec 31 2025. Policy-strike risk on Meta/TikTok. Use state rebates only.
- Polished corporate stock-footage HVAC ads — Mr. Fat Cheeto's $0-budget shop beats them. Phone-shot UGC wins.
- Generic "Call for a Quote" CTA — beaten by every offer-led CTA ($79 tune-up, $19 membership, free heat-pump assessment).
- "AC repair near me" Google at $149+ CPL without a fast call-handler — money pit. ~41% of HVAC leads go uncontacted at avg shops.
- Running the same evergreen ad in Jan and Jul — ignore seasonal calendar at 4× CPL penalty.
- No license number overlay in CA/TX/LA TikTok ads — $100-$1,000 civil penalty per offense.
- False refrigerant scarcity ("R-410A is illegal!") — R-410A remains legal to run + service. Gets reported.
- First spoken word "Hey" or "So" — instant scroll. Start mid-thought.
- Cross-posting WITH watermarks — 30-50% reach penalty (Wave 3 finding).
- Membership offers only sold at the truck — leaves the highest-LTV channel empty.
- Single hook with no A/B — hook variance is 300%+; one variant ≠ a test.

---

## Seasonal calendar (this is the calendar that matters)

| Quarter | Trigger | Primary framework to run |
|---|---|---|
| **Q1 (Jan-Mar)** | Furnace failures, evening peak 6-10pm | `hvac-emergency-call` (furnace variant) + maintenance-renewal |
| **Q2 (Apr-Jun)** | Spring shoulder + AC ramp | `hvac-ac-summer-prep` ($79 pre-season tune-up, -25% CPL) |
| **Q3 (Jul-Sep)** | AC peak (+340% call volume), hot-day afternoon | `hvac-emergency-call` (AC) + financing-explainer Persona B |
| **Q4 (Oct-Dec)** | TRUE annual peak — first cold front | `hvac-emergency-call` (furnace) + pre-season heating tune-up |

73% of annual revenue in 6 months. Maintenance contracts smooth the 27% off-season. Build calendar-keyed cron in `prompts/genres/hvac.md`.

---

## Sub-niche opportunity matrix

| Sub-niche | Demand | Saturation | UpMax fit |
|---|---|---|---|
| Maintenance contracts ($180-550/yr) | Steady | **LOW** | ⭐ White space + LTV multiplier |
| Heat pump / electrification | High growth (+12.8% CAGR) | Low | ⭐ Education-led, state-rebate variants |
| IAQ (filtration, UV-C, smart-T) | $11.9B by 2027 | **LOW** | ⭐ Cleanest upsell, recurring filters |
| System replacement ($8K-35K) | Steady | Med-high | Margin event, financing-led |
| Mini-splits / ductless | Growing | Low | Niche white space (ADUs, additions) |
| Emergency repair | Spiky | **Very high** | Volume, low margin — acquisition lane |
| Commercial HVAC | Stable + data centers | Low (B2B) | Out of lab scope |

**Recommended**: build membership + heat-pump-rebate + IAQ frameworks first. Don't fight saturation in "ac repair near me" Google non-brand.

---

## Next action

```bash
# 1. Build the 6 YAML frameworks (1 hour) — start with hvac-maintenance-contract.yaml
# 2. Run the 10-render test queue (~280-330 cr, 30-60 min)
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --prompt "$(cat prompts/genres/hvac.md | head -50)" \
  --duration 8 --quality basic
# 3. Rate the renders, run learn.py, lock the winners into prompts/genres/hvac.md
# 4. Set seasonal cron: per-quarter framework rotation
```

Source for everything above: [research-hvac-2026.md](research-hvac-2026.md) — open it for source citations, full sub-niche economics, regulatory detail (25C, A2L), creator handles, and the buyer-journey breakdown.
