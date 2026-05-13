# HVAC Persona-Segmented Hook Bank — 2026

> Five distinct buyer personas drive HVAC creative. Each has a different trigger, timeline, and decision block — hooks that convert for one persona actively repel another. Emergency callers need availability signals, not education. Replacement planners need transparency, not urgency. This bank gives each persona its own hook set, framework mapping, and channel recommendation. Use with `lab/batch.py --hooks-file prompts/ad-hooks/hvac-persona-bank.md`. Reference `hvac-state-rebate-bank.md` for state-specific heat-pump copy (Persona 4).

---

## Persona 1: Emergency Repair Caller

**Trigger**: Total system failure during peak season — no AC in summer, no heat in winter.
**JTBD**: Get the system back on before the family suffers tonight.
**Block**: Fear of waiting days; not knowing who to trust at 11pm; assumption that "everyone is booked."
**Decision lag**: 0-72 hours. Usually under 24h. Whoever answers first wins.
**Best framework**: `hvac-emergency-call.yaml` (PAS structure, 5 beats, 20s)
**Best channel**: Google LSA ($25-75/lead), Google Search exact-match "ac/furnace repair near me", Meta same-day retargeting on local audiences. Season-dependent: Q1/Q4 = furnace variant; Q3 = AC variant.

**Hooks**:

1. It is 97 degrees in [city] right now and your AC just died — we are answering calls and 17 minutes from your zip.
2. Furnace out at 11pm in [city] — we are already in your driveway before midnight.
3. Most HVAC companies will book you in 4 days — we have three trucks available today and we are not going home until yours is fixed.
4. No heat, no sleep, no waiting — here is our direct number and we answer on the first ring 24/7.
5. Your neighbor called us at 2am last January and we were there by 3:15 — same number, same promise.

---

## Persona 2: Replacement Planner

**Trigger**: Repeated repair quotes piling up, utility bill creeping 25%+ year-over-year, agent recommendation before listing, or a friend's recent replacement conversation.
**JTBD**: Replace the aging system confidently without getting taken by a $29K quote.
**Block**: Sticker shock ($8K-35K decision feels money-conversation-grade); fear of overpaying; spouse alignment required; don't know what drives the price.
**Decision lag**: 2-12 weeks. Gathers 3 bids. Evaluates on monthly payment fit, not total cost (2026 ACHRNews data).
**Best framework**: `hvac-furnace-mistake-reveal.yaml` (top-funnel save-bait) + cost-breakdown beat structure.
**Best channel**: TikTok + Reels top-of-funnel, Meta lead form retargeting, Google Search non-branded ($149 median CPL — only run with fast call-handling).

**Hooks**:

1. A homeowner just got quoted $29,000 for a furnace and AC — here are the five questions they should have asked before signing.
2. Your 18-year-old furnace is costing you roughly $1,800 more per year than a 2026 system — here is the actual math.
3. A new HVAC system in 2026 costs $8,000 to $35,000 — here is exactly what drives the price and what you can negotiate.
4. Three things to check before you spend $25,000 replacing your system — number two saves most homeowners the replacement entirely.
5. We show every customer their monthly payment before they see the total — because that is the number that actually matters for most families.

---

## Persona 3: Maintenance Lapper

**Trigger**: Pre-season anxiety — heat wave forecast, neighbor's system failed, vacation coming, or the quiet guilt of skipping last year's tune-up.
**JTBD**: Get the system checked so the season does not become a crisis.
**Block**: Low urgency until something breaks; assumes "it's probably fine"; doesn't know what a tune-up actually covers.
**Decision lag**: 1-2 weeks. Single decision-maker. Scarcity and social proof convert.
**Best framework**: `hvac-ac-summer-prep.yaml` (pre-season tune-up offer, Q2 + Q4 variant). Pair with `hvac-maintenance-contract.yaml` as the post-touchpoint upsell.
**Best channel**: Meta lead form (highest-quality Persona C match), Google LSA, organic Reels. Pre-season Meta hooks deliver -25% CPL vs generic per LeadDuo data.

**Hooks**:

1. Pre-summer AC tune-up slots are filling — last year we ran out in 9 days and spent July doing emergency calls that a $79 visit would have prevented.
2. Capacitors and contactors are responsible for 90% of our July emergency calls — a $79 spring tune-up catches both every time.
3. We do 12 pre-season tune-ups a day — if you want one before summer hits, here is the booking link before they are gone.
4. 19 dollars a month covers two visits a year and we call you — most homeowners forget their tune-up until it is 95 degrees outside.
5. We caught a $4,000 compressor issue on a $79 tune-up last May — the homeowner said it was the best $79 she ever spent.

---

## Persona 4: Heat-Pump Convert

**Trigger**: State rebate program awareness, oil or propane cost fatigue, or A2L/R-454B refrigerant transition content creating a replacement window.
**JTBD**: Replace oil or gas heat with a heat pump without overpaying or navigating rebate paperwork alone.
**Block**: Confusion about what rebates are still valid (federal 25C is gone), skepticism about cold-climate performance, not knowing which contractor to trust with the application.
**Decision lag**: 3-8 weeks. High research intensity. Both spouses involved. Strongly influenced by local peers and online community.
**Best framework**: `hvac-heat-pump-rebate.yaml` (state rebate explainer, 5 beats, 24s — one copy variant per state).
**Best channel**: TikTok educational + Meta lead form with state-specific targeting. See `hvac-state-rebate-bank.md` for state-by-state hook variants (MA, CO, NY, CA, OR, WA, MN).

**Hooks**:

1. The federal heat pump credit expired December 31, 2025 — but Massachusetts, New York, Colorado, and six other states are still paying up to $10,000 to make the swap.
2. Cold-climate heat pumps in 2026 are rated to -13°F — the "it won't work in winter" objection died two product generations ago.
3. Your R-410A system is still legal to run, but every repair is getting more expensive as refrigerant prices climb 15-25% this year — here is the honest replacement math.
4. A homeowner in [city] replaced oil heat with a heat pump, claimed the Mass Save rebate, and cut her heating bill by 40% — here is exactly how she did it.
5. State rebates for heat pumps are first-come first-served and the 2026 budgets are already moving — here is how to check eligibility in 90 seconds.

---

## Persona 5: IAQ / Health-Driven Buyer

**Trigger**: Family member with asthma or allergies, wildfire smoke season, a "dirty socks" smell from the AC, or a technician mentioning mold on the coil.
**JTBD**: Clean the air in the house and stop worrying about what the family is breathing.
**Block**: Doesn't know HVAC has anything to do with air quality; assumes a standard filter is sufficient; no clear entry point (not searching "HVAC" — searching "allergy" or "air purifier").
**Decision lag**: 1-3 weeks once the problem is visible. Single decision-maker. Health stakes accelerate close rate.
**Best framework**: `hvac-indoor-air-quality.yaml` (IAQ health-language upsell, 5 beats, 22s).
**Best channel**: Meta interest targeting (allergy, asthma, wildfire, air quality) + organic Reels. IAQ spend is $800 average (+25% vs 2019) with near-zero saturation in HVAC paid ads.

**Hooks**:

1. Wildfire smoke is in your house right now and your standard filter is not catching it — here is the upgrade that actually works.
2. If your AC smells like dirty socks, that is mold growing on the evaporator coil and it is cycling through your air every time it runs.
3. 57% of homeowners say indoor air quality matters as much as energy efficiency — most HVAC companies have never mentioned it to them.
4. A MERV-13 filter plus a UV-C lamp installation takes two hours and eliminates the allergens, mold spores, and bacteria your current system recirculates.
5. Your smart thermostat can trigger a filtration cycle when outdoor air quality drops below 50 AQI — here is the three-part setup that takes one service call.

---

## Verified creators to swipe (style reference — do not copy verbatim)

| Handle | Followers | Style signal | Best-fit persona |
|---|---|---|---|
| @jantheman____ | 171.5K | Learning-led general HVAC TikTok | Persona 2 + 4 |
| @caseyc650 | 159.3K | High-engagement diagnostic content | Persona 1 + 3 |
| @jjackowhvac | 145.7K | Blue-collar life, trade identity | Persona 1 + 3 |
| @diy.hvac.guy | 105K | DIYer-targeted, Persona C lookalike | Persona 3 + 5 |
| @hvacknowitall | 60.2K | Tool reviews + troubleshooting B-roll | Persona 2 + 4 |
| @that_dumb_hvac_guy | not listed (display: "Big papa") | Comedy + relatable job-site moments | Persona 1 + 3 |
| @tonymormino | 54.8K | Industry commentary, trade credibility | Persona 2 + 4 |
| @hvacjess | 43K | Apprentice POV, authenticity signal | Persona 3 + 5 |

Source: Feedspot Top-25 HVAC TikTok Influencers 2026 + ServiceTitan Top 20 HVAC Influencers 2026 + handle-verification-2026-05-10.md. Do NOT use @hvacshop, @ductdiagnostic, or @hvac_papa — confirmed absent from all authoritative creator indexes.

---

## Cross-references to framework YAMLs

| Persona | Primary framework | Secondary / upsell |
|---|---|---|
| 1 — Emergency Repair Caller | `hvac-emergency-call.yaml` | `hvac-maintenance-contract.yaml` (post-call conversion) |
| 2 — Replacement Planner | `hvac-furnace-mistake-reveal.yaml` | `hvac-ac-summer-prep.yaml` (Q2/Q4 entry) |
| 3 — Maintenance Lapper | `hvac-ac-summer-prep.yaml` | `hvac-maintenance-contract.yaml` |
| 4 — Heat-Pump Convert | `hvac-heat-pump-rebate.yaml` | `hvac-furnace-mistake-reveal.yaml` |
| 5 — IAQ / Health-Driven Buyer | `hvac-indoor-air-quality.yaml` | `hvac-maintenance-contract.yaml` (recurring filter revenue) |

All six frameworks live in `frameworks/`. State-level copy variants for Persona 4 are in `hvac-state-rebate-bank.md`.

---

## Compliance overlay

**Federal 25C — EXPIRED**: The 25C heat-pump tax credit expired December 31, 2025. No 2026 install qualifies. Do not use "federal credit," "30% federal rebate," or "IRA tax credit" in any HVAC hook. Any ad still carrying this language risks Meta MARS and TikTok policy strikes. State rebates (Mass Save, Xcel, NY Clean Heat, TECH Clean CA, Energy Trust OR, WA HEAL Act, Xcel MN) remain valid — reference `hvac-state-rebate-bank.md` for verified caps and program details.

**No medical claims**: IAQ hooks (Persona 5) must use "may help reduce" or "designed to filter" language. Never claim the system treats, prevents, or cures asthma, allergies, or respiratory illness. Health-language hooks are compliant when they describe the product function (MERV rating, UV-C wavelength, AQI trigger), not a medical outcome.

**State license overlay**: California (CSLB C-20), Texas (TDLR-ACR), and Louisiana (LSLBC) require the contractor's license number in TikTok and Meta ad copy — on-screen text and caption. First-offense civil penalties run $100-$1,000; repeat offenses trigger license suspension. Add `[License #]` as on-screen overlay on every geo-targeted render in these states. All other states: check `notes/legal/hvac-license-disclosure-checklist.md`.

**Refrigerant accuracy**: R-410A equipment is legal to run and service. Do not use "R-410A is illegal" or "your refrigerant will be banned" — false scarcity gets reported and policy-flagged. Accurate framing: "new equipment manufactured after Jan 1, 2026 uses A2L refrigerants (R-32 / R-454B) — your existing system can still be serviced."

**Last verified**: 2026-05-10. Re-verify state rebate caps at program-year boundaries (Jan 1 and Jul 1).
