# Brand Pack Spec — `clients/<slug>/brand.yaml`

**Status**: Canonical schema. Version 1.0, locked 2026-05-11. Every render reads this file as the single source of truth.

The brand pack is one YAML file per client (or per internal brand). It defines every piece of identity, every compliance gate, every budget rail, and every performance target that drives a month's production.

---

## Full schema (annotated)

```yaml
# ─── identity ─────────────────────────────────────────────
client_slug: smith-kitchens                    # filesystem-safe, kebab-case, MUST match folder name
client_name: "Smith Kitchens of Dallas"        # display name (used on cards + invoices)
website: smithkitchens.com                     # bare domain, no scheme
archetype: high_end_custom_showroom            # required — see "Archetypes" below

# ─── Google Business Profile ──────────────────────────────
gbp_url: https://g.page/r/...                  # the share URL
gbp_place_id: ChIJ...                          # Google Places place_id (Places API uses this)

# ─── brand visual identity ────────────────────────────────
brand:
  logo: clients/smith-kitchens/logo.png        # required; transparent PNG; ≥512px square; rel. to repo root
  logo_dark: clients/smith-kitchens/logo-dark.png  # optional; used on light backgrounds
  primary_color: "#1A3A52"                     # hex; used for headers, CTAs, accents
  secondary_color: "#D4A574"                   # hex; used for highlights, stripes
  font_heading: "Inter Bold"                   # must be installed in lab/fonts/ OR a system font
  font_body: "Inter Regular"
  voice_tone: "warm, professional, no jargon"  # one-line; injected into Veo + Orpheus prompts
  cta_text: "Book your free design consult"    # the actionable verb phrase shown on B-funnel pieces
  cta_url: smithkitchens.com/quote             # the landing URL behind the CTA

# ─── content production rules ─────────────────────────────
content_targets:
  reels_per_month: 2                           # contractual minimum
  posts_per_month: 6                           # contractual minimum
  funnel_mix: {top: 3, mid: 4, bottom: 1}      # auto-set by archetype; manual override allowed
  post_format_default: auto                    # static | mini_reel | auto
  avoid_content_types: []                      # e.g. ["B3"] if client has no warranty story
  posting_cadence: weekly_drip                 # weekly_drip | day_one_dump | custom
  preferred_days: [Tue, Thu, Sat]              # for weekly_drip — pieces rotated across these days
  posting_window_local: "10:00-14:00"          # client's local time
  timezone: "America/Chicago"                  # IANA timezone

# ─── testimonials (compliance-gated) ──────────────────────
testimonials:
  - name: "Jenny K."                           # first name + last initial (privacy default)
    rating: 5                                  # 1-5 integer
    text: "They walked us through every step. Felt like family by the end."
    date: 2025-12-15                           # original review date (used for freshness check)
    permission_granted: true                   # HARD GATE: false → compliance_check.py blocks renders
    permission_evidence: clients/smith-kitchens/permissions/jenny-k.eml.pdf
    source: gbp_manual_paste                   # gbp_manual_paste | gbp_places_api | client_supplied

# ─── budget rails ─────────────────────────────────────────
cost_ceiling:
  monthly_credits_max: 250                     # hard stop — calendar.py refuses to batch over this
  monthly_dollar_max: 50                       # informational only

# ─── revision contract ────────────────────────────────────
revision_policy:
  rounds_included: 2                           # rounds covered by monthly retainer
  extra_round_credit_budget: 40                # max credits per ADDITIONAL revision round

# ─── performance feedback loop ────────────────────────────
performance_targets:
  reels_save_rate_floor: 0.018                 # below this triggers framework swap next month
  posts_engagement_floor: 0.025
```

---

## Required fields

The following fields MUST exist or `compliance_check.py` blocks production:

- `client_slug` (kebab-case, matches folder)
- `client_name`
- `archetype` (one of: `high_end_custom_showroom`, `mid_market_remodeler`, `dtc_rta_cabinet_brand`, `internal_brand`)
- `brand.logo` (file exists, ≥512px square)
- `brand.primary_color`, `brand.secondary_color` (valid hex)
- `brand.cta_text`, `brand.cta_url`
- `content_targets.reels_per_month`, `content_targets.posts_per_month`
- `testimonials[].permission_granted == true` for every testimonial referenced in any plan
- `cost_ceiling.monthly_credits_max`

Internal brands (`renovexus`, `mercilessnature`) can skip testimonial permission gates by setting `archetype: internal_brand` — `compliance_check.py` treats those differently.

---

## Archetypes

`archetype` is required and drives the default `funnel_mix`. Override per-month is allowed in plan.yaml.

| Archetype | Default `funnel_mix` | When to use |
|---|---|---|
| `high_end_custom_showroom` | `{top: 3, mid: 4, bottom: 1}` | Boutique designers, $80K+ avg ticket, long sales cycle |
| `mid_market_remodeler` | `{top: 4, mid: 3, bottom: 1}` | Regional kitchen/bath remodelers, $25-60K avg ticket |
| `dtc_rta_cabinet_brand` | `{top: 4, mid: 2, bottom: 2}` | Direct-to-consumer RTA, $4-12K avg, faster purchase velocity |
| `internal_brand` | (caller decides) | Our own brands — renovexus, mercilessnature. No client-approval flow. |

---

## File layout per client

```
clients/<slug>/
├── brand.yaml                                # this file
├── logo.png                                  # transparent PNG, ≥512px
├── logo-dark.png                             # optional, for light backgrounds
├── fonts/                                    # custom fonts if not system fonts
│   └── ClientCustom-Bold.ttf
└── permissions/                              # one file per testimonial (email/text/signed PDF)
    ├── jenny-k.eml.pdf
    ├── michael-r.png
    └── sarah-t.pdf
```

---

## Validation

```bash
./venv/bin/python lab/compliance_check.py \
  --brand clients/smith-kitchens/brand.yaml
```

Exit code 0 → ready to render. Non-zero → blocks with a structured error per failed gate.

---

## Versioning

The schema version is implicit in the date of this spec. Breaking changes to required fields require:

1. A migration helper (`lab/brand_upgrade.py <slug> <from-version> <to-version>`)
2. A deprecation note in the brand.yaml comment header
3. A `verify-done` smoke test against all existing brand.yaml files

Current spec version: `brand-pack-v1.0` (2026-05-11).
