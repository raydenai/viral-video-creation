# Content Taxonomy (17 types, was 14)

**Status**: Canonical. Version 1.1. Updated 2026-05-11 after research validation (see [research-validation-2026-05-11.md](research-validation-2026-05-11.md)).

> **Note on the name**: filename retains `content-taxonomy-14.md` for stable URLs. The taxonomy itself is now 17 types (7 top + 6 mid + 4 bottom). Filename will update at v2.0.

Every piece produced by the cabinetboost factory maps to one of the 17 types below. Funnel-aware: T = top, M = mid, B = bottom. Each type binds to an existing framework YAML so calendar generation is deterministic.

**The taxonomy is a menu, not a prescription.** Each client's `brand.yaml` defines an operational mix of 5-7 preferred types — not all 17. Grok's contrarian feedback was clear: too many types = approval friction. The full menu exists for variety across many clients; any one client gets a tight rotation.

---

## Top-funnel — Awareness (algorithmic reach)

**Goal**: maximum impressions, save-worthy, viral hook. Sarah doesn't know you yet — make her stop scrolling.

| Code | Type | Framework | Hook pattern | Format |
|---|---|---|---|---|
| **T1** | Style trend / forecast ("Ins & Outs 2026" list format) | [`listicle-shock-reveal.yaml`](../frameworks/listicle-shock-reveal.yaml) | "Top 5 cabinet trends for 2026" / "These are about to be everywhere" | Reel only |
| **T2** | Behind-the-scenes | [`monologue.yaml`](../frameworks/monologue.yaml) + B-roll | "Day in the life of installing a $40K kitchen" | Reel (15-30s) |
| **T3** | Customer transformation (before/after) | [`kitchen-before-after-reveal.yaml`](../frameworks/kitchen-before-after-reveal.yaml) | "This kitchen sold the house" | Reel (mini or 24-30s) |
| **T4** | Myth-busting + designer red-flags | [`kitchen-mistake-reveal.yaml`](../frameworks/kitchen-mistake-reveal.yaml) | "'Real wood always wins?' Actually..." | Reel or static |
| **T5** | Educational explainer (material / hardware / sourcing) | [`monologue.yaml`](../frameworks/monologue.yaml) | "RTA vs. frameless — explained in 30 seconds" | Reel or static |
| **T6** ★ | Install time-lapse / process build | new: `install-timelapse.yaml` (Phase 2) | "We built this in 3 days. Watch." | Reel (15-30s, sped 4x-8x) |
| **T7** ★ | ASMR / craftsmanship close-up | new: `craftsmanship-asmr.yaml` (Phase 2) | No talking. Just sound + sight. | Reel (10-20s) |
| **T8** ★ | Aging-in-place / universal design | [`kitchen-aging-in-place.yaml`](../frameworks/kitchen-aging-in-place.yaml) | "Designed for the next 30 years in your home" | Reel (15-25s) |

★ = added in v1.1 from research

---

## Mid-funnel — Consideration (saves + shares)

**Goal**: deepen trust. Sarah saved a top-funnel post and is researching. Give her something to send her partner.

| Code | Type | Framework | Hook pattern | Format |
|---|---|---|---|---|
| **M1** | Showroom feature (incl. shopping-the-showroom POV) | [`product-demo.yaml`](../frameworks/product-demo.yaml) | "New collection arrived — first look" | Static OR 8s mini-reel (auto) |
| **M2** ⟳ | Customer-voice (video preferred, static GBP card as fallback) | new: `testimonial-video.yaml` + `testimonial-card-static.yaml` | Direct quote, real video > static, real B-roll | Video (default) OR static fallback |
| **M3** | Designer process + AMA + team intro *(M5 merged here)* | [`hook-story.yaml`](../frameworks/hook-story.yaml) | "What happens in a design consultation" / "Ask a kitchen designer anything" | Reel (15-25s) |
| **M4** | Material comparison reel | [`transformation.yaml`](../frameworks/transformation.yaml) | "Quartz vs. granite — which one wins?" | Reel |
| **M6** ★ | Cost / what-you-get breakdown | [`cost-breakdown.yaml`](../frameworks/cost-breakdown.yaml) (already exists) | "What does $50K actually buy?" / "$32K remodeler vs $14.8K cabinets + $4.2K install" | Reel or carousel |
| **M7** ★ | "Get the look" celebrity remix | new: `celebrity-remix.yaml` (Phase 3+) | "Get the look: Kendall Jenner's kitchen, under $40K" | Reel or carousel |

★ = added in v1.1 from research
⟳ = reframed in v1.1 (was static-only "testimonial card")
M5 was Team intro — merged into M3 per Studio McGee evidence (personal-brand content works embedded in process, not isolated).

---

## Bottom-funnel — Decision (CTR + leads)

**Goal**: convert intent. Sarah is ready for the smallest possible next step.

| Code | Type | Framework | Hook pattern | Format |
|---|---|---|---|---|
| **B1** | Financing offer (face-to-camera, transparent terms) | [`kitchen-financing-explainer.yaml`](../frameworks/kitchen-financing-explainer.yaml) | "$0 down, 0% APR for 24 months" / "Example: $250/mo, no prepayment penalty" | Reel or static |
| **B2** | Quote walkthrough | [`proof-stack.yaml`](../frameworks/proof-stack.yaml) | "How our quote works, no surprises" | Reel |
| **B3** | Warranty + guarantee | [`monologue.yaml`](../frameworks/monologue.yaml) | "Why our warranty is the longest in the industry" | Static (default) |
| **B4** | Lead-magnet offer | [`pas-ad.yaml`](../frameworks/pas-ad.yaml) | "Free design consultation this week only" | Static OR mini-reel (auto) |
| **B5** ★ | Seasonal / promo hook | new: `seasonal-promo.yaml` (Phase 3+) | "Spring remodel: $5K off when you book by April 30" / "Black Friday financing" | Reel or static |

★ = added in v1.1 from research

---

## Format decision rules (when `brand.yaml.post_format_default: auto`)

- **All T1-T8**: reel by default (top-funnel reach plays). T7 ASMR especially benefits from sound-on autoplay.
- **M1**: static by default; mini-reel if collection has motion-worthy detail
- **M2**: **video preferred** (research showed static GBP cards underperform). Static fallback only if no client video/B-roll exists yet.
- **M3, M4**: always reel
- **M6**: reel (cost-breakdown narrative) OR carousel (number-heavy comparison)
- **M7**: reel
- **B1**: face-to-camera reel (research-validated as most effective for financing)
- **B2**: reel
- **B3**: static (warranty terms read better than spoken)
- **B4, B5**: static default; mini-reel when offer is time-sensitive

---

## Default funnel mix per archetype (rebalanced from research)

Each client's `brand.yaml.archetype` determines default funnel ratio. Manual override per month allowed.

| Archetype | TOFU : MOFU : BOFU | Rationale |
|---|---|---|
| `kitchen_bath_showroom` (high-end / Studio McGee tier) | 70:20:10 | Personality + portfolio drives inbound; minimal direct-response |
| `kitchen_bath_showroom` (mid-market established) | 55:30:15 | Refill the pool while running promo windows |
| `full_service_remodeler` | 50:30:20 | Balanced; aging-in-place + financing windows matter |
| `dtc_cabinet_brand` | 50:30:20 | Aggressive retargeting + financing offers |
| `cabinet_dealer` (retail showroom) | 60:25:15 | Local trust-building + occasional promo |
| `internal_brand` | (caller decides) | renovexus heavy top; mercilessnature pure top |

These are starting points. After 60-90 days of performance data, `lab/retro.py` auto-adjusts per actual save-rate signals.

---

## Operational mix per client (5-7 types, NOT all 17)

The factory's defensible advantage is variety across many clients. Any single client gets a **tight rotation of 5-7 types**, chosen at onboarding via `brand.yaml.content_targets.preferred_types`:

```yaml
content_targets:
  preferred_types: [T1, T3, T4, T6, M2, M6, B1]   # 7 types this client uses
  avoid_content_types: [T7, M7, B5]               # explicit no-go
```

The plan generator (`lab/calendar.py`) only samples from `preferred_types` when building the monthly plan. This is the answer to Grok's contrarian critique that too many types create approval friction.

---

## Refresh cycle

Lock the operational mix for 90 days. After that:

1. `lab/retro.py` produces a score sheet ranking the 5-7 types by save-rate and engagement
2. Bottom-ranked type gets demoted; promoted type from the menu replaces it
3. Update `brand.yaml.content_targets.preferred_types` and lock again for next 90 days

Goal: keep the rotation fresh without forcing the client to learn 17 new formats every month.

---

## Versioning

- **v1.0** (2026-05-11 morning): 14 types (5+5+4). Initial draft.
- **v1.1** (2026-05-11 afternoon): 17 types. Research-validated. Added T6, T7, T8, M6, M7, B5. Merged M5 into M3. Reframed M2 to video-first.
- **v2.0** (future): re-evaluate after 90-day retro on first 3 cabinetboost clients.
