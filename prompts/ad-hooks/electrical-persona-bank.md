# Electrical Persona-Segmented Hook Bank — 2026

> Five distinct buyer segments, 25 hooks total (5 per persona). This bank is the
> `target_persona` reference for all `electrical-*.yaml` frameworks and is loaded
> by `lab/batch.py` for A/B testing. EV-charger 30C hooks (5 deadline-focused) live
> in the companion file `prompts/ad-hooks/electrical-30c-hooks.txt`; generator
> state-specific hooks live in `prompts/ad-hooks/electrical-generator-geo-bank.md`.
> Do not duplicate those — this file provides persona context and complementary hooks.

---

## Persona 1: Service-Call Buyer (outlet trip / breaker failure / commodity repair)

**Trigger**: Something broke today — outlet dead, breaker tripping, flickering lights. Same-day or next-day urgency.
**JTBD**: "Make this scary thing stop right now and tell me it's safe."
**Block**: Fear of price gouging + "can I just reset it myself?" delay.
**Decision lag**: 0-4 hours (same day). Shortest of all four segments.
**Best framework**: none — service-call creative does not convert on Meta at $200 tickets.
**Best channel**: Google LSA only ($25-50 CPL vs $40-70 on Meta). Concede Meta budget to the three high-ticket niches.

> Compliance note: state contractor license number is required in all advertising in most states.
> No NEC code citations needed here — buyer wants speed, not education.
> Recommendation: do NOT run paid social for this persona. Allocate $1,500-2,500/month LSA only.

**Hooks** (organic-only / LSA profile, not paid social):

1. Outlets go dead for five different reasons — here is how to tell in 30 seconds whether it is a quick fix or something your panel is trying to tell you.
2. If your breaker keeps tripping back to OFF the same day you reset it, stop resetting it — here is what is actually happening inside that panel.
3. The reason your kitchen outlets all went dead at once is almost never the outlets — here is the one-minute test before you call anyone.
4. Three things an electrician checks in the first two minutes of a service call that most homeowners never think to look at.
5. That burning smell near your outlet is one of four things — only one of them is harmless, and the other three need a call today.

---

## Persona 2: Panel Upgrade Buyer (100A → 200A — HUB NICHE)

**Trigger**: Heat pump quote, EV charger estimate, or induction range purchase reveals the 100A panel is the bottleneck; or inspection / insurance renewal flags the old panel.
**JTBD**: "Make me code-compliant and ready for everything I want to do in this house."
**Block**: Sticker shock on the upgrade quote before understanding it unlocks everything else. "Can't I just add a subpanel?"
**Decision lag**: 1-8 weeks. Buyer shops 2-3 quotes; timeline set by the trigger purchase (EV arrival, heat pump install date).
**Best framework**: `electrical-panel-upgrade.yaml` (hub-niche, 5-beat panel-as-bottleneck arc).
**Best channel**: Meta Instant Form ($25-60 CPL), Google Search ("panel upgrade [city]", $80-180 CPL), TikTok top-funnel. Every other niche eventually routes through this persona — build this creative first.

> Compliance note: NEC 2023 citations valid only in jurisdictions that have adopted NEC 2023.
> At least 7 states still on NEC 2020 as of 2026 — verify client's jurisdiction at nfpa.org before
> citing specific article numbers in creative. Use "current NEC code" as fallback.

**Hooks**:

1. Your 100-amp panel cannot run a heat pump, an EV charger, and an induction range at the same time — and your next quote will tell you that whether you are ready or not.
2. The reason your EV charger installer said "you need a panel upgrade first" is NEC 220 — here is the two-minute explanation that makes the $2,400 make sense.
3. If your panel was installed before 2000, the code has changed in at least four rooms of your house — AFCI and GFCI expansion means your next remodel will require upgrades anyway.
4. Every heat pump, EV charger, and induction range installer will ask the same question before they start: "Is your panel 200 amps?" — here is what happens when the answer is no.
5. The cheapest 200-amp panel upgrade you will ever get is the one you do before you need the EV charger, the heat pump, AND the induction range — here is why the bundle math works.

---

## Persona 3: EV-Charger Buyer (30C credit — TIME-BOXED through June 30 2026)

**Trigger**: New EV purchase (Tesla, Rivian, Chevy, Ford) or discovery of federal 30C credit. Buyer Googled "EV charger install cost" or "30C tax credit" within the last 72 hours.
**JTBD**: "Make my new car convenient to charge at home without overpaying."
**Block**: "I'll figure it out after the car arrives" delay. Underestimation of panel-upgrade risk.
**Decision lag**: 1-4 weeks (waiting for car delivery or charger hardware). The June 30 deadline compresses this for buyers who already own an EV.
**Best framework**: `electrical-ev-charger-install.yaml` (deadline-countdown arc).
**Best channel**: Meta lead form ($40-90 CPL, rising as cliff approaches), TikTok ($30-80 CPL) for millennial/Gen-Z EV audience, Google Search ("EV charger install [city]", $50-150 CPL).

> Cross-link: the five 30C-specific hooks (urgency / stakes / authority / mistake-reveal / curiosity-gap)
> live in `prompts/ad-hooks/electrical-30c-hooks.txt`. Do not duplicate them here.
> The three hooks below are COMPLEMENTARY angles not covered in that file.
>
> Compliance: "Save $1,000" requires bottom-of-screen disclaimer:
> "Eligibility depends on census tract — verify at IRS Form 8911 site. Credit expires June 30, 2026."
> Approx 2/3 of US addresses qualify (IRS Sept 2024 guidance). Do not promise eligibility.
> After June 30 pivot: repurpose EV-charger creative to panel-upgrade angle — remove all 30C claims.

**Hooks** (3 complementary — see electrical-30c-hooks.txt for the full 5-hook urgency set):

1. The $1,000 federal credit covers more than the charger — it covers the conduit, the wiring, and in most cases the panel work, which is where the real cost is.
2. If your installer quotes you a panel upgrade alongside the EV charger, that upgrade cost is also eligible under 30C — most homeowners do not know they can bundle it.
3. After June 30, 2026, the cheapest EV charger install you will ever see disappears — the hardware does not change, but your out-of-pocket cost goes up by $630 to $1,000 that day.

---

## Persona 4: Generator Buyer (FL / TX / LA / GA — GEO ONLY)

**Trigger**: Storm warning, power outage memory (Uri, Ian, Helene), neighbor's generator running during outage, or insurance renewal prompting resilience review.
**JTBD**: "Protect my family from the next outage — I never want to be helpless again."
**Block**: Sticker shock on $8,500-25,000 installed cost plus 6-12 week lead time. "I'll do it after this season."
**Decision lag**: 2-12 months. Lead-time reality IS the conversion mechanic — urgency is created by the 6-8 week install window vs the seasonal threat.
**Best framework**: `electrical-generator-install.yaml` (pre-storm urgency + lead-time arc).
**Best channel**: Meta video ($60-150 CPL), geo-targeted to FL/TX/LA/GA. Seasonal spend April-September ($2-4K/month). Do NOT run outside hurricane belt — CPL economics break.

> Cross-link: state-specific hooks (6 per state for FL, TX, LA, GA) live in
> `prompts/ad-hooks/electrical-generator-geo-bank.md`. The three hooks below are
> COMPLEMENTARY universal angles for non-state-specific creative variants.
>
> Compliance: no Generac logos without authorized dealer status; use "standby generator" generic.
> Insurance discount: "may qualify for 4-10% off dwelling premium — verify with your carrier."
> Florida coastal: FL Building Code coastal-zone sign-off required — do not claim "any county" installs.
> Lead time: never promise under 6 weeks for whole-home standby installs.

**Hooks** (3 complementary — see electrical-generator-geo-bank.md for full 4-state set):

1. The homeowners who regret not having a standby generator all say the same thing — they thought they had more time before the season started.
2. A whole-home standby generator adds 3-7% to your home value, knocks 4-10% off some insurance premiums, and starts in 10 seconds — here is the math that most installers never show you.
3. Hurricane season, winter grid failures, and wildfire outages have one thing in common: the families without generators made the decision to buy the day the power came back on, not the day it went out.

---

## Persona 5: Smart-Panel Buyer (SPAN / Lumin — white-space premium)

**Trigger**: Solar + battery storage quote, tech-forward homeowner reading about smart-home integration, EV + heat pump combo that exceeds existing service capacity but wants to avoid full-service upgrade via Energy Management System.
**JTBD**: "Future-proof my home's electrical system and get circuit-level visibility without replacing the whole setup."
**Block**: Price ($3,000-10,000 installed for Lumin; $6,500-10,000 for SPAN) and lack of awareness — most homeowners have never heard of SPAN or Lumin. Contractor availability is thin.
**Decision lag**: 4-12 weeks. High consideration purchase; buyer typically researches 3-4 weeks before first call.
**Best framework**: `electrical-smart-panel-tour.yaml` (SPAN/Lumin white-space, app-demo arc).
**Best channel**: Meta + long-form organic content ($80-200 CPL). TikTok for tech-forward audience (30-45s explainer). Almost no competitor electrician ads run this angle in 2026 — early-mover window.

> Compliance: "UL 3141 certified" is accurate for SPAN only as of 2026 (Lumin uses a different
> compliance path — do not conflate). Eaton's $75M SPAN investment is citable as a credibility signal.
> NEC 2023 Article 220 EMS provisions apply — only cite in jurisdictions that have adopted NEC 2023.
> No medical or safety claims beyond "code-compliant" without engineer backing.

**Hooks**:

1. This is what your electrical panel will look like in 5 years — 32 individually controlled circuits, an app on your phone, and the ability to run an EV plus a heat pump on a 100-amp service.
2. Eaton invested $75 million into SPAN in 2026 because the smart panel is no longer early-adopter tech — and almost no electrician in your area installs it yet.
3. If you are adding solar, a battery, and an EV charger to a 100-amp home, a SPAN panel means you skip the $3,000-5,000 service upgrade — here is the math that makes it work.
4. The reason your solar installer keeps mentioning "smart panel" is NEC 2023 Article 220 — the EMS provision that lets you run more load than your service rating technically allows.
5. Most homeowners think upgrading from 100 amps to 200 amps is the only option — SPAN and Lumin smart panels offer a third path that most electricians have not learned to quote yet.

---

## Verified creators to swipe (style reference only)

> Source: handle-verification-2026-05-10.md (electrical section) + research-electrical-2026.md §5.
> Policy: only include handles with Feedspot Top-25 URL or explicit verified follower count.
> Style-swipe means: study the format, hook structure, and camera style. Do not fabricate quotes,
> stats, or bio claims. Do not use handles in ad copy without confirming active accounts at render time.

| Handle | Followers | Total Likes | What to swipe | Caveat |
|---|---|---|---|---|
| **@promes_construction** | 304.4K | 10.1M | "Homeowner special" listicle-shock-reveal format — slow panel zoom, identify 1-3 violations, "this is why you call us" beat. Proven at 1.1M likes. | Construction generalist, NOT pure electrician. Viral hits include electrical-fail content. Supplement with @badbobbyc for pure-electrician framing. |
| **@badbobbyc** | unverified count | — | Electrical/plumbing fails creator. His version of the Promes-style reveal format hit 2.7M likes. Study for fail-reveal hook cadence. | Follower count unverified via Feedspot — use style reference only, do not cite in ad copy. |

> The following handles appear in research-electrical-2026.md cited via Feedspot Top-25 Electrician
> TikTok Influencers 2026 (creators.feedspot.com/electrician_tiktok_influencers/) but were NOT
> individually re-verified in handle-verification-2026-05-10.md (which focused on plumbing, roofing,
> HVAC, and the @promes_construction case). Per project policy, they are listed here for completeness
> with their Feedspot-cited follower counts. Do not treat as fully verified at the same level as
> @promes_construction. Confirm live before using in ad copy.

| Handle | Feedspot-cited followers | Style | Why study |
|---|---|---|---|
| @the_fat_electrician | 1.3M | Educational + personality-driven authority | Top electrician on TikTok per Feedspot 2026; face-to-cam authority model |
| @electricianmusk | 910K | Day-in-life + install B-roll + voiceover | High-quality technical content; macro-tier reach |
| @rdaviselectrical | 491K | Explainer format (one concept, 30-60s) | Best structural model for panel-as-bottleneck and code-change hooks |
| @electricianu | 445K | Pipeline narrative ("quit your job, become an electrician") | Audience-building hybrid; study for long-funnel brand content |
| @electriciandad | 87K | Family-man local-electrician | Best regional SMB-client model; "neighbor proof" credibility |
| @tennessee_electrician | 37K | Owner-operator TN LLC | Proves a local can reach 35K+ at zero ad spend; use as client benchmark |

---

## Cross-references to framework YAMLs

| Persona | Primary framework | Secondary framework |
|---|---|---|
| 1 — Service Call | LSA profile only — no YAML | n/a |
| 2 — Panel Upgrade | `electrical-panel-upgrade.yaml` | `electrical-outlet-violation-listicle.yaml` (top-funnel) |
| 3 — EV Charger | `electrical-ev-charger-install.yaml` | `electrical-panel-upgrade.yaml` (upsell beat) |
| 4 — Generator | `electrical-generator-install.yaml` | n/a |
| 5 — Smart Panel | `electrical-smart-panel-tour.yaml` | `electrical-arc-fault-explainer.yaml` (NEC authority) |

All frameworks live in `frameworks/`. The outlet-violation listicle and arc-fault explainer serve as top-funnel save-bait that feeds the panel-upgrade and smart-panel pipelines respectively.

---

## Compliance overlay

### NEC jurisdiction caveat
NEC 2023 citations (AFCI expansion to kitchens, family rooms, hallways, sunrooms, closets, laundry;
GFCI expansion; Article 220 EMS provisions) are valid only in jurisdictions that have adopted NEC 2023.
**At least 7 states still enforce NEC 2020 as of 2026.** Check the NFPA adoption map
(nfpa.org/codes-and-standards) before citing a specific article in client creative. Safe fallback:
"current NEC code in [state]" with the client's license number on screen.

### Generac trademark block
Do not use Generac product names, logos, or branding in any creative unless the client holds an
authorized Generac dealer agreement. Use "standby generator" as the generic. Meta MARS will flag
unlicensed Generac branding. This applies to all four states in Persona 4. See
`electrical-generator-geo-bank.md` compliance overlay for state-specific FL/TX/LA/GA rules.

### 30C credit cliff — June 30 2026
All EV-charger creative citing the federal 30C credit ($1,000/port) must carry a bottom-of-screen
disclaimer: "Eligibility depends on census tract — verify at IRS Form 8911 site. Credit expires
June 30, 2026." The credit was terminated by the One Big Beautiful Bill (signed July 2025). After
June 30 2026: remove all 30C claims immediately. Pivot Persona 3 creative to panel-upgrade angle
("ready for your next EV") — the `electrical-ev-charger-install.yaml` beat structure supports this
pivot without a full re-render via hook substitution at Beat 1.

### State contractor license overlay
Most US states require the contractor's license number in all advertising. Display as on-screen text
overlay and in caption. See `notes/legal/electrical-license-overlay-checklist.md` for per-state rules.
This applies to all five personas, all channels, all formats.

### Insurance discount claims
"4-10% off dwelling premium" for generators: use "some insurers may offer" framing only. Never promise
a specific percentage without written carrier confirmation for the client's policy.

---

*Last verified: 2026-05-10. Re-verify creator handles + CPL benchmarks each quarter.
Source docs: research-electrical-2026.md (full citations), electrical-TAKEAWAYS.md (quick-ref),
handle-verification-2026-05-10.md (creator handle verification provenance).*
