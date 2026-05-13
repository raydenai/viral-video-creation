# Are we building the right thing? — Research Validation

**Date**: 2026-05-11
**Inputs**: Grok (web + X search, contrarian), deep-research subagent (web frontier evidence), Explore subagent (repo's own prior research files).

This report exists because the user asked "are we building the right thing?" Three independent research streams ran in parallel. Findings below are filtered for agreement (high confidence) and surfaced disagreements (where we have to make a judgment call).

---

## TL;DR — Where the three streams agree

1. **The 14-type taxonomy is directionally right but missing 2-3 high-performers and one entire growth segment.** Add **T6 Install time-lapse**, split **B1 → B1 Financing-offer + M6 Cost-breakdown teaching**, add **T8 Aging-in-place / universal design** (53% kitchen-remodel growth segment, near-zero saturation).

2. **AI-generated customer faces / photorealistic transformations destroy trust in this niche.** Grok was loud on this. Our own persona-bank research already flagged it. The pipeline must default to AI for B-roll + environment + stylized content, and require real photography or stylized illustration for anything that looks like a customer.

3. **Real on-site photography workflow is the missing critical module.** No one in the three streams is bullish on a 100% AI pipeline. The factory's defensibility is "real photos + AI assembly + brand pack" — not "AI everything."

4. **Pricing band for our 2-reel-6-post tier is $1,500-$2,400/month**, $3,000-$5,000/month for 16-20 piece tier. Margins look strong at our credit costs (~$30 compute/month per client → 85-95% gross margin even at the low end).

5. **"Cabinet store" is too narrow a wedge.** Reposition as "kitchen + bath showrooms + mid-market remodelers + DTC cabinet brands" — same engine, same archetype model, broader pain + better budgets.

---

## Where the streams disagreed

| Question | Deep-research | Grok | Our prior research | Verdict |
|---|---|---|---|---|
| Total taxonomy size | 14 → 17 (add 5) | 14 → 9 (cut 5) | 14 → 17 (split + add) | **Land at 17 types in menu; pick 5-7 per client in operational mix** |
| Custom approval portal | Don't address | Kill it, use Drive + Loom + Airtable | Don't address | **Keep portal as primary (70% built already), ship Drive-export as fallback for clients who refuse to log in** |
| Funnel mix (top:mid:bottom) | 55:30:15 for established showroom | Implied 50:30:20 | "Two-arc model" (dreaming + converting) | **50:30:20 default for established mid-market, override per archetype** |

---

## Critical additions (must-build)

### Add to taxonomy (v1.0 → v1.1)

| Code | Type | Why it must exist | Framework |
|---|---|---|---|
| **T6** | Install time-lapse / process build | All 3 streams flagged this. Top-performer in cabinet niche 2026 (Matt Moore Designs, @mobelsnekker). Sped-up vertical of the install itself; completion rate structurally high. | new — uses existing `kitchen-refacing-fast.yaml` beat structure |
| **T7** | ASMR / craftsmanship close-up | Deep-research evidence (@asmrkitchens 1.3M followers, @kitchendoorwraps 212K+ likes/video). Sound-design driven; no narration. Standalone audience. | new — `craftsmanship-asmr.yaml` |
| **T8** | Aging-in-place / universal design | 53% of 2026 kitchen remodels address special needs (up from 48%). Near-zero saturation. Our repo already has `kitchen-aging-in-place.yaml`. | existing — `kitchen-aging-in-place.yaml` |
| **M6** | Cost / what-you-get breakdown | DreamHomeRenosYYC viral case: "here's what $50K actually buys." Distinct from B1 financing. Sits in consideration phase, planning-stage buyer. | new — `cost-breakdown.yaml` (already exists in repo) |
| **M7** | "Get the look" celebrity remix | Wren Kitchens runs this with measurable success. High-share content (celebrity name is the hook). Better SEO than generic trend content. | new — `celebrity-remix.yaml` |
| **B5** | Seasonal / promo hook | Black Friday financing, spring remodel push, holiday-entertaining setups. Q1 + Q3 sales spikes in cabinet niche. Not in v1.0 at all. | new — `seasonal-promo.yaml` |

### Reframe (M2)

- **M2 was "Customer testimonial card (static from GBP)"** → reframe as **"Customer-voice content — short video preferred, static GBP card as fallback."** Static GBP-screenshot cards underperform; the dominant 2026 format is short video testimonial with project B-roll.

### Merge (M5 → M3)

- **M5 Team intro** standalone underperforms. Merge as a recurring sub-beat inside M3 Designer process. Studio McGee's growth confirms personal-brand content works embedded in process content, not isolated.

### Keep but tighten (T1)

- **T1 Style trend reel** survives, but the "Ins & Outs 2026" list format is the dominant 2026 pattern — explicit forecast/list framing, not generic style content.

---

## Build-plan adjustments

These five plan changes are direct outputs of the research. They should land in the plan file as v1.1.

### A. Add `lab/photo_ingest.py` as a Phase 2 module (was missing entirely)

Clients (especially cabinet stores) can drop their own photos + video into `clients/<slug>/raw-media/` organized by date + project. The pipeline:

1. Checks for matching real media before launching any AI-generation step
2. Uses real B-roll wherever available (better engagement, lower credit cost)
3. Falls back to AI only when no real media exists for the slot
4. Logs the real-vs-AI ratio per client per month — agencies that lean too heavily on AI will see retention drop

This is the **single most-important addition** from the research. Without it, the factory has a trust-ceiling that Grok and our own persona research both flagged.

### B. Ship a Drive-export fallback for clients who refuse the portal

Grok's point is fair: most cabinet/remodel agencies use Google Drive + Loom comments, and clients prefer the tools they already use. Keep our portal as primary (70% built, RLS, multi-tenant), but add `lab/drive_export.py` that generates a shareable Drive folder per month with:

- All 8 pieces (mp4 + png)
- A single `APPROVAL.md` with hyperlinks back to per-piece Loom recordings (you walk through each piece, send 1 Loom link)
- A Google Form or AirTable embed for approve/revise/reject

This delivery mode does NOT replace the portal. It runs alongside as a per-client toggle (`brand.yaml.delivery_mode: portal | drive_loom | both`).

### C. Add an AI-content trust gate to `compliance_check.py`

When a render targets a content type that involves a customer face (T3 transformation, M2 testimonial video, M3 designer-with-client), the compliance check enforces one of three modes:

1. **Real client photography exists** (in `clients/<slug>/raw-media/`) → use it
2. **Stylized illustration mode** (Pixar-fable style, not photoreal humans) → render with explicit "stylized illustration, not photoreal" prompt suffix
3. **Anonymized B-roll only** (no customer faces shown) → kitchen, hands, materials, room — never a face

Photorealistic AI-generated customer faces are blocked at render time. Override requires `--allow-photoreal-faces` flag with a written justification logged to a `policy_overrides/` folder.

### D. Reposition the agency wedge in brand-pack archetypes

`archetype` enum changes from:

- `high_end_custom_showroom`, `mid_market_remodeler`, `dtc_rta_cabinet_brand`, `internal_brand`

To:

- `kitchen_bath_showroom` (covers both high-end + mid-market design-led showrooms)
- `full_service_remodeler` (kitchen + bath + larger remodel contractors)
- `dtc_cabinet_brand` (Semihandmade-tier online cabinet sellers)
- `cabinet_dealer` (the original wedge — retail cabinet stores)
- `internal_brand` (our own — renovexus, mercilessnature)

This broadens addressable market without changing the engine. Funnel-mix defaults per archetype adjust per the research-recommended ratios (see below).

### E. Rebalance default funnel mixes per archetype

| Archetype | TOFU : MOFU : BOFU | Rationale (research-sourced) |
|---|---|---|
| `kitchen_bath_showroom` (high-end) | 70:20:10 | Studio-McGee-style — personality + portfolio + minimal direct-response |
| `kitchen_bath_showroom` (mid-market established) | 55:30:15 | Refill the pool while running promo windows |
| `full_service_remodeler` | 50:30:20 | Balanced; aging-in-place + financing windows matter |
| `dtc_cabinet_brand` | 50:30:20 | Aggressive retargeting + financing offers |
| `cabinet_dealer` | 60:25:15 | Local trust-building + occasional promo |
| `internal_brand` | (caller decides) | renovexus heavy top, mercilessnature pure top |

In count terms for an 8-piece month at 55:30:15 = roughly 4-5 top, 2-3 mid, 1-2 bottom. The current `funnel_mix: {top: 3, mid: 4, bottom: 1}` for high-end is BOFU-heavy and should flip toward top-heavy.

---

## Risks to watch (from contrarian streams)

| Risk | Stream | Mitigation |
|---|---|---|
| Cabinet/remodel owners distrust AI customer transformations → cancel after Q1 | Grok | Trust gate in `compliance_check.py` (C above) + photo_ingest workflow (A above) |
| 14 (now 17) types create approval friction; clients only need 3-4 reliable formats | Grok | Brand pack `funnel_mix.preferred_types` allowlist — operational mix is 5-7 winners, not all 17 |
| Custom portal has low adoption; clients prefer Drive + Loom | Grok | Drive-export fallback (B above) per `brand.yaml.delivery_mode` flag |
| "Cabinet store" too narrow a wedge | Grok | Reposition (D above), broaden archetype list |
| 80/20 TOFU/BOFU split is too top-heavy / too bottom-heavy depending on archetype | Deep-research | Per-archetype mix (E above), not single default |
| Aging-in-place segment ignored | Repo prior research + deep-research | New T8 type, existing framework `kitchen-aging-in-place.yaml` |
| Refacing has different funnel from full remodel | Repo prior research | Existing `kitchen-refacing-fast.yaml` already in frameworks; assign as default for `cabinet_dealer` + DTC archetypes |

---

## What we DON'T change

- **Production engine** (lab/render.py, polish.py, score.py, montage.py, disclose.py) — research validates it. Engine stays.
- **38 framework YAMLs** — most are reused as-is. Adding 4-5 new framework YAMLs for the new types.
- **Higgsfield + Orpheus + ffmpeg stack** — credit costs are at the low end of the industry's per-piece cost. Margin is fine.
- **Approval portal as primary delivery** — Drive-export is a fallback, not a replacement. The portal will be the long-term advantage as we scale to 10+ clients.

---

## Pricing reality check (vs. our cost model)

| Tier | Industry retainer (2026) | Our credit cost | Gross margin |
|---|---|---|---|
| Entry (2 reels + 6 posts) | $1,500-$2,200/mo | ~$30 compute | 95-97% |
| Mid (4 reels + 8 posts + 4 stories) | $2,500-$3,500/mo | ~$70 compute | 95-97% |
| Premium (8 reels + 12 posts + 4 stories + 2 blogs) | $3,500-$5,000/mo | ~$140 compute | 95-97% |

These margins ASSUME automated rendering + AI ingredients. The trust gate (C above) means some pieces require manual photo work — that's labor cost, not Higgsfield cost. The "real cost" per client per month including 2-4 hours of human QC + occasional revision time is probably $200-$400, putting margins more realistically at 80-90% at the entry tier, 85-92% at premium.

Still healthy. Significantly better than the industry's $300/post cost benchmark, which assumes human content production all the way through.

---

## Bottom line

**Yes, we're building the right thing. But:**

1. Add `lab/photo_ingest.py` (real-media-first pipeline) — most-important addition
2. Bump taxonomy 14 → 17 (add T6, T7, T8, M6, M7, B5; merge M5; reframe M2)
3. Ship Drive-export fallback alongside portal
4. Add AI-content trust gate to compliance check
5. Broaden archetype enum + rebalance default funnel mixes per archetype
6. Reposition agency wedge: kitchen + bath + remodel, not just "cabinet store"

These six changes turn the factory from "could win" to "should win." Without them, we ship faster but ceiling out somewhere around client #5 when retention drops because everything looks AI-generated.

---

## Source confidence

- **High**: install time-lapse as missing type (3/3 streams), cost-breakdown vs financing split (2/3 streams + repo evidence), aging-in-place gap (2/3 streams + repo built the YAML), AI trust concern (Grok + repo persona docs), $1,500-$2,400 pricing band (Grok + deep-research)
- **Medium**: 17-type taxonomy size (deep-research vs Grok disagree on direction), funnel mix ratios (3 different recommendations, picked middle), Drive-export fallback (Grok strong, others silent)
- **Low**: M7 celebrity remix necessity (deep-research only), B5 seasonal explicit type (could fit inside B4 lead-magnet)

When in doubt, the high-confidence items move first. The low-confidence items are flagged in the taxonomy doc but not implemented in Phase 2.
