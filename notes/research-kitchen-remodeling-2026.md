# Research: Frameworks for Kitchen Remodeling Companies (2026)

**Why this doc**: Wave 2 covered cabinet makers but kitchen remodeling is a distinct higher-ticket business model with a longer buyer journey, two diverging sub-niches, and a different platform mix. This is where UpMax can deliver outsized client value. Specific frameworks + creator references + CPL data + render queue.

> Sibling docs: [research-home-services-2026.md](research-home-services-2026.md) (5 trades), [research-viral-ads-2026.md](research-viral-ads-2026.md) (PAS + persona), [research-best-of-2026.md](research-best-of-2026.md) (algo benchmarks).

---

## 1. Bottom line up front

Kitchen remodeling is **not one niche — it's two**, with very different ad creative requirements:

| Sub-niche | Avg ticket | Project length | Segment | Primary hook |
|---|---|---|---|---|
| **Cabinet refacing** | $20K median | **1-5 days install** | 27% of homeowners (underserved) | "96% ROI · 1 week · half the cost" |
| **Full kitchen remodel** | $55K-$75K | 6-12 weeks construction | 68% of homeowners | "Your dream kitchen, financed at $0 down" |

The same client may want both campaigns running simultaneously, but with **distinct creative arcs and CPL targets**. Most kitchen-remodeler ads on the market today blur these — that's the lane to take.

---

## 2. The buyer journey reality (this changes everything)

Per the **2020 Houzz & Home study** (most-cited industry research, still referenced in 2026):

- **Planning time: 8.3 months** average
- **Construction time: 4.5 months** average
- **89% of homeowners hire professionals** (don't DIY full remodels)

**Implication**: the buyer is in the *research/inspiration phase* for **nearly twice as long as construction**. They live on Pinterest and Houzz creating vision boards. They're not ready to buy when they first see your ad — they're collecting evidence.

This means our framework taxonomy needs **two arcs**:

1. **Top-of-funnel "dreaming phase" content** — aspirational, save-worthy, Pinterest-board-bait. Goal: get into the swipe file. Posted as organic + retargeted.
2. **Bottom-of-funnel direct-response** — financing offer, free consultation, deadline. Goal: capture lead. Run as paid Meta lead form.

Burning credits on direct-response creative without an awareness layer is the #1 mistake remodelers make.

---

## 3. The 8 hook patterns winning in 2026

Mined from Facebook Ad Library + creator round-ups + 2026 kitchen-remodeling-specific guides.

### A. Before/After Carousel (Meta's gold standard for kitchen)

> Format: card 1 = dated cramped "before" → cards 2-4 = "after" from different angles.

The psychological power is contrast. Homeowners see themselves in the "before" image, then experience the satisfaction of the transformation in 5 seconds. **Best implementation**: use IDENTICAL camera angles between before/after, then derive a Reel that flips between the two on the beat of trending audio.

### B. The "Dreaming Phase" awareness hook

> "Most homeowners don't realize their kitchen could look like this — until they see ours."

Creates demand for people who didn't know they wanted a remodel. Target: homeowners 35-65 in the "I've been thinking about it" phase. Pair with carousel showing transformations across budgets.

### C. Free 3D Design Consultation (offer-led)

> "Book a free 3D design consultation — we'll model your dream kitchen before you commit a dollar."

Beats generic "Call for a Quote." Removes the perceived risk of committing too early. Free 3D means the homeowner GETS something even if they don't buy.

### D. Financing transparency hook

> Face-to-camera, 60 seconds: "Most people think a kitchen remodel costs $50K out of pocket. It doesn't have to. Here's exactly how financing works." → "$0 down · Example $250/mo · No prepayment penalty."

**Money is the #1 block.** Showing it plainly disarms the most common objection. Critical: include APR + state license disclaimers per Meta's MARS landing-page rules.

### E. Localized "Map of jobs" trust signal

> Static image: clean map of your service area, real job markers ("Kitchen remodel · Main St", "Refacing · Elm Ave"). Geo-targeted.

Counterintuitive ad — feels less like an ad. Triggers neighbor proof. Top performer for established remodelers.

### F. Mistake-reveal hook (DIYer-targeted)

> "5 mistakes homeowners make that kill kitchen remodels — and how to avoid them."

Hooks the entire DIY-curious audience even if they're 6+ months from buying. Builds the swipe-file pile and earns saves (Reels 2026 algo signal). Caption with "Save this for later."

### G. Refacing speed-flex (sub-niche-specific)

> Day 1: dated kitchen, demolition starts. Day 2: cabinets refaced. Day 3: hardware in. Day 5: hosting friends.

Compressed-time format hits the homeowner's biggest objection: "I can't be without my kitchen for months." Best for refacing-only campaigns.

### H. Aging-in-place / accessibility (emerging — 53% of 2026 remodels)

> "Designed for the next 30 years in your home."

Per **2026 Houzz Trends**: 53% of homeowners renovating in 2026 addressed current or future special needs (up from 48%). **Massive growth segment** that most remodeler ads ignore. Cabinet pullout demos, 36" wide pulls, accessible task lighting — visual content gold.

---

## 4. The 6 frameworks to build (concrete YAML scaffolds)

Drop into `frameworks/`. Each is a 5-beat scaffold mirroring our existing pattern (`transformation.yaml`, `proof-stack.yaml`).

### 1. `kitchen-before-after-reveal.yaml` (full remodel arc)

```text
Beat 1 (3s)  HOOK         "Imagine your kitchen looking like this." [stunning after — start with payoff]
Beat 2 (4s)  DATED        Pull back: "Here's where it started." [ugly before]
Beat 3 (6s)  PROCESS      Quick montage: demo → install → countertop → handles
Beat 4 (4s)  REVEAL       Slow walkthrough of finished kitchen, golden hour light
Beat 5 (3s)  CTA          "Free 3D consultation. Link in bio."
```

### 2. `kitchen-refacing-fast.yaml` (refacing sub-niche)

```text
Beat 1 (3s)  HOOK         "We refaced this kitchen in 3 days. No demo. Half the cost."
Beat 2 (5s)  DAY 1        Boxes intact, doors removed. Time stamp visible.
Beat 3 (5s)  DAY 2        New doors going on. Hardware installed.
Beat 4 (4s)  DAY 3        Done. Homeowner cooking dinner.
Beat 5 (3s)  CTA          "Your kitchen could be next. Free consultation."
```

### 3. `kitchen-design-consult.yaml` (consultative / Houzz-style)

```text
Beat 1 (3s)  HOOK         POV: designer's hands sketching options on a kitchen layout
Beat 2 (5s)  PROBLEM      "Most homeowners pick the wrong layout — here's why"
Beat 3 (8s)  REVEAL       3D rendering animates from sketch → final design
Beat 4 (3s)  PROOF        Quick testimonial: "We saved $12K because of one decision"
Beat 5 (3s)  CTA          "Free 3D design consultation"
```

### 4. `kitchen-aging-in-place.yaml` (53% segment, fastest growing)

```text
Beat 1 (3s)  HOOK         "Designed for the next 30 years in your home."
Beat 2 (5s)  CONTRAST     Old: someone struggling to reach upper cabinet. New: pull-down
Beat 3 (6s)  FEATURES     Pullout base cabinets, 36" pulls, lever faucets, task lighting
Beat 4 (4s)  PROOF        Family member 60+ moving comfortably in the space
Beat 5 (3s)  CTA          "Universal design consultation — free"
```

### 5. `kitchen-financing-explainer.yaml` (objection-handler ad)

```text
Beat 1 (3s)  HOOK         "Most homeowners think kitchen remodels cost $50K out of pocket."
Beat 2 (5s)  PROBLEM      "But there's a better way — here's how financing actually works"
Beat 3 (10s) DEMO         On-screen text: "$0 down. $250/mo example. No prepayment penalty."
Beat 4 (5s)  PROOF        "Smith family financed their $45K kitchen with us last quarter"
Beat 5 (3s)  CTA          "Free financing breakdown — link in bio"
                          (REQUIRED on-screen disclaimer: APR + state license)
```

### 6. `kitchen-mistake-reveal.yaml` (top-funnel save-bait)

```text
Beat 1 (2s)  HOOK         "5 mistakes that kill kitchen remodels."
Beat 2 (5s)  Mistake 1    "Picking countertops before cabinets" — visual
Beat 3 (5s)  Mistake 2    "Trusting your contractor's lighting plan" — visual
Beat 4 (5s)  Mistake 3    "Pendant height — most installs are wrong" — diagram
Beat 5 (3s)  HOOK         "Mistakes 4 and 5 in our free guide. Comment 'GUIDE' to receive."
```

This is intentionally a **lead magnet ad**, not a renovation ad. Cheap to produce, high in saves, builds remarketing pool.

---

## 5. Real creators to study (with handles)

Don't invent — copy what's proven. These are the swipe-file targets:

| Creator | Following | Style | Why study |
|---|---|---|---|
| **Chris Loves Julia** (Julia Marcum) | 1.4M+ | Warm, modern interiors with full kitchen remodels | Authentic storytelling across a multi-property journey — model for client-creator collaborations |
| **Lindsay Dean** | varies | Beginner-builder transformations with Home Depot | 2026 viral garage→kitchen series; shows the explainer-format playbook |
| **The Sorry Girls** | large | DIY-quirky, room makeovers, design book bestseller | Best at the "messy-middle" reveal format |
| **Deborah Lynn McDonald** | 115K | Heritage home renovation, antique-meets-modern | Historic kitchen aesthetic — niche white-space if your client's product fits |

**Reverse-engineering them via Foreplay** ($49/mo) or our future `lab/swipe.py` is faster than guessing what works.

---

## 6. CPL benchmarks 2026 (concrete numbers for budget planning)

| Channel | CPL Range | Notes |
|---|---|---|
| **Meta — Instant Form** | $35-90 | $35-65 in Tier 1 metros · raise knockout-question rigor for higher quality |
| **Meta — Landing Page (CAPI to consultation)** | $80-200+ | Lower volume but higher intent; recommended for high-ticket |
| **TikTok — Instant Form** | $25-70 | Younger millennials (first-time renovators); requires more nurture |
| **Google Search** | $80-250+ | Highest intent, lowest volume — bottom-funnel lever |
| **Google Local Services Ads (LSA)** | $30-80 | Often overlooked, pay-per-lead with vetting baked in |

**Realistic monthly budget split for a kitchen-remodeler client**:

- $3,000-5,000 Meta (mix of awareness + lead form)
- $1,500-2,500 Google Search (capture demand)
- $1,000-2,000 TikTok (top-funnel, younger demos)
- $0 organic content (lab-produced, posted weekly to all 3)

**Total**: $5.5K-9.5K/month for a healthy lead pipeline. Expected: 60-200 leads/month at the above CPLs.

---

## 7. Sub-niche opportunity matrix

Where the gold and saturation are in 2026:

| Sub-niche | Demand | Saturation | UpMax fit |
|---|---|---|---|
| **Full luxury remodel** ($75K+) | Stable | High | Premium positioning, low volume |
| **Mid-range full remodel** ($45-75K) | High | High | Where most clients live |
| **Cabinet refacing** ($15-25K) | Growing | **Low** | ⭐ White space — different funnel, different creative |
| **Kitchen islands only** | Niche | Very low | Add-on ad campaign |
| **Aging-in-place / accessibility** | **53% growth** | **Very low** | ⭐ White space — emerging angle most ignore |
| **IKEA / DIY-assist services** | Niche | Medium | Anti-DIY counter-positioning works |
| **Heritage / historic kitchens** | Niche | Very low | Hyper-local play |
| **Commercial kitchens** (cafes, restaurants) | Stable | Low | B2B, different sales cycle |

**Recommended**: lead with refacing + accessibility hooks for clients who want differentiation. Don't fight the saturation in mid-range full-remodel ads.

---

## 8. Format specifics that win in 2026

Cross-reference Wave 3 trend findings + kitchen-specific data:

- **Reels: 7-15 seconds** has structural algo advantage (highest distribution)
- **TikTok: 21-34 seconds** is the conversion sweet spot for high-ticket
- **YouTube Shorts: title <60 chars + #shorts in title or description**
- **First 3 seconds determine everything** — payoff or pattern interrupt, not buildup
- **Identical camera angles** for before/after (critical — most amateur ads fail here)
- **Save this for later** caption CTA earns saves (high algo weight 2026)
- **Trending audio within 48h** of appearance multiplies distribution
- **Post 4+/week** for compounding reach
- **Cross-post WITHOUT watermark** — Wave 3 confirmed 30-50% reach penalty for IG-watermarked TikTok posts

---

## 9. Compliance edges (kitchen-specific)

These are the gotchas that pause kitchen-remodeling ad accounts:

| Issue | Risk | Fix |
|---|---|---|
| **Before/after disclosure** | Some states require timestamps + actual project status | Add "Project completed [Month YYYY]" overlay on after frames |
| **State contractor license claims** | "Licensed in 12 states" must list license #s | License # in caption + on-screen text |
| **Financing APR + terms** | "From $250/mo" requires example APR + creditworthiness disclaimer | Bottom-of-screen text overlay (legible) |
| **AIGC labeling** (Wave 1 + 4) | TikTok auto-labels via C2PA, Meta MARS reviews ad+landing | `lab/disclose.py` runs BEFORE upload |
| **"We did this in [city]"** | Must be true — Meta's MARS validates landing-page claims | Ensure portfolio actually shows that city |
| **NKBA/BBB membership claims** | Membership badges must be current | Don't show expired badges in B-roll |
| **Photography rights** | If displaying "before" photos, need homeowner consent | Document via release form (template needed) |

**One template stub** to add: `notes/legal/kitchen-photo-release-template.md` — release form for using client homes in marketing.

---

## 10. Recommended next-render queue (10 specific tests)

For the lab to validate kitchen-remodeling-specific patterns. Approximate cost: ~280-330 cr.

| # | Framework | Hook | Model | Duration | ~Cost |
|---|---|---|---|---|---|
| 1 | `kitchen-before-after-reveal.yaml` | "Imagine your kitchen looking like this." | veo3_1 | 6s | 16.5 |
| 2 | `kitchen-before-after-reveal.yaml` | "We took a 1980s kitchen and made it 2026." | kling3_0 | 6s | ~17 |
| 3 | `kitchen-refacing-fast.yaml` | "We refaced this kitchen in 3 days." | veo3_1 | 8s | 22 |
| 4 | `kitchen-refacing-fast.yaml` | "No demo. Half the cost. Same wow." | seedance1_5 | 6s | ~15 |
| 5 | `kitchen-design-consult.yaml` | POV designer sketching | veo3_1 | 8s | 22 |
| 6 | `kitchen-aging-in-place.yaml` | "Designed for the next 30 years in your home." | veo3_1 | 6s | 16.5 |
| 7 | `kitchen-aging-in-place.yaml` | Pullout base cabinet demo | kling3_0 | 6s | ~17 |
| 8 | `kitchen-financing-explainer.yaml` | "Most homeowners think kitchen remodels cost $50K." | veo3_1 | 12s | ~33 |
| 9 | `kitchen-mistake-reveal.yaml` | "5 mistakes that kill kitchen remodels." | veo3_1_lite | 8s | ~15 |
| 10 | `kitchen-mistake-reveal.yaml` | "Pendant height — most installs are wrong." | seedance1_5 | 6s | ~15 |

**Total queue**: ~209 cr direct + 50-80 cr for `lab/compare.py` cross-model A/B on the top 2 = **~280-330 cr**.

After rating in `gallery_index.py`, the winners feed `prompts/genres/kitchen-remodeling.md` (a new genre file) with locked pattern templates.

---

## 11. What to add to the lab (concrete additions)

### New files

```text
frameworks/kitchen-before-after-reveal.yaml      ← from §4 above
frameworks/kitchen-refacing-fast.yaml
frameworks/kitchen-design-consult.yaml
frameworks/kitchen-aging-in-place.yaml
frameworks/kitchen-financing-explainer.yaml
frameworks/kitchen-mistake-reveal.yaml
prompts/genres/kitchen-remodeling.md             ← niche genre file (mirrors existing genre-file pattern)
prompts/ad-hooks/kitchen-persona-bank.md         ← persona-segmented hooks per §3 patterns
notes/legal/kitchen-photo-release-template.md    ← homeowner consent template
```

### Schema additions to render-NNN.json (when intended_use=kitchen-remodel)

```json
{
  "vertical": "kitchen-remodeling",
  "sub_niche": "refacing | full-remodel | aging-in-place | luxury | mid-range | islands",
  "buyer_journey_phase": "dreaming | planning | designing | converting",
  "ticket_tier": "low | mid | high",
  "compliance_checks": {
    "before_after_timestamp_added": false,
    "license_number_overlay": false,
    "financing_apr_disclaimer": false,
    "homeowner_release_on_file": false,
    "aigc_disclosure_applied": false
  }
}
```

`gallery_index.py` flags any kitchen-remodel render where any compliance check is `false` with a 🚨 badge and refuses to graduate it.

---

## 12. Anti-patterns to avoid (this saves money)

- **"$50,000 production" loses to "$500 phone-shot UGC"** — polished corporate fails on TikTok regardless of budget
- **First word "Hey" or "So"** — instant scroll, never use
- **Generic "Call for a Quote" CTA** — beaten by every offer-led CTA
- **Watermarks when cross-posting** — 30-50% reach penalty (IG-watermarked TikTok posts)
- **Direct-response without awareness layer** — burning leads to a cold audience that's still 6 months from buying
- **Wide-angle "after" with telephoto "before"** — angle mismatch breaks the reveal
- **Single hook with no A/B** — hook variance is 300%+ on kitchen creative; 1 variant ≠ a test
- **Hiding pricing entirely** — 2026 buyer-journey research shows transparency outperforms; refacing's $20K vs full's $55K is a marketing asset
- **Ignoring saves as a metric** — saves outweigh likes 4-5x in the 2026 algo for high-ticket
- **One-size-fits-all framework** — refacing buyer ≠ full-remodel buyer; different funnel, different creative

---

## 13. Sources

### Industry data + creators
- [25 Viral Home Renovation Creators 2026 (Amra & Elma)](https://www.amraandelma.com/creators-with-viral-home-renovation-content/)
- [Marketing for Kitchen Remodelers — Top 22 Ideas (Townsquare)](https://www.townsquareinteractive.com/blog/kitchen-remodeling-marketing-ideas/)
- [Facebook Ads for Kitchen Remodeling — 7 Pro Tips 2026 (ClicksGeek)](https://clicksgeek.com/facebook-ads-for-kitchen-remodeling/)
- [How Much Do Kitchen Remodeling Meta Ads Cost 2026 (BuiltRight Digital)](https://builtrightdigital.com/kitchen-remodeling-meta-ads-cost/)
- [15 Best Home Renovation Ads 2026 (Zeely AI)](https://zeely.ai/blog/15-best-home-renovation-ads/)
- [Handoff — 5 Facebook Ad Types for Remodeling Lead Gen](https://www.handoff.ai/blog/5-facebook-ad-ideas-to-get-leads-for-your-remodeling-business)

### Buyer journey + timeline
- [Houzz — How to Create a Realistic Design and Construction Timeline](https://www.houzz.com/magazine/how-to-create-a-realistic-design-and-construction-timeline-stsetivw-vs~89877892)
- [BLANCO — Kitchen Remodel Timeline & Tips](https://www.us.blanco.com/blog/design-planning/kitchen-remodel-timeline/)
- [Houzz — Remodeling Your Kitchen in Stages: Planning and Design](https://www.houzz.com/magazine/remodeling-your-kitchen-in-stages-planning-and-design-stsetivw-vs~73043065)
- [Mega Kitchen and Bath — Setting a Kitchen Remodel Timeline in 7 Phases](https://megakitchenandbath.com/setting-a-kitchen-remodel-timeline/)
- [Commonwealth Contracts — Kitchen Remodel Timeline 2025](https://www.commonwealthcontracts.com/guides/kitchen-remodel-timeline)

### CPL + ad benchmarks
- [Meta Ads CPL Benchmarks by Industry 2026 (AdAmigo)](https://www.adamigo.ai/blog/meta-ads-cost-per-lead-benchmarks-industry-2026)
- [TikTok Lead Generation Guide 2026 (Lead-Gen Economy)](https://www.leadgen-economy.com/blog/tiktok-lead-generation-guide/)
- [TikTok Ads Cost by Industry 2026 (Stackmatix)](https://www.stackmatix.com/blog/tiktok-ads-cost-by-industry-2026)
- [TikTok vs Meta CPM Benchmark Data 2026 (Trendtrack)](https://www.trendtrack.io/blog-post/tiktok-vs-meta-cpm)
- [WebFX — 2026 TikTok Marketing Benchmarks](https://www.webfx.com/blog/social-media/tiktok-benchmarks/)

### Sub-niche + market data
- [2026 Kitchen Remodel ROI Report (KitchenCabinetKings)](https://kitchencabinetkings.com/2026-kitchen-roi-report)
- [Kitchen Cabinet Refacing ROI 2026 (PaylessKitchenCabinets)](https://paylesskitchencabinets.com/cabinet-refacing-roi-arcadia/)
- [Smart Kitchen Upgrades Worth Every Penny 2026 (HomeDecorExpert)](https://www.homedecorexpert.com/15-smart-kitchen-upgrades-worth-every-penny-before-you-remodel-in-2026.html)
- [Top 5 Cabinet Design Trends 2026 (Kitchen Saver)](https://www.kitchensaver.com/blog/kitchen-cabinet-design-trends-2026/)
- [Homeowner Expectations for Remodels 2026 (Eaglewoodworking)](https://www.eaglewoodworking.com/blog/homeowner-expectations-for-remodels-2026)
- [Kitchen Remodel Services Market Forecast 2026-2035 (Business Research Insights)](https://www.businessresearchinsights.com/market-reports/kitchen-remodel-services-market-113297)

### Format + algorithm
- [How to Go Viral on Instagram Reels in 2026 (Deftsoft)](https://deftsoft.com/how-to-go-viral-on-instagram-reels-in-2026-12-tactics-backed-by-real-data/)
- [Instagram Trends — May 2026 (NewEngen)](https://newengen.com/insights/instagram-trends/)
- [Top Facebook Ad Hook Patterns 2026 (Adligator)](https://adligator.com/blog/facebook-ad-hook-patterns-2026)
- [10 Viral Hook Templates 2026 (Virvid)](https://virvid.ai/blog/ai-shorts-script-hook-ultimate-guide-2026)
