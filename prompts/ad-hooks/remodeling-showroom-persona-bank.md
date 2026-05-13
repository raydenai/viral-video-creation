# Remodeling Showroom — Persona-Segmented Hook Bank — 2026

> Full-service kitchen/bath remodelers with a physical showroom + design staff + sometimes in-house install crews. Two distinct distribution models converge here: branded-system franchises (Re-Bath, Bath Fitter, Granite Transformations, Kitchen Magic, Closet Factory) and independent design-build firms running retail showrooms. Average kitchen remodel $45-95K (8-12 month total cycle), full bath remodel $18-45K (4-6 month cycle), one-day bath system $8-15K (single-day install). This is the highest financing-anxiety, highest state-AG-enforcement niche on the lab board — every hook below assumes a showroom walk-in is the high-intent conversion event, and every financing line must carry APR + state license overlay. Distinct from cabinet stores (just cabinets), cabinet manufacturers (B2B), and countertop stores (just countertops) — see those persona banks separately. Use with `lab/batch.py --hooks-file prompts/ad-hooks/remodeling-showroom-persona-bank.md`.

---

## Persona 1: Full-Kitchen Showroom Buyer ($45-95K, 8-12 month cycle)

**Trigger**: Dating finishes (oak cabinets, laminate counters), a Pinterest binge that turned into a vision board, a kitchen-only listing-agent comp from a neighbor, or hosting a holiday in a kitchen that finally embarrassed them.
**JTBD**: Walk into a showroom, see the kitchen rendered in 3D before committing, lock in financing, get a real build schedule — without getting sold the cheapest plywood box.
**Block**: 8.3 months of planning paralysis (Houzz 2020, still cited 2026); spouse alignment on $45-95K; fear of the contractor-disappears-mid-build horror story; not knowing if the showroom price is honest or padded.
**Decision lag**: 4-8 months from first showroom visit to signed contract. Multiple visits. Both spouses required by visit 2.
**Best framework**: `kitchen-before-after-reveal.yaml` (showroom 3D-design pitch, 5 beats, 20s) + `kitchen-design-consult.yaml` (POV designer at showroom CAD station).
**Best channel**: Pinterest + Meta carousel (top-funnel dreaming), Meta lead form retargeting "free 3D consultation," Google Search non-branded "kitchen remodel showroom near me." Expected CPL $80-200 Meta landing page / $35-90 Meta instant form (AdAmigo 2026 benchmarks).

**Hooks**:

1. Walk into our showroom on Saturday and you will leave with a 3D rendering of your new kitchen — no commitment, no quote pressure, just your kitchen on screen in 45 minutes.
2. The 1980s oak kitchen you are sitting in right now could look like this — and our designer will show you exactly how on a tablet in our showroom this week.
3. Most homeowners spend 8 months on Pinterest before remodeling — we built a showroom so you can stop scrolling and start picking real materials in one visit.
4. We have done 312 full kitchens in [city] this year — come see the actual cabinets, counters, and hardware in person before you spend $60,000 on guesses.
5. Bring your Pinterest board to our showroom and our designer will tell you which three ideas will work in your house and which two will blow your budget.

---

## Persona 2: Bath Remodel — Full Custom Showroom Buyer ($18-45K, 4-6 month cycle)

**Trigger**: A failed tile job, a leak that ate the subfloor, an aging-in-place conversation that started after a parent's fall, or a "we have been talking about this bathroom for five years" Sunday morning.
**JTBD**: Replace the dated bath with a custom design (curbless shower, double vanity, real tile, smart fixtures) that lasts 20 years — without the contractor-roulette risk.
**Block**: Sticker shock on $18-45K for "just a bathroom"; the kitchen-they-still-want competes for the budget; fear of being upsold beyond actual need; uncertainty whether to go with a design-build firm or a one-day bath system (Persona 3).
**Decision lag**: 2-4 months from showroom visit to signed contract. Single decision-maker usually (the spouse who showers there).
**Best framework**: `kitchen-design-consult.yaml` (POV designer; bath variant), `kitchen-before-after-reveal.yaml` (5-beat custom bath reveal).
**Best channel**: Meta lead form (highest match, $35-90 CPL), Pinterest, Google LSA. TikTok organic for top-funnel proof; bath-remodel "before and after" content has structural reach advantage (Bath Fitter influencer program data — sponsored creators routinely hit 100K+ views).

**Hooks**:

1. Your master bath is 22 years old, the tile is failing, and you have been saying "next year" since 2020 — come see what $28,000 actually buys you in our showroom this weekend.
2. We tore out a 1990s builder-grade bath and put in a curbless walk-in shower with double vanity for $34,000 — here is the line-item breakdown most contractors will not show you.
3. The one-day bath system down the street is $9,000 — a full custom bath in our showroom is $28,000 — here is the honest difference and which one you should pick.
4. Our showroom has six full bath vignettes installed at six different price points — walk through them all in 30 minutes and you will know exactly what your budget buys before you commit.
5. The slab of porcelain you saw on Instagram is sitting in our showroom right now — come touch it, see it in the light your bathroom actually has, and stop guessing from a phone screen.

---

## Persona 3: One-Day Bath System Buyer ($8-15K, Re-Bath / Bath Fitter / acrylic-overlay)

**Trigger**: A bath that "works but looks terrible," scrubbing-grout fatigue, an out-of-town guest arriving in three weeks, a Bath Fitter or Re-Bath TV/TikTok ad after the third hard-water stain that would not come off.
**JTBD**: Get a clean, modern, easy-to-clean bath installed in one day — no demo dust, no week-without-a-shower, no $30K decision.
**Block**: Skepticism about "one-day" claims (is this just an acrylic overlay over the broken tile?); fear of the franchise high-pressure in-home sales reputation; uncertainty about the lifetime warranty vs. resale value tradeoff.
**Decision lag**: 2-6 weeks. Fast-close franchise sales motion. Single decision-maker usually.
**Best framework**: New spec needed → `showroom-one-day-bath.yaml` (single-day install speed-pitch, 5 beats, 22s — modeled on `kitchen-refacing-fast.yaml`). Pair with `kitchen-financing-explainer.yaml`.
**Best channel**: Meta lead form (CPL $60-150 per LeadSync 2026 home-services benchmarks), Google Search exact-match "one day bath remodel," LSA, OTT/CTV (Bath Fitter and Re-Bath corporate run heavy linear). TikTok via paid influencer (Bath Fitter does this systematically — @dwellaware, @pinchplateparty are public examples).

**Hooks**:

1. We installed a brand-new tub, surround, and shower door before 4pm yesterday — and the homeowner took a shower in it last night.
2. Your old tub is still under that ugly surround — we do not gut your bathroom, we install over it, and you keep your subfloor and plumbing.
3. The "one day bath" pitch is real for an overlay install — it is not real for a full demo remodel — here is which one you actually need based on what is wrong with your bath right now.
4. $9,800 financed at $0 down gets you a new acrylic shower, doors, and lifetime warranty by next Tuesday — APR and term details below.
5. We have installed 4,200 of these in [state] and the lifetime warranty is underwritten — not a marketing line — here is the actual policy document.

---

## Persona 4: Aging-in-Place Buyer (53% growth segment — curbless / grab-bar / lever-fixture)

**Trigger**: A parent's fall, a hip-replacement schedule, a doctor's note about stairs, a Medicare-eligibility birthday, or a downsizing conversation that ended with "we are going to stay in this house another 20 years."
**JTBD**: Make the bathroom safe and the kitchen reachable for the next 20-30 years in the house — without it looking like a hospital.
**Block**: Aesthetic fear (will it look "institutional"?); not knowing what is actually accessible vs. compliance theater; uncertainty about which features add resale value vs. subtract; spouse who is not yet ready to acknowledge the need.
**Decision lag**: 3-6 months. High research intensity. Both spouses + sometimes adult children involved. Trust signals (CAPS certification, OT consultation) accelerate close.
**Best framework**: `kitchen-aging-in-place.yaml` (5 beats, 21s — already built; covers kitchen pullouts, lever pulls, accessible lighting). Bath variant uses curbless shower + grab-bar integration + comfort-height vanity.
**Best channel**: Meta interest targeting (caregiving, AARP, downsizing) + Pinterest. Per Houzz 2026 Trends, 53% of remodels addressed current/future special needs (up from 48% in 2025) — near-zero saturation in dedicated paid creative.

**Hooks**:

1. Designed for the next 30 years in your home — curbless shower, lever faucets, 36-inch cabinet pulls — and it still looks like a magazine cover.
2. Your mother fell in her bathroom and you do not want to be the next family with that phone call — here is the $19,000 curbless shower that prevents it.
3. 53% of homeowners renovating in 2026 are designing for aging in place — most contractors still cannot tell you what a CAPS certification means or why it matters.
4. Pull-out base cabinets, induction cooktop with auto-shutoff, comfort-height vanity at 36 inches — these are not "elderly" features, they are how kitchens and baths should have been designed all along.
5. We had an occupational therapist walk this kitchen with our designer before a single cabinet was ordered — that is the difference between accessible and "looks accessible in a brochure."

---

## Persona 5: Financing-First Buyer ($0-down / 0%-APR pitch motivated, $10-60K range)

**Trigger**: A "we cannot afford to do this in cash" realization, a 0%-APR mailer from Synchrony Home or GreenSky, a friend who financed their remodel and is now bragging about the monthly payment, or a TV ad with a $199/mo line item.
**JTBD**: Get the kitchen or bath done now without depleting savings, with a monthly payment that fits the household budget.
**Block**: Confusion about deferred-interest plans vs. true 0% APR (GreenSky retroactive-interest litigation is still live as of April 2026); credit-score anxiety; not knowing if the "from $199/mo" line in the ad applies to them.
**Decision lag**: 2-8 weeks. Monthly payment is the only number that matters — total cost is secondary. Both spouses involved on the money conversation.
**Best framework**: `kitchen-financing-explainer.yaml` (5 beats, 26s — already built; on-screen APR + state-license disclaimer is non-negotiable per Synchrony / GreenSky compliance guidelines).
**Best channel**: Meta lead form with creative-led "monthly payment" hook, Google Search "0 down kitchen remodel financing," YouTube pre-roll for the 26-second explainer. Per AdAmigo 2026: $35-90 Meta CPL for home services, $80-200+ Meta landing-page CPL.

**Hooks**:

1. Most homeowners think a $45,000 kitchen costs $45,000 out of pocket — here is exactly how the monthly payment works at $0 down with our showroom financing partner.
2. The "from $199 a month" line in the ad is real for some plans and a trap on others — here is the difference between deferred-interest and true 0% APR before you sign.
3. Three financing plans, three different APR structures, one honest conversation — bring your credit score to our showroom Saturday and you will walk out knowing which one fits your budget.
4. We financed 184 kitchens in [city] last year at an average monthly payment of $387 — here is the math we walk every showroom visitor through.
5. A $34,000 bath remodel at 9.99% APR over 84 months is $565 a month — that is the actual number, not a "starting at" line — and here is what you do if your credit score is below 700.

---

## CPL benchmarks 2026 (showroom remodeling — concrete budget reality)

| Channel | CPL Range | Notes |
|---|---|---|
| **Meta — Instant Form** (lead form, in-app) | $35-90 | Lowest-friction; pre-filled mobile data. "More Volume" form = lower CPL / lower quality; "Higher Intent" form adds review step. Use lower-volume form for $45-95K kitchen leads to filter tire-kickers. |
| **Meta — Landing Page (CAPI to consultation booking)** | $80-200+ | Lower volume, higher intent. Recommended for full-kitchen Persona 1 + custom bath Persona 2. Showroom-visit conversion event = CAPI signal. |
| **TikTok — Instant Form** | $25-70 | Younger first-time renovators. Top-of-funnel dreaming + Bath Fitter / Re-Bath-style sponsored creator playbook. Requires nurture. |
| **Google Search — non-branded** | $80-250+ | "[city] kitchen remodel showroom," "one day bath," "0 down kitchen financing." Highest intent, lowest volume. Only run with fast call-handling (<5 min response). |
| **Google LSA** | $30-80 | Pay-per-lead with Google-vetted match. Overlooked in showroom space; strong on Persona 3 (one-day bath) high-intent searches. |
| **Pinterest** | $40-110 | Persona 1 + 2 + 4 (dreaming-phase). Save metric > click metric in this niche. Underspent vs. Meta. |
| **OTT/CTV** (Bath Fitter / Re-Bath play) | $90-220 reach-based | Franchise corporate budgets dominate. Independent showrooms can run hyperlocal OTT at $1,500-3,000/mo for top-funnel awareness with Meta retargeting downstream. |

Source: AdAmigo 2026 Meta CPL Benchmarks, LeadSync 2026 home-services CPL data, Sotros 2026 Facebook Ads CPL Benchmarks ($15-650+ range, home services average $34 with bath/kitchen subcategory $60-150+). Home services CPL rose 5-10% industry-wide in 2026; bath remodeling subcategory rose ~21% per LeadSync.

**Realistic monthly budget split for a showroom-led remodeler client**:

- $3,500-6,000 Meta (mix of awareness carousel + lead form retargeting + landing page)
- $1,500-3,000 Google Search + LSA (capture demand)
- $1,000-2,500 TikTok (top-funnel, Persona 3 sponsored-creator path)
- $500-1,500 Pinterest (Persona 1 + 4 dreaming phase)
- $0 organic (lab-produced, posted 4+/week to all channels)

**Total**: $6.5K-13K/month for a healthy showroom-visit pipeline. Expected: 40-180 booked showroom visits/month at $50-150 cost-per-visit. Showroom-to-contract close rate 30-50% on Persona 1+2, 50-70% on Persona 3 (franchise-trained closers), 25-40% on Persona 5.

---

## Sub-niche opportunity matrix

| Sub-niche | Demand | Saturation | UpMax fit |
|---|---|---|---|
| Full-kitchen showroom ($45-95K) | High | High | Where most independent showrooms compete |
| Full custom bath ($18-45K) | High | Medium | Strong margin lane; less crowded than kitchen |
| **One-day bath system ($8-15K)** | **Very high** | High (franchise-dominated) | Franchise creative is saturated; **independent operators** with installer-led TikTok content = white space |
| **Aging-in-place** (curbless + grab-bar + lever, $19-40K) | **53% growth** | **Very low** | ⭐ White space — first-mover on dedicated paid creative |
| Kitchen + bath bundle ($60-140K) | Medium | Low | Underused — financing + project-sequence pitch |
| Countertop-only ($3-8K) | Stable | Low | Granite Transformations franchise lane; lead-in to full bath |
| Closet / pantry storage ($4-12K) | Stable | Medium | Closet Factory franchise lane; secondary upsell |
| Heritage / historic bath restoration | Niche | Very low | Hyper-local play (Persona 1 variant) |

**Recommended**: lead with one-day-bath (independent operator angle) + aging-in-place creative for differentiation. Don't fight franchise saturation in full-kitchen mid-range ads — out-spend by franchise corporate budgets.

---

## Verified creators to swipe (style reference — do not copy verbatim)

| Handle | Followers | Niche / signal | Source URL | Best-fit persona |
|---|---|---|---|---|
| @bathfitter | Official Bath Fitter corporate | One-day bath system POV, sponsored-influencer playbook | https://www.tiktok.com/@bathfitter | Persona 3 + 5 |
| @mandyshipp | 154.2K | Custom home builder & designer; bath/kitchen content | https://creators.feedspot.com/construction_tiktok_influencers/ | Persona 1 + 2 + 4 |
| @stlrenovators | 74.6K | Bathrooms, kitchens, carpentry GC (St. Louis) | https://creators.feedspot.com/construction_tiktok_influencers/ | Persona 2 + 4 |
| @hausplans | 1.1M | General contractor + content; full remodel reveals | https://creators.feedspot.com/construction_tiktok_influencers/ | Persona 1 + 2 |
| @paulmtz01 | 816.6K | Architecture, construction, lifestyle | https://creators.feedspot.com/construction_tiktok_influencers/ | Persona 1 + 4 |
| @delancey.diy | 127.9K | "Kitchen makeover magic" reveals — homeowner-creator hybrid | https://www.tiktok.com/discover/kitchen-remodel | Persona 1 (top-funnel "dreaming") |
| @dwellaware (Amanda) | sponsored Bath Fitter partner | Lifestyle-led one-day bath reveal | https://www.tiktok.com/@dwellaware/video/7414231054338297118 | Persona 3 |
| @pinchplateparty (Lauren) | sponsored Bath Fitter partner | "TakeBackTheBath" before-and-after format | https://www.tiktok.com/@pinchplateparty/video/7366304497947200811 | Persona 3 |

Source method (per `notes/handle-verification-2026-05-10.md`): Feedspot Top-70 Construction TikTok Influencers 2026 (verified entries) + direct sponsored-video URLs (verified by TikTok-indexed video IDs). @bathfitter is corporate-verified by direct platform fetch + sponsored-creator cross-references. NOT included (unverified or fabricated handle attempts during search): no @rebath, @kitchenmagic, @granitetransformations corporate accounts surfaced in any authoritative index. Independent franchisee handles vary by market and require per-market verification — do not invent.

---

## Cross-references to framework YAMLs

| Persona | Primary framework | Secondary / upsell |
|---|---|---|
| 1 — Full-Kitchen Showroom Buyer | `kitchen-before-after-reveal.yaml` | `kitchen-design-consult.yaml` (3D-CAD showroom pitch) |
| 2 — Bath Remodel — Full Custom | `kitchen-design-consult.yaml` (bath variant) | `kitchen-before-after-reveal.yaml` |
| 3 — One-Day Bath System Buyer | `showroom-one-day-bath.yaml` (NEW SPEC — see below) | `kitchen-financing-explainer.yaml` |
| 4 — Aging-in-Place Buyer | `kitchen-aging-in-place.yaml` | `kitchen-design-consult.yaml` |
| 5 — Financing-First Buyer | `kitchen-financing-explainer.yaml` | `kitchen-before-after-reveal.yaml` (cost-breakdown variant) |

### Proposed new framework specs (to be authored)

- **`showroom-one-day-bath.yaml`** — 5 beats, 22s. Beat 1 HOOK (3s): "Brand new shower installed before 4pm." Beat 2 PROBLEM (4s): "Your old tub is still under that surround." Beat 3 PROCESS (8s): demo-free overlay install montage with timestamps. Beat 4 PROOF (4s): homeowner using shower same evening. Beat 5 CTA (3s): "$0 down financing — APR overlay required." Compliance: scope-of-work footnote (acrylic overlay vs. full reno), lifetime-warranty underwriter ID, financing APR disclosure.
- **`showroom-3d-design-walkthrough.yaml`** — 5 beats, 24s. Beat 1 HOOK (3s): "Your kitchen rendered in 3D in 45 minutes." Beat 2 SHOWROOM POV (5s): designer at CAD station, tablet over real materials. Beat 3 BEFORE/AFTER ROTATE (6s): 3D rendering rotates to homeowner's actual room photo. Beat 4 MATERIAL CHOICE (6s): hands picking real cabinet samples from showroom wall. Beat 5 CTA (4s): "Book your free 3D consultation." Pairs with `kitchen-design-consult.yaml` as the showroom-led variant.

---

## Compliance overlay

This niche has the highest state-AG, FTC, and CFPB enforcement risk on the lab board. The 2021 CFPB action against GreenSky (allowing unauthorized contractor-initiated loans) and the still-pending 2020 class-action over illegal fee collection mean every financing claim must be airtight.

**Financing — APR + plan-type disclosure (Synchrony Home / GreenSky)**:
- Never say "0% APR" without specifying whether it is **true 0% APR** or **deferred-interest** (retroactive billing if not paid in promo window). These are different products with different consumer outcomes; conflating them is a CFPB action vector.
- Include FICO floor + term length in any "starting at $X/mo" claim. Example compliant copy: "Plan 2602. Subject to credit approval. 120 months at 12.99% fixed APR. $1,000 financed = $14.93/mo."
- Lender identification required on landing page + ad copy: "Loans for the GreenSky® consumer loan program are provided by Synovus Bank, Member FDIC, NMLS #408043."
- Synchrony Home: APR up to 26.99%; deferred-interest plans require 6-month-window callout.

**"One-day bath" claim (Persona 3)**:
- Must include scope-of-work footnote: "Single-day install applies to acrylic tub/shower overlay system. Full bathroom renovation (tile, plumbing relocation, subfloor) is a separate multi-day scope." Without this footnote, the claim is FTC-actionable bait-and-switch.
- Lifetime warranty claims require underwriter ID + policy availability on request. Never claim "lifetime warranty" without underwriter backing — this triggers state-AG action in NJ, NY, FL, TX.

**Franchise vs. independent disclaimer**:
- Re-Bath, Bath Fitter, Kitchen Magic, Granite Transformations, Closet Factory are franchise trademarks. Independent design-build firms cannot use these brand names in ads. Franchisees must include "Independently owned and operated" overlay per franchise agreement standard terms.

**State remodeling license overlay (high-enforcement states)**:
- **California** (CSLB B / B-2 / C-36 / C-9): license number required on TikTok + Meta ad copy (on-screen + caption). $200-$5,000 first-offense civil penalty.
- **New Jersey** (HIC registration): home-improvement registration number on every ad. NJ Consumer Affairs aggressively enforces.
- **Florida** (CILB / DBPR): license number per advertised service. $1,000+ first-offense penalty.
- **Texas** (TDLR for specific trades): not state-wide for remodeling but municipal overlays in Austin/Houston/Dallas require disclosure.
- **New York** (HIC by NYC DCA): NYC remodeling ads must include HIC #. $250-$2,500 fine range.

**Before/after disclosure**: Add "Project completed [Month YYYY]" overlay on after frames. Some states require timestamps + actual project status.

**Photography release**: Every homeowner shown in B-roll requires signed release. Template at `notes/legal/kitchen-photo-release-template.md`. Bath Fitter's sponsored-influencer model is the cleanest reference for compliant homeowner-feature content.

**AIGC labeling**: `lab/disclose.py` runs BEFORE upload. TikTok auto-labels via C2PA; Meta MARS reviews ad + landing page.

**Trademark blocks**: Do not use Re-Bath, Bath Fitter, Kitchen Magic, Granite Transformations, Closet Factory, Empire Today, Synchrony Home, GreenSky, Mass Save, or any state-rebate program logo in creative unless authorized as a franchisee, partner, or licensed installer. Use of these marks without authorization triggers Meta MARS rejection + trademark-holder DMCA.

**Last verified**: 2026-05-10. Re-verify GreenSky / Synchrony Home compliance language at calendar-quarter boundaries; financing disclosure regs are the most volatile element in this niche. Sources: GreenSky published disclosures (https://www.greensky.com/disclosures/), Synchrony Home Improvement (https://www.synchronybusiness.com/why-synchrony/home-improvement.html), AdAmigo 2026 Meta CPL Benchmarks (https://www.adamigo.ai/blog/meta-ads-cost-per-lead-benchmarks-industry-2026), LeadSync 2026 home-services CPL data (https://leadsync.me/blog/facebook-lead-ads-cost-per-lead/), Houzz 2026 Trends (53% aging-in-place segment), Re-Bath 2026 trend report featuring Jenny Marrs (https://www.rebath.com/blog/primary-bathroom-designs-remodel-trends/), NKBA 2026 Bath Trends Report (https://www.woodworkingnetwork.com/design/national-kitchen-bath-association-releases-2026-bath-trends-report), Feedspot Top-70 Construction TikTok Influencers 2026 (https://creators.feedspot.com/construction_tiktok_influencers/), handle-verification-2026-05-10.md (provenance methodology).
