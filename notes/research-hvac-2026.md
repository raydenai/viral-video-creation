# Research: Frameworks for HVAC Companies (2026)

**Why this doc**: `research-home-services-2026.md` covered HVAC at breadth alongside 4 other trades. HVAC is structurally distinct — it has the highest emergency-vs-planned dispersion of any home-services vertical, the largest 2026 regulatory shock (R-410A → A2L), and a federal tax-credit cliff that just happened (25C expired Dec 31 2025). Cabinet/kitchen frameworks won't transfer cleanly. This is the HVAC-specific deep dive: market data, sub-niche economics, real creator handles, CPL benchmarks, six new YAML frameworks, render queue, anti-patterns.

> Sibling docs: [research-home-services-2026.md](research-home-services-2026.md), [research-kitchen-remodeling-2026.md](research-kitchen-remodeling-2026.md) (structural template), [case-study-dreamhomerenosyyc-2026.md](case-study-dreamhomerenosyyc-2026.md), [research-viral-ads-2026.md](research-viral-ads-2026.md).

---

## 1. Bottom line up front

HVAC is **three distinct businesses sharing a truck**, with very different ad creative and CPL targets:

| Sub-niche | Avg ticket | Buying window | Saturation | Primary hook |
|---|---|---|---|---|
| **Emergency repair** (no heat / no AC) | $250-700 single visit | 2-72 hours | **Very high** | "[City] is 95° — we're answering calls today" |
| **System replacement** ($8K-35K) | $18K median 2026 | 2-12 weeks | High | "Your 18-year-old furnace is costing you $X/yr" |
| **Maintenance contract** ($180-550/yr) | $250 avg/yr | Add-on after touchpoint | **Low** | "$19/mo. Two visits. We call you" |

The core insight: emergency calls are the **acquisition channel**, replacement is the **margin event**, maintenance is the **LTV multiplier and recession buffer**. Most HVAC ads on the market today only run emergency keywords and burn 1-time customers. That's the lane to take — convert emergency lead → membership → replacement.

---

## 2. The market reality 2026

### TAM and growth
- Global HVAC market: ~$302B in 2026, projected ~$333B late 2026 (BDR / Oxmaint, equipment + services + software definition). Equipment-only narrower at ~$193B (Research & Markets).
- **U.S. HVAC market: ~$165B in 2026** with 1.6M employees ([BDR](https://www.bdrco.com/blog/hvac-industry-trends/)).
- North America CAGR 2026-35: ~10.2% — well above the global avg, driven by aging housing stock and the heat-pump electrification wave.

### Residential vs commercial split
- **Residential dominates U.S. revenue** (single largest segment by dollars), held up by replacement cycle on a massive aging housing stock.
- Commercial+industrial = ~30-61% of *global* TAM depending on definition (Oxmaint: 61%; Grand View via ServiceTitan: 30% commercial-only). For UpMax's contractor clients, **assume residential = 70-80% of dollar mix** unless they explicitly do commercial.
- **Commercial grows faster** at 7.5%+ CAGR — data center cooling alone is +14.2% CAGR. Not the lab's lane (B2B, RFP-driven, longer cycle), but worth knowing for clients with a commercial vertical.

### The emergency vs scheduled mix
Per industry-operator publications synthesized across [BDR](https://www.bdrco.com/blog/hvac-maintenance-scheduling/) and [Samsara](https://www.samsara.com/blog/peak-season-for-hvac):

- **~73% of annual revenue** for HVAC contractors lands in **just 6 months** — peak heating (Q1 + late Q4) and peak cooling (Q3).
- Remaining 6 months = ~27% of revenue. This is the **shoulder-season cash-flow gap**. Maintenance contracts exist primarily to fill it.
- **Variance is extreme**: "Furnace repair" search demand spikes +137% in January, "AC repair" +266% in July, "heating system repair" has +594% peak-to-valley swing Oct→Jan ([WebFX seasonal search](https://www.webfx.com/blog/home-services/seasonal-search-trends/)).

### Seasonal call-volume curve (this is the calendar that matters)

| Quarter | Trigger | Hook strategy |
|---|---|---|
| **Q1 (Jan-Mar)** | Furnace failures, evening 6-10pm peak | "No heat? We're 24/7" + maintenance-renewal content |
| **Q2 (Apr-Jun)** | Spring shoulder + AC ramp | **Pre-summer tune-up at $79 / $89** (proven 25% CPL reduction per LeadDuo) |
| **Q3 (Jul-Sep)** | AC peak, +340% call volume vs Q2, hot-day afternoon spike | Same-day emergency + replacement-financing content |
| **Q4 (Oct-Dec)** | True annual peak — first cold front reactivates dormant furnaces | Pre-season heating tune-up + emergency furnace |

**Implication for the lab**: build a **calendar of hooks** keyed to season, not a single evergreen library. The lab's `prompts/genres/hvac.md` should reference current month → recommended framework.

---

## 3. Buyer journey + jobs-to-be-done

The HVAC buyer is **NOT one persona**. Three distinct journeys, each with its own hook lane.

### Persona A — Emergency Buyer ("AC died at 11pm")
- **Trigger**: Total system failure during peak season.
- **Decision speed**: 2-72 hours, often <24h ([Minyona](https://minyona.com/blog/hvac-lead-generation)).
- **Research time**: Near zero. Whoever answers the phone first wins.
- **Decision-makers**: Whoever is home; spouse alignment is fast under stress.
- **Price sensitivity**: Low. Premium for fast availability is paid happily.
- **Ad lane**: Google Search exact-match "ac repair near me" + LSA + same-day Meta retargeting on local audiences.
- **Hook**: pure availability + speed. "Calling now? We're 17 minutes from your zip."

### Persona B — Replacement Planner ("furnace is 18 years old")
- **Trigger**: Repeated repair quotes, 25%+ utility-bill creep, agent recommendation pre-listing, or a friend's similar replacement.
- **Decision speed**: 2-12 weeks. Multiple bids gathered (typical 3 quotes).
- **Research time**: Significant — homeowner does their own research before any tech walks in. Reads reviews, watches YouTube, reads ACHRNews tier of content.
- **Decision-makers**: Both spouses. Decision is "money-conversation-grade."
- **Price sensitivity**: HIGH at sticker; **LOW at monthly payment**. 2026 ACHRNews report: homeowners now evaluate proposals on monthly-payment fit, not total. Financing-led ads outperform sticker-led ads.
- **Ad lane**: Top-of-funnel TikTok + Reels content (educational), retargeted Meta lead form, Google Search non-branded ($149/lead median).
- **Hook**: efficiency math, financing math, A2L "future-ready" reassurance.

### Persona C — Maintenance Lapper ("I skipped my tune-up")
- **Trigger**: Pre-season anxiety. Vacation coming. Heat wave forecast. Neighbor's system died.
- **Decision speed**: 1-2 weeks.
- **Research time**: Low — they're looking for a known-good local, not a deep evaluation.
- **Decision-makers**: Whoever schedules home services. Often single decision.
- **Price sensitivity**: Medium. $79 tune-up offers convert well; $300 inspection offers don't.
- **Ad lane**: Meta lead form (highest quality match), Google LSA, organic Reels education.
- **Hook**: scarcity + season. "Pre-season slots fill in 9 days. Last summer we ran out."

### What the Reddit data confirms (`r/HVACAdvice`)
[r/HVACAdvice posts in 2025-26](https://www.thecooldown.com/green-home/reddit-hvac-installation-quote-homeowner/) consistently surface:
- **$29K+ furnace+AC quotes** flagged by community as overpriced for "mid-tier"
- **$33K Austin quote for 1,000 sq ft** — homeowner explicitly suspicious
- **$16K Houston AC repair** — community: "get a second opinion"
- **Heat-pump conversion quotes** with "bogus" complexity claims to upsell

**Trust is the actual product** in HVAC. Hook patterns that lean into this — "what your contractor doesn't want you to know," "the real reason your quote is $29K," "5 things to ask before signing" — earn saves and builds organic distribution.

---

## 4. Top 3 sub-niches: economics + saturation matrix

| Sub-niche | Demand | Saturation (paid ads) | CPL | LTV | UpMax fit |
|---|---|---|---|---|---|
| **Emergency repair** | Spiky, weather-driven | **Very high** | $25-150 LSA, $35-90 Meta, $149+ Google non-brand | One-and-done unless converted | High volume, low margin, **acquisition lane** |
| **System replacement** ($8K-35K) | Steady + electrification tailwind | Medium-high | $89-198 Google, $35-90 Meta | $18K avg ticket × replacement cycle | ⭐ **Margin event** — financing-led ads |
| **Maintenance contracts** ($180-550/yr) | Steady, recession-resilient | **LOW** | $20-50 (post-touchpoint) | Membership renews 3-5+ yrs, 12-25% post-repair conversion, 8-18% upsell incremental | ⭐ **White space + LTV multiplier** |
| **Heat pump / electrification** | High growth (+12.8% CAGR equipment, IRA tailwind partially gone but state $) | Low | 10-25% higher avg ticket vs straight-swap | High — bigger ticket + future service | ⭐ **Education-led white space** |
| **Indoor air quality (IAQ)** | $11.9B U.S. by 2027 | **LOW** | Add-on, not standalone CPL | $800 avg homeowner spend (+25% vs 2019) | ⭐ Cleanest upsell, recurring filter revenue |
| **Mini-splits / ductless** | Growing (older homes, ADUs, additions) | Low | 10-25% higher ticket | Mid | Niche white space |
| **Commercial HVAC** | Stable + data-center boom | Low (B2B) | 2-4× ticket but 2-4× sales cycle | High but slow | Out of lab scope (RFP-driven) |

### Where the gold actually is
- **Maintenance contracts**: lowest saturation, highest LTV-to-CAC, smooths cash flow. Most contractors **don't run dedicated membership ads** — they sell it at the truck. The lab can build the framework that fixes this.
- **Heat-pump education**: 2026 state-rebate landscape (HEEHRA, Mass Save, Xcel) is hyper-fragmented. Contractors who teach "how rebates actually work in YOUR state" win the Persona B audience for free.
- **IAQ**: 57% of homeowners now rate IAQ as important as energy efficiency ([Lennox via JBWarranties](https://blog.jbwarranties.com/commercial-hvac-trends-2026)). Almost no HVAC ads lead with health-language hooks. Wide-open lane.

### Where to NOT fight
- "AC repair near me" Google non-brand at $149+/lead in saturated metros — only run if client has a great LSA setup AND a fast call-handling operation. Otherwise it's a money pit.

---

## 5. The 2026 trends that change creative

### A. The 25C tax-credit cliff (federal heat-pump credit gone)
Per [ACDirect](https://www.acdirect.com/blog/federal-hvac-tax-credits-2026/) and [Rewiring America](https://homes.rewiringamerica.org/federal-incentives/25c-heat-pump-tax-credits): the **25C credit (up to $2,000 on heat pumps) expired Dec 31, 2025**. Anything installed in 2026 or later does **not** qualify. The 2025-installed credits can still be claimed in 2026 tax season but require a 17-character PIN for property in service Jan 1, 2026+.

**What's still available**:
- **25D Geothermal credit**: 30%, no dollar cap, active through 2032
- **HEEHRA point-of-sale rebates**: state-administered, up to $8K heat pump for income-qualified (<150% AMI). Rollout uneven by state.
- **HOMES program**: performance-based, $2-8K depending on energy savings achieved.
- **State + utility rebates**: Mass Save ($1,250-10,000+ for oil/propane displacers), Colorado RENU + Xcel, NY Clean Heat, etc. ([DSIRE](https://www.dsireusa.org/) is the canonical lookup).

**Creative implication**: stop running "30% federal heat pump tax credit!" hooks — they're false in 2026. Replace with **state-specific rebate hooks** ("Massachusetts homeowners: Mass Save still pays $10K for heat pumps when you replace oil heat — here's how it works").

### B. R-410A → A2L (R-32 / R-454B) refrigerant transition — biggest since R-22
Per [Trane](https://www.trane.com/residential/en/resources/glossary/what-is-r454b-refrigerant/), [Johnson Controls](https://www.johnsoncontrols.com/navigating-the-refrigerant-transition):

- All new residential equipment manufactured after Jan 1 2025 and **installed after Jan 1 2026** must use refrigerants with GWP <700.
- Two replacements: **R-32** (single component, GWP 675, common in mini-splits) and **R-454B** (blend, GWP 466, dominant in ducted systems).
- Both are **A2L "mildly flammable"** — UL 60335-2-40 now requires built-in leak-detection sensors that auto-shut-down the system on detection.
- **Existing R-410A systems remain legal** to run and service. Refrigerant prices climbing 15-25% spring→summer ([HVAC Know It All](https://hvacknowitall.com/blog/2026-hvac-market-correction-survival-guide-for-techs-and-contractors)).
- **Not a drop-in retrofit** — R-454B replacement requires new equipment, not a swap.

**Creative implication**: huge homeowner confusion = huge content opportunity. "What R-454B means for your AC repair bill," "Should you replace before A2L? (real answer)," "The 'mildly flammable' refrigerant question, answered in 60 seconds" — all save-bait, all build trust + pipeline.

### C. Smart thermostat + IAQ bundling
- 57% of homeowners rate IAQ = energy efficiency in importance ([JBWarranties](https://blog.jbwarranties.com/commercial-hvac-trends-2026)).
- Avg homeowner IAQ spend: **$800 (+25% vs 2019)**.
- MERV 13+ filtration, UV-C germicidal, ERV, smart-thermostat-triggered filtration cycles all bundle into install — IAQ + ERV add-ons increase ticket size on every commercial install AND open recurring filter contracts.
- Subscription filter delivery (paired with Nest/Ecobee alerts) is a structural recurring-revenue lever most contractors haven't deployed.

**Creative implication**: lead with **health language** ("dust, allergies, wildfire smoke, sleep, humidity") not specs. Show coil mold, dirty filters, MERV samples on camera. The "Does your AC smell like dirty socks?" hook ([UpFrog](https://upfrog.com/social-media-ads-for-hvac-contractors-the-2026-playbook-for-dominating-your-local-market/)) is doing real work for real contractors.

### D. AI-driven instant quoting + payment-fit selling
2026 ACHRNews trend: contractors are migrating from "lump sum + nervous handshake" to **instant proposals with payment-fit options at the truck**. Buyers evaluate fit-to-monthly, not total. Financing-explainer ads outperform discount-led ads by wide margins on Persona B.

---

## 6. CPL benchmarks 2026 (concrete numbers for budget planning)

Synthesized from [SearchLight Digital ($14.9M Google spend, Jan 2026)](https://searchlightdigital.io/what-is-a-good-cost-per-lead-for-hvac-google-ads/), [WebFX](https://www.webfx.com/blog/home-services/hvac-marketing-benchmarks/), [Sotros](https://sotrosinfotech.com/blog/average-cost-per-lead-facebook-ads-benchmarks/), [DUO Digital](https://goduo.co/blog/hvac-marketing-benchmarks-2026/), [Service Line Pro](https://servicelinepro.com/hvac-marketing-budget-2026/), [LocaliQ](https://localiq.com/blog/home-services-advertising-benchmarks/):

| Channel | CPL Range | Notes |
|---|---|---|
| **Google Search — Branded** | $34 | Cheapest, low volume, indicator of brand health |
| **Google Search — Non-branded** | **$149 median** | Primary acquisition; ~80% of spend lives here |
| **Google Search — Heating repair (line-segmented)** | $144 | Service-line segmentation cuts blended CPL 15-25% |
| **Google Search — General HVAC blended** | $198 | What you get if you don't segment |
| **Google Performance Max** | $72 | Mid-range, opaque attribution |
| **Google LSA** | **$25-75** ($75-150 in some metros) | Pay-per-validated-lead; ~6-7% disputed/credited; ~90% phone calls |
| **Meta Lead Form (HVAC vertical)** | **$35-90** | Reported avg $35; lower close rate (~10% reported) means $900 CAC at 10% close |
| **Meta — Pre-season $79 tune-up hook** | -25% CPL vs generic | Per LeadDuo seasonal data |
| **TikTok Lead Gen / Spark Ads** | **$25-70 (extrapolated from kitchen)** | HVAC-specific not yet broadly published; Persona B + C demos |
| **Industry blended (all channels)** | ~$153 | Use as sanity-check ceiling |

### Realistic monthly budget split for an HVAC client

- **$2,000-3,500 Google LSA** (best CAC, capped lead volume per market)
- **$2,000-4,000 Google Search** (capture demand on non-brand emergency + replacement keywords; segmented service lines)
- **$1,500-3,000 Meta** (pre-season tune-up offers Q2/Q4, financing-explainer Persona B retargeting)
- **$0-1,500 TikTok** (organic-led; paid only on top-performing organic Spark Ads)
- **$0 organic content** (lab-produced, posted 4-7×/wk to TikTok + IG + YouTube Shorts)

**Total**: $5.5K-12K/month. Expected: 60-200 valid leads/month at this mix.

### Rule of thumb on the conversion math
$90 CPL × 10% close = **$900 CAC**. Membership LTV $250/yr × 4-yr retention = $1,000 base + replacement event ($18K @ avg 25% gross margin = $4,500 gross profit) = **$5,500+ LTV** if you actually convert the emergency lead → membership. Without that conversion you're at <2:1 LTV:CAC. Membership is the only thing that makes paid HVAC actually profitable at scale.

---

## 7. The 8 hook patterns winning in 2026 (HVAC-specific)

Mined from real creators, ad-library scans, and operator-publication syntheses. Each pattern includes: example phrasing → existing YAML framework it maps to.

### A. Tech-on-camera "Here's why your X is doing Y" (parasocial trust)
> "Does your AC smell like dirty socks? Here's why." → cuts to dirty coil, mold, health risk explanation.

The dominant 2026 pattern. Builds parasocial trust so when the tech knocks on the door the homeowner already feels they know him ([UpFrog playbook](https://upfrog.com/social-media-ads-for-hvac-contractors-the-2026-playbook-for-dominating-your-local-market/)). Lead tech on camera, 30-60s, problem reveal → health stake → soft CTA. Maps to → `kitchen-mistake-reveal.yaml` pattern (build new HVAC variant: `hvac-furnace-mistake-reveal.yaml`).

### B. Same-day availability flex (emergency)
> "It's 96° in [city]. We're answering. 17 minutes to your zip."

Persona A only. Show real techs in real trucks. Geofenced. Maps to → `pas-ad.yaml` (problem/agitate/solution structure).

### C. The $29K quote teardown (trust + saves)
> "A homeowner just got quoted $29,000 for a furnace + AC. Here's what they should have asked."

Direct response to the [r/HVACAdvice pattern](https://www.thecooldown.com/green-home/reddit-hvac-installation-quote-homeowner/). Builds enormous trust. Save-bait. Maps to → `listicle-shock-reveal.yaml`.

### D. Cost-breakdown / financing transparency (Persona B)
> "A new HVAC system in 2026: $18,000 - $35,000. Here's exactly what drives the price." → on-screen breakdown of equipment / labor / refrigerant / ductwork / IAQ add-ons.

Disarms the #1 Persona B objection (sticker shock). Maps to → `cost-breakdown.yaml` (already validated by [dreamhomerenosyyc case study](case-study-dreamhomerenosyyc-2026.md)).

### E. Pre-season tune-up offer (seasonal scarcity)
> "Pre-summer AC tune-up: $79. We do 12 of these a day. Slots fill 9 days out."

Q2 + Q4 deployable. -25% CPL vs generic per LeadDuo. Maps to → `proof-stack.yaml` (offer + scarcity + proof).

### F. The R-454B / A2L explainer (educational save-bait)
> "Your AC's refrigerant is being phased out. Here's what that means for your repair bill."

Hot 2026 topic, near-zero competition, builds "smart-contractor" positioning. Maps to → new `hvac-refrigerant-explainer` variant of `kitchen-mistake-reveal.yaml`.

### G. Heat-pump rebate specifically by state
> "Massachusetts homeowners: Mass Save still pays $10,000 to swap your oil heat to a heat pump. Here's the application."

Deeply local, very high intent. Different copy per state. Maps to → new `hvac-heat-pump-rebate.yaml`.

### H. IAQ health-language hook (white space)
> "Wildfire smoke season is back. Your filter isn't catching it. Here's the upgrade your HVAC actually needs."

Health-language > spec-language. Coil mold, MERV-13 visual, smart-thermostat trigger. Maps to → new `hvac-indoor-air-quality.yaml`.

### Bonus I — "Day in the life" (recruiting + brand)
> POV tech walks into call, diagnoses, fixes. Show real work, real people.

Drives recruiting funnel (HVAC industry has a labor crisis) AND parasocial brand. Mr. Fat Cheeto (877K followers, 23.1M likes, [@mrfatcheeto](https://www.tiktok.com/@mrfatcheeto)) built his entire brand on this. Maps to → `monologue.yaml` or `hook-story.yaml`.

### Bonus J — Contrarian "Don't replace yet" (long-game trust)
> "Three things to check before you spend $25K replacing your furnace."

Counter-positioning. Builds trust by saving the homeowner money. Most ads push, this one pulls. High save rate. Maps to → `kitchen-mistake-reveal.yaml` variant.

---

## 8. Real creators to study (with verified handles)

Don't invent — copy what's proven. The HVAC creator economy is real and active in 2026.

| Creator | Handle | Following | Why study |
|---|---|---|---|
| **Mr. Fat Cheeto** (Trent Parker) | [@mrfatcheeto](https://www.tiktok.com/@mrfatcheeto) (TikTok) | **877K / 23.1M likes** | Comedy + relatable HVAC reveals. 14.6M-view pinned video. Best for tone calibration on low-fi short-form. |
| **HVAC Tactical** (Ben Poole) | @hvactactical (IG primary) | Industry-leading | Strategic / "trade media" tier. Run the annual HVAC Tactical Awards. Gen Z is 35-40% of audience. |
| **AC Service Tech** (Craig Migliaccio) | @acservicetech (TikTok + IG + YT) | Multi-platform educational | Best technical-tutorial pattern. 2023 HVAC Tactical Influencer of the Year. |
| **Jan The Man** | [@jantheman____](https://www.tiktok.com/@jantheman____) | 171.5K | Top general HVAC TikTok creator, learning-led content |
| **Casey C** | [@caseyc650](https://www.tiktok.com/@caseyc650) | 159.3K | High-engagement HVAC content |
| **DIY HVAC Guy** | [@diy.hvac.guy](https://www.tiktok.com/@diy.hvac.guy) | 105K | DIYer-targeted — model for reaching Persona C / lookalike of Persona B |
| **HVAC Know It All** | [@hvacknowitall](https://www.tiktok.com/@hvacknowitall) | 60.2K / 763K likes | Tool reviews + troubleshooting; great B-roll style reference |
| **Jennifer Manzo / HVA-Chicks** | @hvachicksjennifer | Industry | Educator / community-builder; voice-of-trust pattern |
| **HVACR Videos** (Chris Stephens) | YT primary | Multi-decade tech | Long-form authority play; clip down for shorts |
| **Mr. Air Repair** | TikTok | Local Detroit | Best example of *local* HVAC TikTok done right — "POV: your furnace dies in Michigan winter" pattern, geo-specific |

**Reverse-engineering** them via Foreplay ($49/mo) or Modash gets you 80% of the swipe file in an hour. Build a `lab/swipe.py` job that ingests their last 30 days of posts → tags by hook pattern → ranks by engagement velocity.

Sources: [ServiceTitan top 20](https://www.servicetitan.com/blog/hvac-influencers), [Feedspot top 25](https://creators.feedspot.com/hvac_tiktok_influencers/), [Modash HVAC TikTok](https://www.modash.io/find-influencers/tiktok/hvac), [ACHRNews on HVACR creators](https://www.achrnews.com/articles/165741-from-jobsite-to-instagram-how-hvacr-influencers-are-recruiting-gen-z).

---

## 9. The 6 frameworks to build (concrete YAML scaffolds)

Drop into `frameworks/`. Each is a 5-beat scaffold matching existing patterns.

### 1. `hvac-emergency-call.yaml` — same-day availability (Persona A)
> Beat 1 (3s) HOOK — "It's 96° in [city]. Your AC just died. Now what?"
> Beat 2 (4s) AGITATE — Sweat / kid / dog visual; "Most companies will book you in 4 days."
> Beat 3 (5s) PROOF — Tech in branded truck pulling up; on-screen "17 minutes to your zip"
> Beat 4 (5s) DEMO — Quick fix POV, system kicks on, family sigh of relief
> Beat 5 (3s) CTA — "Call now. We answer 24/7. [Phone] · [License #]"

Maps to: PAS structure. Use Q3 (AC) + Q1 (furnace variant). Map to existing `pas-ad.yaml` plus `hvac-emergency-call.yaml` for HVAC-specific fields (zip, license, season).

### 2. `hvac-heat-pump-rebate.yaml` — state rebate explainer (Persona B)
> Beat 1 (3s) HOOK — "[State] homeowners: you can still get $10,000 to swap your oil/gas heat to a heat pump."
> Beat 2 (5s) CONTEXT — "The federal credit is gone. But [State Program] is still funding."
> Beat 3 (8s) DEMO — On-screen: program name + cap + income tier
> Beat 4 (5s) PROOF — "[Customer Name] in [City] got $X back. Here's how."
> Beat 5 (3s) CTA — "Free heat-pump consult. Link in bio."

Critical: **state-by-state copy variants**. Mass Save, Xcel, NY Clean Heat, etc. The lab generates 1 framework × N state copies via templating in render pipeline.

### 3. `hvac-maintenance-contract.yaml` — membership offer (Persona C / post-touchpoint)
> Beat 1 (3s) HOOK — "$19/month. Two visits a year. We call you."
> Beat 2 (5s) CONTRAST — "Most homeowners forget tune-ups → 40-60% more emergency calls"
> Beat 3 (8s) DEMO — Membership-card animation, value stack on screen
> Beat 4 (5s) PROOF — "[Customer] caught a $4K issue with a $19 visit"
> Beat 5 (3s) CTA — "Lock your slot — link in bio. Cancel anytime."

This is the **white-space framework**. Ship FIRST. Pair with retargeting on emergency-call leads from past 90 days.

### 4. `hvac-furnace-mistake-reveal.yaml` — top-funnel save-bait (DIY-curious)
> Beat 1 (2s) HOOK — "5 mistakes that wreck a furnace replacement."
> Beat 2 (5s) Mistake 1 — "Sizing by square foot only — Manual J or it's wrong"
> Beat 3 (5s) Mistake 2 — "Skipping ductwork inspection — 30% efficiency loss"
> Beat 4 (5s) Mistake 3 — "Trusting an over-the-phone quote — $5K+ swing"
> Beat 5 (3s) HOOK — "Mistakes 4 & 5 in our free guide. Comment 'GUIDE'."

Lead-magnet ad, not a sales ad. Cheap to produce, high saves, builds remarketing pool. Maps to → `kitchen-mistake-reveal.yaml` (HVAC variant).

### 5. `hvac-ac-summer-prep.yaml` — pre-season tune-up offer (Persona C, Q2)
> Beat 1 (3s) HOOK — "Summer's 6 weeks out. Here's what your AC needs before it hits 95°."
> Beat 2 (5s) PROBLEM — Capacitor/contactor failures shown; "These are 90% of our July emergency calls."
> Beat 3 (6s) OFFER — On-screen: "$79 Pre-Season Tune-Up · Limited slots"
> Beat 4 (4s) PROOF — "We did 1,200 of these last spring. 72% of issues caught."
> Beat 5 (3s) CTA — "Book before [date]. Link in bio."

Q2 deploy. Mirror at Q4 with `hvac-furnace-fall-prep` variant. -25% CPL on this hook structure per LeadDuo.

### 6. `hvac-indoor-air-quality.yaml` — IAQ health-language upsell (white space)
> Beat 1 (3s) HOOK — "Wildfire smoke is in your house. Your filter isn't catching it."
> Beat 2 (6s) PROBLEM — Show coil mold + MERV filter comparison side-by-side
> Beat 3 (6s) SOLUTION — MERV 13 + UV-C lamp install timelapse; smart-thermostat trigger
> Beat 4 (4s) PROOF — Air-quality monitor reading drops on screen
> Beat 5 (3s) CTA — "Free IAQ assessment. Link in bio."

Lead with health, never specs. Coil mold visual is the conversion pivot.

---

## 10. Recommended next-render queue (10 tests)

For the lab to validate HVAC-specific patterns. Approximate cost: ~280-330 cr.

| # | Framework | Hook | Model | Duration | ~Cost |
|---|---|---|---|---|---|
| 1 | `hvac-emergency-call.yaml` | "It's 96° in [city]. Your AC just died. Now what?" | veo3_1 | 8s | 22 |
| 2 | `hvac-emergency-call.yaml` | "Furnace out at 11pm. We're already in your driveway." | kling3_0 | 6s | ~17 |
| 3 | `hvac-heat-pump-rebate.yaml` | "Massachusetts homeowners: $10K to swap oil heat" | veo3_1 | 12s | ~33 |
| 4 | `hvac-maintenance-contract.yaml` | "$19/month. Two visits. We call you." | veo3_1 | 8s | 22 |
| 5 | `hvac-maintenance-contract.yaml` | "We caught a $4,000 issue with a $19 visit." | seedance1_5 | 6s | ~15 |
| 6 | `hvac-furnace-mistake-reveal.yaml` | "5 mistakes that wreck a furnace replacement." | veo3_1_lite | 8s | ~15 |
| 7 | `hvac-furnace-mistake-reveal.yaml` | "A homeowner just got quoted $29K. Here's what they missed." | veo3_1 | 10s | ~28 |
| 8 | `hvac-ac-summer-prep.yaml` | "Summer's 6 weeks out. Here's what your AC needs." | veo3_1 | 8s | 22 |
| 9 | `hvac-indoor-air-quality.yaml` | "Wildfire smoke is in your house. Your filter isn't catching it." | veo3_1 | 8s | 22 |
| 10 | `hvac-indoor-air-quality.yaml` | "Does your AC smell like dirty socks? Here's why." | kling3_0 | 6s | ~17 |

**Total queue**: ~213 cr direct + 50-80 cr for `lab/compare.py` cross-model A/B on the top 2 = **~280-330 cr**.

After rating in `gallery_index.py`, winners feed `prompts/genres/hvac.md` (new genre file) with locked pattern templates per persona + season.

---

## 11. What to add to the lab (concrete additions)

### New files
```text
frameworks/hvac-emergency-call.yaml             ← from §9 above
frameworks/hvac-heat-pump-rebate.yaml
frameworks/hvac-maintenance-contract.yaml
frameworks/hvac-furnace-mistake-reveal.yaml
frameworks/hvac-ac-summer-prep.yaml
frameworks/hvac-indoor-air-quality.yaml
prompts/genres/hvac.md                          ← niche genre file (mirrors kitchen-remodeling.md pattern)
prompts/ad-hooks/hvac-persona-bank.md           ← persona-segmented hooks per §7 patterns
prompts/ad-hooks/hvac-state-rebate-bank.md      ← state-specific rebate copy variants (MA, CO, NY, CA, OR, WA)
notes/legal/hvac-license-disclosure-checklist.md ← per-state compliance card (CSLB, TDLR, LSLBC)
```

### Schema additions to render-NNN.json (when intended_use=hvac)
```json
{
  "vertical": "hvac",
  "sub_niche": "emergency | replacement | maintenance | heat-pump | iaq | mini-split",
  "persona": "emergency-buyer | replacement-planner | maintenance-lapper",
  "season_target": "Q1 | Q2 | Q3 | Q4 | year-round",
  "compliance_checks": {
    "state_license_number_overlay": false,
    "exact_business_name_match": false,
    "scope_in_advertised_class": false,
    "financing_apr_disclaimer_if_offered": false,
    "rebate_copy_state_specific": false,
    "ira_25c_claims_removed": false,
    "aigc_disclosure_applied": false
  }
}
```

`gallery_index.py` flags any HVAC render where any compliance check is `false` with a 🚨 badge and refuses to graduate it. **Critical**: the `ira_25c_claims_removed` check exists because old swipe-file ads still use "30% federal heat-pump credit!" copy that's now inaccurate.

---

## 12. Anti-patterns to avoid (this saves money)

- **"30% federal heat-pump tax credit!"** — **WRONG IN 2026.** 25C expired Dec 31 2025. Use state rebates only. Ad accounts that keep this claim risk Meta MARS / TikTok policy strikes.
- **Polished corporate stock-footage ad** — same loss as kitchen. Beats $500 phone-shot UGC by zero margin. Mr. Fat Cheeto's $0-budget shop wins against agency-produced reels every test we've seen.
- **Generic "Call for a Quote" CTA** — beaten by every offer-led CTA. Use $79 tune-up, free 3D consult, free heat-pump assessment, $19 membership offer.
- **"AC repair near me" Google Search at $149+ CPL** without a fast call-handling op — money pit. ~41% of HVAC leads go uncontacted at the avg shop ([AgentZap](https://agentzap.ai/blog/hvac-phone-statistics)). If your client can't answer the phone in <30s, don't run this channel.
- **Ignoring the seasonal calendar** — running the same evergreen ad in Jan and Jul gets 4× worse CPL than rotating per-quarter offers.
- **No license number overlay** in California / Texas / Louisiana TikTok ads — first-offense civil penalties $100-$1,000, repeat → suspension. Add `[License #]` to caption + on-screen text **always**.
- **Refrigerant-confusion hooks that lie** — "R-410A is illegal!" is FALSE. R-410A equipment remains legal to run and service. False scarcity gets reported.
- **First spoken word "Hey" or "So"** — instant scroll. Start mid-thought.
- **Cross-posting WITH watermarks** — 30-50% reach penalty (Wave 3 finding from kitchen research).
- **Membership offers buried at the truck only** — almost no contractors run dedicated membership ads. Running zero is leaving the highest-LTV play on the table.
- **Hiding pricing on replacements entirely** — 2026 ACHRNews data shows transparency outperforms; show the $18-35K range publicly, then frame as monthly payment.
- **Single hook with no A/B** — hook variance is 300%+ on HVAC creative; 1 variant ≠ a test.

---

## 13. The 5 takeaways

1. **HVAC is THREE businesses sharing a truck**: emergency repair (acquisition), replacement (margin), maintenance (LTV). Build all three creative arcs. Never blur them.
2. **Maintenance contracts are the white-space play**. Lowest saturation, highest LTV-to-CAC, the only thing that turns paid-HVAC into a profitable channel at scale. Almost no contractor runs dedicated membership ads.
3. **The 2026 regulatory shocks change creative**: 25C federal heat-pump credit is **gone** (use state rebates only); R-410A → A2L (R-32 / R-454B) is the biggest refrigerant transition since R-22. Both are content goldmines because homeowner confusion is at all-time highs.
4. **Trust is the actual product**. r/HVACAdvice posts about $29K quotes and "bogus" upsells are constant. Hook patterns that lean into "what your contractor doesn't want you to know" earn saves and build organic distribution faster than any product hook.
5. **CPL math only works when emergency leads convert to memberships**. $90 CPL × 10% close = $900 CAC. Without membership conversion: <2:1 LTV. With: 6:1+. Membership is the lever. Build the framework first.

---

## 14. Sources

### Market data + TAM
- [BDR — HVAC Industry Trends 2026](https://www.bdrco.com/blog/hvac-industry-trends/)
- [Oxmaint — HVAC Market Size & Growth Forecast 2026](https://oxmaint.com/industries/hvac/hvac-market-size-growth-forecast-2026-global-analysis)
- [Grand View Research — HVAC Systems Market](https://www.grandviewresearch.com/industry-analysis/hvac-equipment-industry)
- [Global Market Insights — HVAC Market 2026-2035](https://www.gminsights.com/industry-analysis/hvac-market)
- [Mordor Intelligence — Commercial HVAC Outlook to 2031](https://www.mordorintelligence.com/industry-reports/commercial-hvac-market)
- [ServiceTitan — HVAC Statistics 2026](https://www.servicetitan.com/blog/hvac-statistics)

### Buyer journey + decision-making
- [HVAC Calculator Hub — Months to Buy 2026](https://hvaccalculatorhub.com/blog/proven-months-to-buy-an-hvac-system-in-2026-guide)
- [Minyona — HVAC Lead Generation 2026](https://minyona.com/blog/hvac-lead-generation)
- [ACHRNews — Planning for 2026 Pricing & Payments](https://www.achrnews.com/articles/165669-planning-for-2026-how-hvac-contractors-are-rethinking-pricing-payments-and-the-buying-experience)
- [r/HVACAdvice — $29K quote teardown (Feb 2026)](https://www.thecooldown.com/green-home/reddit-hvac-installation-quote-homeowner/)
- [r/HVACAdvice — heat pump "bogus" complexity (Mar 2026)](https://www.thecooldown.com/green-home/homeowner-hvac-renovation-advice-complex-suggestions/)
- [r/HVACAdvice — $33K Austin quote](https://www.thecooldown.com/green-business/installing-hvac-system-discount-energy/)
- [HVAC Know It All — 2026 Market Correction](https://hvacknowitall.com/blog/2026-hvac-market-correction-survival-guide-for-techs-and-contractors)

### CPL + ad benchmarks
- [SearchLight Digital — HVAC Google Ads CPL 2026](https://searchlightdigital.io/what-is-a-good-cost-per-lead-for-hvac-google-ads/)
- [WebFX — 2026 HVAC Marketing Benchmarks](https://www.webfx.com/blog/home-services/hvac-marketing-benchmarks/)
- [DUO Digital — HVAC Marketing Benchmarks 2026](https://goduo.co/blog/hvac-marketing-benchmarks-2026/)
- [Sotros — Facebook CPL 2026 by Industry](https://sotrosinfotech.com/blog/average-cost-per-lead-facebook-ads-benchmarks/)
- [LocaliQ — Home Services Advertising Benchmarks](https://localiq.com/blog/home-services-advertising-benchmarks/)
- [Service Line Pro — HVAC Marketing Budget 2026](https://servicelinepro.com/hvac-marketing-budget-2026/)
- [Front Range Momentum — Q1 2026 CPL National + Denver](https://www.frontrangemomentum.com/post/updatedcostperleadhvacplumberelectrician)
- [PPC Chief — Avg CPC HVAC 2026 ($9.12)](https://ppcchief.com/google-ads-cost/hvac)
- [Schulze Creative — 2026 Google Ads Stats for HVAC](https://www.schulzecreativellc.com/blog/2026-google-ads-statistics-for-hvac-businesses)

### Tax credits + rebates (25C cliff, HEEHRA, state programs)
- [ACDirect — Federal Tax Credits for HVAC 2026](https://www.acdirect.com/blog/federal-hvac-tax-credits-2026/)
- [Rewiring America — 25C Heat Pump Tax Credits](https://homes.rewiringamerica.org/federal-incentives/25c-heat-pump-tax-credits)
- [Mitsubishi Electric HVAC — IRA Tax Credits 2025](https://www.mitsubishicomfort.com/inflation-reduction-act)
- [Bosch — IRA Guide HVAC Tax Credits & Rebates](https://www.bosch-homecomfort.com/us/en/residential/knowledge/tax-credits-rebates/inflation-reduction-act/)
- [HomeCostLab — Energy Efficiency Tax Credits & Rebates 2026](https://www.homecostlab.com/guides/energy-efficiency-tax-credits-2026/)
- [ACDirect — State HVAC Rebates 2026](https://www.acdirect.com/blog/state-hvac-rebates-2026/)
- [ENERGY STAR — Air Source Heat Pumps Tax Credit](https://www.energystar.gov/about/federal-tax-credits/air-source-heat-pumps)

### Refrigerant transition (R-454B / R-32 / A2L)
- [Trane — What is R-454B](https://www.trane.com/residential/en/resources/glossary/what-is-r454b-refrigerant/)
- [Johnson Controls — Navigating the Refrigerant Transition](https://www.johnsoncontrols.com/navigating-the-refrigerant-transition)
- [Bosch — A2L R-454B Refrigerant Change Guide](https://www.bosch-homecomfort.com/us/en/residential/knowledge/a2l-refrigerant-change-guide/)
- [Imperial AC Supply — R-32 vs R-454B 2026](https://imperialacsupply.com/r-32-vs-r-454b-refrigerants-in-2026-what-contractors-and-homeowners-need-to-know/)
- [Too Cool Air — A2L Refrigerant Transition Homeowner Guide](https://toocoolair.com/learning-center/a2l-refrigerant-transition-2026-homeowner-guide)
- [iFactoryApp — R-454B Maintenance Team Guide](https://ifactoryapp.com/industries/hvac/r-454b-refrigerant-transition-guide-hvac-maintenance)

### IAQ + smart thermostat upsell
- [JBWarranties — Commercial HVAC Trends 2026](https://blog.jbwarranties.com/commercial-hvac-trends-2026)
- [ECCO Supply — Top HVAC Trends 2026](https://eccosupply.com/hvac-guides/top-hvac-trends-homeowners-will-ask-about-in-2026/)
- [IndexBox — Smart Home Refillable IAQ Filters Forecast](https://www.indexbox.io/blog/smart-home-refillable-iaq-air-filters-market-forecast-points-higher-toward-2035-driven-by-health-conscious-consumers/)
- [Business Research Insights — IAQ Market 2026-2035](https://www.businessresearchinsights.com/market-reports/indoor-air-quality-market-109517)
- [LennoxPros — HVAC Indoor Air Quality](https://m.lennoxpros.com/hvac-indoor-air-quality)
- [Budget Heating — Future of HVAC 2026](https://www.budgetheating.com/future-of-hvac-trends-homeowners-should-watch/)

### Seasonality + cash flow
- [Samsara — The Real Peak Season for HVAC](https://www.samsara.com/blog/peak-season-for-hvac)
- [BDR — Maintenance Scheduling to Control Seasonality](https://www.bdrco.com/blog/hvac-maintenance-scheduling/)
- [Steph's Books — HVAC 12-Month Survival Guide](https://stephsbooks.com/blog/hvac-seasonal-cash-flow)
- [WebFX — Seasonal Search Shifts](https://www.webfx.com/blog/home-services/seasonal-search-trends/)
- [AgentZap — HVAC Phone Statistics 2026](https://agentzap.ai/blog/hvac-phone-statistics)

### Maintenance contracts + LTV
- [BDR — Grow HVAC Service Agreements 2026](https://www.bdrco.com/blog/hvac-service-agreements/)
- [ServiceTitan — HVAC Service Contracts Guide 2026](https://www.servicetitan.com/blog/hvac-service-contracts)
- [LeadDuo — HVAC Maintenance Agreement Template 2026](https://www.leadduo.io/en/blog/hvac-maintenance-agreement-template-2026)
- [HouseCall Pro — 2026 HVAC Pricing Guide](https://www.housecallpro.com/resources/how-to-price-hvac-services/)
- [NetRocket — HVAC Marketing Benchmarks 2026](https://netrocket.pro/blog/hvac-marketing-benchmarks/)
- [ServiceAgent — HVAC Service Contract 2026](https://serviceagent.ai/blogs/hvac-service-contract/)

### Creators + influencers
- [Feedspot — Top 25 HVAC TikTok Influencers 2026](https://creators.feedspot.com/hvac_tiktok_influencers/)
- [ServiceTitan — Top 20 HVAC Influencers 2026](https://www.servicetitan.com/blog/hvac-influencers)
- [Modash — Top 20 HVAC TikTokers Mar 2026](https://www.modash.io/find-influencers/tiktok/hvac)
- [ACHR News — From Jobsite to Instagram (Recruiting Gen Z)](https://www.achrnews.com/articles/165741-from-jobsite-to-instagram-how-hvacr-influencers-are-recruiting-gen-z)
- [LokalHQ — Top HVAC Influencers](https://lokalhq.com/blog/hvac-influencers/)
- [FieldPulse — 5 HVAC Content Creators](https://www.fieldpulse.com/resources/blog/hvac-content-creators)
- [Hook Agency — HVAC Influencers 15 Top Creators](https://hookagency.com/blog/hvac-influencers/)

### Hook patterns + ad copy
- [UpFrog — Social Media Ads for HVAC 2026 Playbook](https://upfrog.com/social-media-ads-for-hvac-contractors-the-2026-playbook-for-dominating-your-local-market/)
- [LeadDuo — Summer HVAC Ads 2026 (10 Campaigns + Copy)](https://www.leadduo.io/en/blog/summer-hvac-ads-2026)
- [InvoiceFly — HVAC Ads 10+ Examples](https://invoicefly.com/academy/hvac-ads/)
- [RSGonzales — HVAC TikTok Marketing Guide](https://rsgonzales.com/blog/hvac-tik-tok-marketing/)
- [Marketing LTB — Best HVAC TikTok Ads Agencies](https://marketingltb.com/blog/agency/best-tiktok-ads-agencies-for-hvac-companies/)

### Compliance + licensing
- [ServiceTitan — California HVAC License Guide 2026](https://www.servicetitan.com/licensing/hvac/california)
- [ServiceTitan — Texas HVAC License Guide 2026](https://www.servicetitan.com/licensing/hvac/texas)
- [SuretyNow — CSLB Advertising Guidelines](https://suretynow.com/post/cslb-advertising-guidelines-for-california-contractors)
- [Budget Heating — Louisiana HVAC Regulatory Oversight 2026](https://www.budgetheating.com/blog/louisiana-hvac-regulatory-oversight-complete-guide/)
- [Contractor Licensing Schools — Trade Scope Limits](https://contractorslicensingschools.com/blog/how-trade-scope-limits-affect-marketing-claims/)

---

## Handle verification provenance (2026-05-10)

Three TikTok handles previously cited in this dossier — `@hvacshop`, `@ductdiagnostic`, `@hvac_papa` — were **fabricated and confirmed absent** from Feedspot Top-25 / ServiceTitan / Hook Agency creator lists. See [handle-verification-2026-05-10.md](handle-verification-2026-05-10.md). Verified substitutes: `@jantheman____` (171.5K), `@jjackowhvac` (145.7K), `@diy.hvac.guy` (105K), `@hvacknowitall` (60.2K), `@that_dumb_hvac_guy` (display name "Big papa"). Future regenerations must source new handles from authoritative creator indexes — never from memory.
