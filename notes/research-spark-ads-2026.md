# Research: TikTok Spark Ads vs native ad upload (2026)

**Why this doc**: The viral lab already produced a 30-second cabinet-transformation story that's a candidate for paid distribution. The decision is whether to reupload it as a native non-Spark ad, post it organically and Spark-boost it, or recreate as a fresh ad asset. This doc validates the "Spark the organic" hypothesis with 2026 numbers, maps the workflow into our `lab/` pipeline, and surfaces failure modes that don't appear in [research-viral-ads-2026.md](research-viral-ads-2026.md) or [research-best-of-2026.md](research-best-of-2026.md).

> Sibling docs: [research-viral-ads-2026.md](research-viral-ads-2026.md) (PAS framework + AIGC compliance), [research-best-of-2026.md](research-best-of-2026.md) (organic algo benchmarks). Read both first — this doc skips ground they cover.

---

## 1. Bottom line

**Post organic first, Spark the winners. Don't run native non-Spark unless the post has no organic traction or the creator account isn't ours.**

Three numbers drive the conclusion:

| Metric | Native in-feed | Spark Ad | Delta |
|---|---|---|---|
| CTR | ~1.0% | 2.4% | **+140%** |
| CVR | 1.8% | 2.6% | **+44%** |
| 6s view rate | baseline | +134% | **2.34x** |

Source: [Digital Applied 2026 benchmarks](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry), [Amra & Elma Spark Statistics](https://www.amraandelma.com/tiktok-spark-ads-statistics/).

Spark carries a 29-38% **CPM premium** ($11.85 vs ~$9.16 in-feed avg) but that premium is dwarfed by the engagement-driven ranking lift. Net CPA is 40-60% lower for most consumer verticals ([3318 Creative](https://www.3318-creative.com/post/mastering-high-performing-tiktok-ad-creative-what-increases-roas-in-2026-for-scaling-brands)). For our cabinet pilot — already rendered, AIGC-disclosable, on a personal/agency-owned account — Spark is the dominant option.

**The single biggest "gotcha" for our lab**: AIGC label inheritance is one-way and time-locked. If we don't apply the label at organic post time, we cannot retroactively add it for the Spark Ad. This forces a workflow change in `lab/disclose.py` — disclosure has to fire **before** posting, not at ad-launch.

---

## 2. Performance delta (cited numbers)

### Headline benchmarks (2026)

| Metric | Native non-Spark in-feed | Spark Ad | Source |
|---|---|---|---|
| CPM | $9.16 cross-vertical avg | $11.85 (29% premium) | [Stackmatix](https://www.stackmatix.com/blog/tiktok-ads-pricing-2026), [Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry) |
| CPC | $1.02 cross-vertical avg | $1.41 (38% premium) | [Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry) |
| CTR | 0.84-1.0% | 2.4% | [WebFX 2026 benchmarks](https://www.webfx.com/blog/social-media/tiktok-benchmarks/) |
| CVR | 1.8% | 2.6% | [Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry) |
| Engagement rate | baseline | +142% | [Amra & Elma](https://www.amraandelma.com/tiktok-spark-ads-statistics/) |
| 6s view rate | baseline | +134% | [3318 Creative](https://www.3318-creative.com/post/mastering-high-performing-tiktok-ad-creative-what-increases-roas-in-2026-for-scaling-brands) |
| Video completion | baseline | +30% (TikTok internal) / +132% ([Hyperfocus](https://hyperfocus.tech/resources/tiktok-shop-spark-ads-strategy)) | varies |
| Effective CPA | baseline | -40 to -60% | [3318 Creative](https://www.3318-creative.com/post/mastering-high-performing-tiktok-ad-creative-what-increases-roas-in-2026-for-scaling-brands) |

### Named conversion-lift study

Quay (eyewear, 2025-26 TikTok Conversion Lift study) — Spark Ads vs control: +417% searches, +70% add-to-cart, +54% purchases, **+91% ROAS** ([Billo](https://billo.app/blog/partnership-ads-vs-spark-ads/)). This is the only public branded case study with attributed before/after numbers; most agency benchmarks are aggregated.

### Why Spark wins the auction even with higher raw CPM

TikTok's auction prices Spark Ads identically to in-feed at the bid level — there's no format upcharge ([WordStream](https://www.wordstream.com/blog/tiktok-ads-cost)). The CPM premium emerges from algorithmic delivery: native-feel content gets higher Engagement Score, Engagement Score lifts the relevance multiplier in the auction, relevance multiplier pulls down effective CPM. Stronger creative = cheaper distribution. Same mechanic as Meta's relevance score, but with ~40-50% cost gap between top-decile and median creative ([TikAdSuite](https://tikadsuite.com/blog/tiktok-cpm-rates/)).

### Spark's "second life" for fatigued in-feed ads

Counterintuitive 2026 pattern: **before killing a fatiguing native ad**, retag the same creative as a Spark Ad on the original organic post. The format "resets TikTok's distribution logic while keeping the social proof" ([TikAdTools fatigue guide](https://tikadtools.com/blog/tiktok-creative-fatigue/)). Worth a try when our cabinet ad enters fatigue (see §7).

---

## 3. Workflow integration

### The minimum viable Spark Ad path

1. **Creator (us)**: post the video organically from the TikTok account that owns the creative.
2. **Creator**: in TikTok app → Settings → Creator tools → Ad Settings → toggle on "Allow others to use my video as Spark Ads."
3. **Creator**: on the specific post → "..." menu → Ad Settings → Generate Code → pick duration (7/30/60/365 days) → copy.
4. **Advertiser (us, or client)**: in TikTok Ads Manager → Create Campaign → Use TikTok Posts → paste Spark Code → ad creates with original handle, captions, comments, likes attached.

Per-account ceiling: **10,000 active Spark Ads per Ads Manager account** ([TikTok docs](https://ads.tiktok.com/help/article/spark-ads)). Codes can be batched 20 at a time.

### The three authorization paths (for our agency context)

| Path | When to use | Setup cost | Limitation |
|---|---|---|---|
| **Spark Code** (most common) | Boosting a specific post; simple creator→agency handoff | None — code generated per post | Code expires (creator picks 7-365 days); manual copy/paste; one code per post |
| **TikTok Creator Marketplace (TTCM)** | Sourcing creators we don't already work with; brand-creator matching | Verified business account | Marketplace fees; not for posts we already own |
| **TikTok One** (the 2026 successor to TTCM) | Programmatic creator partnerships, integrates with Marketing API Organic endpoints | Business API + Organic API access | Still rolling out; documentation thin |

For UpMax's home-services clients, the realistic path is **Spark Code** (when client posts on their own TikTok) or **direct asset upload** (when we render the creative for them). TTCM/TikTok One only matter if we start sourcing third-party creators — out of scope for now.

### Marketing API automation — yes, but partially

The **TikTok Business API supports Spark Ads creation programmatically** via the `tiktok-business-api-sdk` ([official repo](https://github.com/tiktok/tiktok-business-api-sdk)) using `TT_USER` or `AUTH_CODE` identity types on the ad-creation endpoint. The Organic API (Accounts, Mentions, TikTok One, Discovery, **Spark Ads Recommendation**) is the parallel surface for managing the organic side ([WinningHunter](https://winninghunter.com/blog/tiktok-marketing-api), [TikTok API portal](https://business-api.tiktok.com/portal)).

What's automatable today:
- Querying our owned organic posts and pulling video stats (Organic API)
- Generating ad-account-side promotions for a post given a Spark Code (Marketing API)
- Bulk creating up to 10,000 Spark Ads per account
- Reporting roll-up of paid + organic engagement back to the original post

What's still manual:
- **Generating the Spark Code itself** — done in the creator's TikTok mobile app. No public endpoint to mint a Spark Code programmatically. Tools like [Influee](https://influee.co/solutions/tiktok-spark-ads), [Aspire](https://www.aspire.io), and [Statusphere](https://brands.joinstatus.com/tiktok-spark-code) just streamline the chase-the-creator part — they don't bypass the in-app step.
- AIGC label application — tied to organic post upload; no API hook to retroactively label.

### Agency workflow when the post lives on a CLIENT's account

Standard practice ([TikTok Creator Agency Business Center docs](https://ads.tiktok.com/help/article/how-to-set-up-a-creator-agency-business-center)):

1. Set up **Creator Agency Business Center** — links our agency BC to client BCs.
2. Client (or their creator) generates Spark Code for the chosen post.
3. Client shares Spark Code with us via secure DM/agency portal.
4. We launch Spark Ad from our Ads Manager, **billed to client's ad account** (via BC asset assignment) but managed by us.
5. Engagement rolls back to client's organic post — **client keeps the followers, comments, attribution**.

For UpMax this matters: cabinet client gets the engagement, we get the ad-spend management. No follower-portability problem (the ad doesn't need to live on the agency's TikTok). Same pattern works for HVAC/plumbing/electrical/roofing clients.

---

## 4. AIGC disclosure handling

### Inheritance rules

- **Spark Ads inherit the AIGC label from the underlying organic post.** If labeled organic, labeled Spark. If unlabeled organic, unlabeled Spark ([TikTok Ad Disclaimers help](https://ads.tiktok.com/help/article/add-disclaimers-to-ads)).
- **TikTok auto-detects AI content from C2PA metadata across 47+ AI platforms** (Higgsfield, Veo, Kling, Seedance all signal C2PA) and auto-applies the label at upload. Once auto-applied, **the creator cannot remove it** ([Audit Socials](https://www.auditsocials.com/blog/tiktok-ai-content-disclosure-rules-2026)).
- **You cannot retroactively add the AIGC label to an existing post and have it propagate to Spark Ads.** Once TikTok's system processes the creative, the label state is locked.

### What this means for our lab

Our cabinet-transformation pilot was rendered on Higgsfield (Veo 3.1 + Kling 3.0). C2PA metadata is auto-embedded by Higgsfield's render pipeline. So **if we already posted it organically, TikTok almost certainly auto-labeled it.** Worth verifying via the live post UI before assuming it's unflagged.

### Reach impact (good news)

TikTok has stated publicly that **the AIGC label is a disclosure mechanism, not a distribution signal** — confirmed in their 2025 Transparency Report ([Audit Socials](https://www.auditsocials.com/blog/tiktok-ai-content-disclosure-rules-2026)). The label doesn't reduce FYP reach. So the labeled-Spark-from-labeled-organic path is performance-neutral relative to unlabeled. The real risk is **non-disclosure leading to removal**, not labeled-content underperforming.

### The branded-content stacking trap

If we run a Spark Ad with a paid creator partnership, **AIGC label and Branded Content toggle are independent and both required.** Missing either = policy violation. Our lab rarely hits this (we own the creative), but if we ever Spark-boost a third-party creator's video about our client, both flags fire.

### EU AI Act overlay

EU AI Act enforcement starts **August 2, 2026** ([Audit Socials](https://www.auditsocials.com/blog/tiktok-ai-content-disclosure-rules-2026)) — fines up to €15M or 3% of global turnover for non-disclosure on EU-targeted distribution. TikTok's AIGC label satisfies the platform side, but the EU AI Act adds independent disclosure rules at the content level. For UpMax's US-only clients this is a deferred concern; flag it as a watch-item once any client targets EU.

---

## 5. Cost model

### Spark Ad CPM by vertical (2026)

| Vertical | Spark CPM range |
|---|---|
| Beauty / DTC ecom | $5-9 ([Hyperfocus](https://hyperfocus.tech/resources/tiktok-shop-spark-ads-strategy)) |
| Cross-vertical avg | $11.85 ([Stackmatix](https://www.stackmatix.com/blog/tiktok-ads-pricing-2026)) |
| Lead-gen / B2B / services | $8-15 (estimated, no published vertical-specific data) |
| Finance / legal | $15+ (CPC $1.71-1.92, CPM scales) ([Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry)) |

**Home services** (cabinet, HVAC, plumbing, electrical, roofing) sits between consumer-DTC and B2B — no published Spark CPM benchmark exists. Synthesis: **$8-15 CPM is a reasonable planning range**. Geo-targeting tightens auction competition (small markets = higher CPM); seasonality adds 40-60% in Q4.

### Hidden costs

| Cost | When it applies | Typical magnitude |
|---|---|---|
| **Creator licensing fee** | Boosting a creator's post we don't own | $200-2,000 per post, scales with follower count ([Influencers Time](https://www.influencers-time.com/tiktok-ad-budget-vs-creator-fees-a-cac-decision-framework/)) |
| **Authorization period extension** | Default Spark Code is 7-60 days; longer = renegotiation | Negligible if ours; flat fee if creator's |
| **Raw asset rights** (separate from Spark) | Want to repurpose for native ads, Meta, YouTube | Often 2-3x the Spark-only fee |
| **Bundled vs unbundled creator deals** | Best practice: split creation fee from distribution rights | Example: $2k licensing + $6k spend vs $8k bundled |
| **TikTok Business Center setup** | Agency-managed Spark Ads | Free, but ~1hr admin per client |
| **Agency Spark management retainer** | Top-7 agencies | $5,000+/mo minimum ([Influencer Marketing Hub](https://influencermarketinghub.com/tiktok-spark-ads-agency/)) |

For UpMax's case (we own the renders), only the ad spend itself is real cost. Per-week Spark test budget at 5 home-services clients × 2 active Spark Ads × $50/day × 7 days × 0.5 (one ad fatigues mid-week) ≈ $1,750/week per client = $8,750/week portfolio. Order of magnitude — refine when first campaign data lands.

### Minimum budget thresholds

- TikTok Ads Manager **minimum daily budget**: $20/day ad group, $50/day campaign ([Stackmatix](https://www.stackmatix.com/blog/tiktok-ads-cost-2026-pricing-breakdown)).
- Below ~$50/day Spark Ads can't exit learning phase reliably (need ~50 conversions in 7 days to optimize).
- Smart+ campaigns (now mandatory for shop-linked, increasingly default for non-shop) require higher floors — $100/day recommended.

---

## 6. Performance lifecycle

### Fatigue window

| Format | Prime window | Hard fatigue |
|---|---|---|
| Meta in-feed | 14-28 days | 30+ days |
| TikTok native in-feed | **7-10 days** | 14-21 days at high spend |
| TikTok Spark Ad | **same 7-10 days**, but with longer second-life potential | 21+ days viable with audience rotation |

Source: [TikAdTools fatigue guide](https://tikadtools.com/blog/tiktok-creative-fatigue/), [TikTok campaign lifecycle guide](https://tikadtools.com/blog/tiktok-campaign-lifecycle/).

Trigger thresholds:
- **CTR drops 30%+ from peak** → refresh.
- **Frequency >3.0 per user** → CVR drops 22%; >6 → CTR drops 31%.
- **Comments turn negative** ("seen this 100 times") → kill regardless of metrics.

### Can the same organic post be Spark'd multiple times?

**Yes** — same post can carry multiple Spark Codes simultaneously, each authorizing a different ad campaign. Same post can also be relaunched as a Spark Ad after fatigue; **distribution logic appears to reset** while social proof carries forward ([TikAdTools fatigue guide](https://tikadtools.com/blog/tiktok-creative-fatigue/)). This is the "second life" property unique to Spark.

### Spark performance vs organic performance — correlated, not independent

The post's organic engagement IS the social proof Spark relies on. Spark Ad on a post with 4,000 likes / 200 comments = the like/comment count is visible to ad viewers and does persuasion work no native ad can replicate. **Below ~500 organic engagements, Spark advantage collapses** — at that point a native non-Spark ad with stronger creative wins.

Practical floor: **don't Spark a post that hasn't earned at least ~1,000 views and ~100 engagements organically.** If our cabinet pilot doesn't clear that bar in its first 48 organic hours, it goes native or back to the kill pile.

### Modular hook-swapping to extend lifespan

Same body video, swap the 0-3s hook into 5 variants. Cheap hack to extend a winning concept past natural fatigue without re-rendering the full video. Spark + modular hooks is the 2026 max-efficiency play ([Creatify 2026 guide](https://creatify.ai/blog/tiktok-ads-complete-guide-to-creating-high-performing-creatives-in-2026)).

---

## 7. 2026 platform updates + cross-platform equivalents

### TikTok 2026 changes

- **Smart+ became default** for most campaign types; **GMV Max mandatory** for shop-linked campaigns since late 2025 ([Stormy AI](https://stormy.ai/blog/automating-tiktok-shop-ads-ai-agents-2026-framework)). Manual targeting is collapsing — algorithm picks audience.
- **TikTok One** (creator partnership platform) — successor to TTCM, deeper API integration with Spark.
- **Symphony Creative Studio** — TikTok's native AI fatigue-fighter. Upload one asset, AI generates variants. Direct competitor to our `lab/batch.py`. Worth comparing output quality.
- **Spark Ads share of paid impressions: 28% in 2026, projected 40% by Q4 2026** ([Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry)).

### Cross-platform equivalents

| Platform | Equivalent format | Key differences vs Spark | Relevance for our lab |
|---|---|---|---|
| **Instagram** | Boosted Reels (in-app) + Meta Partnership Ads (Ads Manager) | Partnership Ads allow caption/music edits on creator content; Spark is post-as-is. Codes don't expire by default. | High — UpMax clients will want IG presence; Partnership Ads = closest-equivalent workflow. |
| **Facebook** | Same Meta Partnership Ads, but only feed posts and Reels eligible (not Stories or text) | Co-branded headers (brand + creator names) | Medium — most home-services FB ads are non-Partnership for cost reasons. |
| **YouTube Shorts** | **Creator Partnerships Boost** (announced NewFronts 2026, replaces BrandConnect) | Integrates with Google Ads + DV360. **+30% conversion lift, +86% incremental ROAS vs paid social** per Google internal data. CPM $5-9, slightly higher than Spark. | Medium — only when client cares about YouTube. Watch closely — could become superior to Spark for higher-consideration purchases. |

Source synthesis: [Billo Partnership vs Spark](https://billo.app/blog/partnership-ads-vs-spark-ads/), [Tubefilter NewFronts 2026](https://www.tubefilter.com/2026/03/26/youtube-newfronts-2026-bring-build-boost/amp/), [Metricool Reels Ads 2026](https://metricool.com/facebook-reels-ads-guide/), [The Keyword on Creator Partnerships](https://www.thekeyword.co/news/youtube-creator-partnerships-platform).

**Strategic takeaway**: Spark Ads is no longer a TikTok-exclusive moat. By Q4 2026 we should expect parity workflows on all three big platforms. Building the lab to abstract over Spark / Partnership / Creator Boost (rather than hard-coupling to TikTok) future-proofs us.

---

## 8. Tool stack

### TikTok-native

- **TikTok Ads Manager** — primary creator. Manual flow.
- **TikTok Business Center** — multi-client/multi-account asset management for agencies. **Mandatory for our agency use.**
- **TikTok One / TTCM** — creator marketplace. Skip until we're sourcing third-party creators.
- **Symphony Creative Studio** — TikTok's AI variant generator. Worth benchmarking against `lab/batch.py`.

### Third-party SaaS (the Spark-specific layer)

| Tool | Differentiator | Pricing | Use for our lab |
|---|---|---|---|
| **[Influee](https://influee.co/solutions/tiktok-spark-ads)** | 90k+ creator marketplace + Spark Code library, payouts, raw-asset delivery | Subscription | Skip — we don't need third-party creators yet. |
| **[Aspire](https://www.aspire.io)** | Enterprise creator workflow + Spark licensing | Enterprise | Skip — too heavy for our scale. |
| **[Statusphere](https://brands.joinstatus.com/tiktok-spark-code)** | Spark Code chase-down automation | Subscription | Skip if we own creator. |
| **[CreatorIQ](https://www.creatoriq.com)** | Influencer ops at scale | Enterprise | Skip. |

For our use case (we own the creator account and the renders), **none of these add value.** We're better off direct via Ads Manager + the official Python SDK.

### GitHub repos worth wiring

| Repo | Use |
|---|---|
| **[tiktok/tiktok-business-api-sdk](https://github.com/tiktok/tiktok-business-api-sdk)** | Official SDK. Python module supports `TT_USER` / `AUTH_CODE` identity → Spark Ad creation. Foundation for `lab/spark.py`. |
| **[ldsink/python-tiktok-business-api-sdk](https://github.com/ldsink/python-tiktok-business-api-sdk)** | Python-only fork of the official SDK. Cleaner install. |
| **[singer-io/tap-tiktok-ads](https://github.com/singer-io/tap-tiktok-ads)** | ETL: pulls campaigns, ad groups, ads, reporting in JSON. Useful for `lab/learn.py` to ingest paid-side metrics. |
| **[ndinevski/ads-manager](https://github.com/ndinevski/ads-manager)** | Unified TikTok + Facebook SDK. Cross-platform abstraction (matches our future-proof goal from §7). |
| **[ysntony/tiktok-ads-mcp](https://github.com/ysntony/tiktok-ads-mcp)** | MCP server for TikTok Business API. Read-only. Drop-in for Claude Code workflows. |
| **[AdsMCP/tiktok-ads-mcp-server](https://github.com/AdsMCP/tiktok-ads-mcp-server)** | Full-feature MCP. Could let Claude operate ad accounts directly. |

**No GitHub repo specifically targets Spark Ads automation** — but Spark is just a flag in the standard ad-creation flow, so the SDKs above cover it.

---

## 9. Failure modes (negative findings)

### When Spark Ads UNDERPERFORM native

1. **Organic post has <500 engagements** — social proof is the entire moat. Without it, Spark is just a more expensive in-feed ad. **Bright-line rule for our lab**: 1,000 views + 100 engagements minimum before Spark.
2. **Creator-brand mismatch** — beauty creator selling cabinets won't convert no matter how many likes the post has. Audience interest, not just engagement, drives CVR. UpMax-internal: we need to verify the personal viral lab's audience is broadly home-services-curious before Sparking cabinet content.
3. **Pixel / attribution misalignment** — TikTok's attribution defaults to 7-day click + 1-day view in 2026. If our landing page pixel fires on the wrong event, "Spark Ads underperforming" is actually a tracking artifact, not a creative problem.
4. **Tight geo + narrow demo targeting** — kills the algorithm's ability to find pockets of high-intent users. Frequency climbs >3.0 fast, CVR collapses 22%+. Common failure mode for local home-services clients (e.g., one zip code).
5. **Stale creative held too long** — the second-life trick (§2) works but only once or twice. After the third Spark relaunch on the same post, the audience is genuinely saturated. Don't keep spamming.

### Compliance edges that ban accounts

1. **Boosting a creator's post without ad authorization** (using copies / re-uploads as native instead of Spark) — TikTok detects via content hash. Repeat → permanent ad-account ban ([Mega Digital](https://megadigital.ai/en/blog/tiktok-ads-automation-tools/)).
2. **Missing AIGC label on AI-generated Spark content** — Level 2 violation. Pauses ALL active creatives, kicks off compliance review of every linked Business Center account ([TikTok Ads Policies](https://tikadtools.com/blog/tiktok-ads-policies/)).
3. **Misleading before/after** in cabinet-transformation type content — TikTok's misleading-content policy triggers on unrealistic results. Our renders are stylized; flag risk = high. [TikTok misleading content policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content).
4. **Using unofficial scrapers / unauthorized API tooling** — fastest path to permaban. Stick to the official SDK.
5. **Cross-account contamination** — violation on one ad account hits trust scores of every linked Business Center account. For an agency this means one bad client can poison every other client's delivery.

### The negative finding worth highlighting

**Spark Ads is overhyped for low-engagement organic content.** The 2.4x CTR / 44% CVR uplift numbers in §2 assume the underlying post has earned genuine engagement. Without that, Spark just charges a 29-38% CPM premium for nothing. For UpMax this means the "Spark everything" instinct is wrong — we need an organic-engagement gate before promotion.

---

## 10. What this changes for the lab

### `render-NNN.json` schema additions

```json
{
  "spark_eligible": null,            // null | "candidate" | "promoted" | "rejected"
  "spark_eligibility_reason": null,  // string — why candidate or rejected
  "organic_post_url": null,          // TikTok post URL after organic upload
  "organic_views_at_24h": null,      // int — required for spark_eligible promotion
  "organic_engagements_at_24h": null,// int — likes + comments + shares + saves
  "organic_aigc_label_status": null, // null | "auto-applied" | "manual" | "missing"
  "spark_codes": [                   // array of active Spark Code records
    {
      "code": "ABC123",
      "ad_account_id": "...",
      "valid_from": "2026-05-08",
      "valid_until": "2026-06-07",
      "campaign_id": "...",
      "status": "active|fatigued|killed"
    }
  ],
  "spark_relaunch_count": 0,         // int — how many "second-life" Spark relaunches
  "platform_partnership_status": {   // for cross-platform abstraction
    "tiktok_spark": null,
    "meta_partnership": null,
    "youtube_creator_boost": null
  }
}
```

### `gallery_index.py` new badges + flags

- **`spark_eligible: candidate`** badge (purple "Spark?" tag) when organic_views_at_24h ≥ 1000 AND organic_engagements_at_24h ≥ 100. Surfaces in the "Promote" column.
- **`spark_eligible: promoted`** badge (green "Spark active") when at least one entry exists in `spark_codes` with `status: active`.
- **`organic_aigc_label_status: missing`** + `intended_use ∈ ("ad", "both")` → 🚨 hard-gate badge ("AIGC label missing — Spark blocked"). Refuses to surface the render as a Spark candidate.
- **Sort key**: in the Spark-eligibility column, sort descending by organic_engagements_at_24h. The top 3 are auto-promoted candidates each week.

### New `lab/spark.py` script (~3-4 hours of work)

Wraps `tiktok-business-api-sdk` for our four Spark operations:

```bash
# 1. Check organic eligibility (run after 24h on the organic post)
python lab/spark.py check render-001 --tiktok-post-url <url>
# Polls TikTok Organic API for views/engagements; updates render-001.json.

# 2. Launch Spark Ad
python lab/spark.py launch render-001 --spark-code ABC123 --daily-budget 50 --duration-days 7
# Creates campaign + ad group + Spark Ad via Marketing API.

# 3. Daily metrics pull
python lab/spark.py pull --since 2026-05-01
# Fetches CTR/CPM/CPC/CVR; appends to render JSON; tags fatigue when CTR drop >30%.

# 4. Second-life relaunch
python lab/spark.py relaunch render-001
# Increments spark_relaunch_count; spins up new Spark campaign on same post.
```

Auth via OAuth 2.0 → store refresh token in `.env` per ad account. Multi-tenant from day one (so we can run for 5+ home-services clients).

### `lab/disclose.py` workflow change

Currently disclosure fires at **render-time** for `intended_use=ad`. New rule: **disclosure must also fire BEFORE organic posting** of any AI-generated render that's a Spark candidate. Add `--organic-pre-flight` mode that bakes the AIGC overlay into the export and verifies C2PA metadata is present (so TikTok auto-label fires correctly).

### `lab/learn.py` new metrics

Add to the per-render score model:
- `spark_eligibility_signal` (boolean derived from 24h thresholds)
- `spark_ctr`, `spark_cvr`, `spark_cpm`, `spark_cpa` (lifecycle-aware)
- `organic_to_spark_ctr_ratio` (correlates organic engagement velocity with paid CTR — should be a strong signal once we have ≥10 Spark runs)

Goal: after 10-15 Spark Ads, `learn.py` can predict Spark CTR from organic 24h velocity. That's the trigger for auto-promotion.

---

## 11. Recommended workflow integration

### The new "render → promote" pipeline

```
[lab/render.py]
   │  intended_use=both, ad_platforms=[tiktok, meta]
   │  AIGC overlay + C2PA verify (lab/disclose.py --organic-pre-flight)
   ▼
[Manual] post organically to client TikTok account
   │  Creator generates Spark Code in app
   ▼
[lab/spark.py check render-NNN --tiktok-post-url <url>]   (24h after post)
   │  Auto-classify spark_eligible based on engagement thresholds
   ▼
[lab/gallery_index.py]   surfaces top Spark candidates this week
   │
   ▼
[Human gate] approve top 1-3 candidates per client
   │
   ▼
[lab/spark.py launch render-NNN --spark-code <code> --daily-budget 50]
   │
   ▼
[lab/spark.py pull --since X]   daily cron → metrics into render JSON
   │
   ▼
[lab/learn.py]   updates winners-DB with Spark-paid-side data; correlates to organic velocity
   │
   ▼
[Fatigue trigger: CTR drop 30%]
   │   ├── Option A: kill + replace (default)
   │   ├── Option B: lab/spark.py relaunch (second-life trick)
   │   └── Option C: modular hook swap (re-render hook, keep body)
```

### What NOT to build

- ❌ A creator-marketplace integration (Influee / Aspire / TTCM). We don't source third-party creators.
- ❌ Spark Code generation automation. The mobile-app step can't be automated; pretending otherwise will burn dev time. Just SOP it for clients.
- ❌ A separate native-non-Spark ad path. If the post isn't Spark-eligible (engagement floor missed), it goes back to the gallery for re-cut, not to a native ad.

### The decision tree (cabinet pilot, concretely)

1. Is the rendered video **AIGC-labeled and C2PA-verified**? If no → re-render with `disclose.py --organic-pre-flight` BEFORE organic upload.
2. Post organically to the client's TikTok account.
3. After 24h: organic views ≥ 1000 AND engagements ≥ 100? If no → kill, render next variant.
4. If yes: client generates Spark Code, hands off, we launch via `lab/spark.py launch`.
5. Run 7-10 days. Monitor CTR daily. At 30% drop → second-life relaunch (one shot) → if that fades, kill.
6. Feed `learn.py` with the full lifecycle: organic velocity → Spark CTR → fatigue point. After 10 cycles, the model predicts which renders will Spark well, and we can auto-promote.

---

## 12. The open questions (next research wave)

1. **Spark Code programmatic generation** — TikTok's roadmap may add this via Organic API in 2026. Worth re-checking in Q3.
2. **Symphony Creative Studio vs `lab/batch.py`** — head-to-head benchmark needed. If Symphony's variant quality matches Higgsfield Wan/Veo at lower cost, we should pipe through it for hook-swap variants.
3. **Spark Plus / creator splits** — rumored 2026 feature where Spark engagement carries paid revenue share to the creator. No public docs yet; flag for monitoring.
4. **Cross-platform abstraction layer** — once Meta Partnership Ads + YouTube Creator Boost mature, build a single `lab/promote.py` that routes the same render to all three with platform-specific disclosure overlays.
5. **Local home-services Spark CPM** — no public benchmark exists for cabinet/HVAC/plumbing/electrical/roofing. We'll generate the first by running campaigns and publishing the data internally.

---

## Sources

### TikTok official

- [TikTok Spark Ads Overview](https://ads.tiktok.com/help/article/spark-ads)
- [How to create Spark Ads for Manual and Search Campaigns](https://ads.tiktok.com/help/article/spark-ads-creation-guide)
- [TikTok Marketing API Help](https://ads.tiktok.com/help/article/marketing-api)
- [TikTok API for Business Portal](https://business-api.tiktok.com/portal)
- [Add disclaimers to ads in TikTok Ads Manager](https://ads.tiktok.com/help/article/add-disclaimers-to-ads)
- [Creator Agency Business Center setup](https://ads.tiktok.com/help/article/how-to-set-up-a-creator-agency-business-center)
- [Misleading and false content policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content)

### Performance benchmarks (2026)

- [Digital Applied — TikTok Ads Benchmarks 2026](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry)
- [Amra & Elma — Top 20 TikTok Spark Ads Statistics 2026](https://www.amraandelma.com/tiktok-spark-ads-statistics/)
- [3318 Creative — High-Performing TikTok Ad Creative 2026](https://www.3318-creative.com/post/mastering-high-performing-tiktok-ad-creative-what-increases-roas-in-2026-for-scaling-brands)
- [WebFX — 2026 TikTok Marketing Benchmarks](https://www.webfx.com/blog/social-media/tiktok-benchmarks/)
- [TikAdSuite — TikTok CPM Rates 2026](https://tikadsuite.com/blog/tiktok-cpm-rates/)
- [Hyperfocus — TikTok Spark Ads 132% Higher Completion 2026](https://hyperfocus.tech/resources/tiktok-shop-spark-ads-strategy)
- [Lebesgue — TikTok Ads Benchmarks 2026](https://lebesgue.io/tiktok-ads/tiktok-ads-benchmarks-for-ctr-cr-and-cpm)
- [Stackmatix — TikTok Ads Pricing 2026](https://www.stackmatix.com/blog/tiktok-ads-pricing-2026)
- [Stackmatix — TikTok Ads Cost Breakdown 2026](https://www.stackmatix.com/blog/tiktok-ads-cost-2026-pricing-breakdown)
- [WordStream — TikTok Ads Cost 2026](https://www.wordstream.com/blog/tiktok-ads-cost)
- [TikAdSuite — TikTok Conversion Rate Benchmarks 2026](https://tikadsuite.com/blog/tiktok-conversion-rate-benchmarks/)

### Workflow + lifecycle

- [TikAdTools — Spark Ads Complete Guide 2026](https://tikadtools.com/blog/tiktok-spark-ads/)
- [TikAdTools — TikTok Creative Fatigue 2026](https://tikadtools.com/blog/tiktok-creative-fatigue/)
- [TikAdTools — TikTok Campaign Lifecycle 2026](https://tikadtools.com/blog/tiktok-campaign-lifecycle/)
- [TikAdTools — TikTok Ad Best Practices 2026](https://tikadtools.com/blog/tiktok-ads-best-practices/)
- [Insense — TikTok Spark Ads Guide 2026](https://insense.pro/blog/tiktok-spark-ads)
- [Genviral — How to Get Spark Code 2026](https://www.genviral.io/blog/how-to-get-tiktok-spark-code)
- [Statusphere — Get Spark Ads Code](https://brands.joinstatus.com/tiktok-spark-code)
- [Strike Social — Activating Authorization Codes](https://strikesocial.com/blog/how-to-get-started-with-tiktok-spark-ads-a-step-by-step-guide-in-activating-authorization-codes/)
- [Creatify — TikTok Ads 2026 Complete Guide](https://creatify.ai/blog/tiktok-ads-complete-guide-to-creating-high-performing-creatives-in-2026)

### Compliance + AIGC

- [Audit Socials — TikTok AI Content Disclosure 2026](https://www.auditsocials.com/blog/tiktok-ai-content-disclosure-rules-2026)
- [TikAdTools — TikTok Ad Policies 2026](https://tikadtools.com/blog/tiktok-ads-policies/)
- [Audit Socials — TikTok Community Guidelines 2026](https://www.auditsocials.com/platforms/tiktok-community-guidelines)
- [Darkroom Agency — TikTok New Rules 2026](https://www.darkroomagency.com/observatory/what-brands-need-to-know-about-tiktok-new-rules-2026)

### Cross-platform equivalents

- [Billo — Partnership Ads vs Spark Ads](https://billo.app/blog/partnership-ads-vs-spark-ads/)
- [Billo — Partnership Ad Performance vs Brand Ads](https://billo.app/blog/partnership-ad-performance/)
- [Metricool — Instagram & Facebook Reels Ads 2026](https://metricool.com/facebook-reels-ads-guide/)
- [Tubefilter — YouTube NewFronts 2026 (Bring/Build/Boost)](https://www.tubefilter.com/2026/03/26/youtube-newfronts-2026-bring-build-boost/amp/)
- [The Keyword — YouTube Creator Partnerships Platform](https://www.thekeyword.co/news/youtube-creator-partnerships-platform)
- [Reshift Media — How to Set up Partnership Ads on Meta](https://www.reshiftmedia.com/how-to-set-up-partnership-ads-on-meta/)
- [Status — Instagram Partnership Ad Code](https://brands.joinstatus.com/instagram-partnership-ad-code)
- [Influencers Time — Always-On Paid Boost Cycles](https://www.influencers-time.com/always-on-paid-boost-cycles-for-creator-programs/)

### Automation + tools

- [Stormy AI — Automating TikTok Shop Ads with AI Agents 2026](https://stormy.ai/blog/automating-tiktok-shop-ads-ai-agents-2026-framework)
- [Mega Digital — TikTok Ads Automation Tools 2026](https://megadigital.ai/en/blog/tiktok-ads-automation-tools/)
- [WinningHunter — TikTok Marketing API Guide](https://winninghunter.com/blog/tiktok-marketing-api)
- [Segwise — Best AI Tools for TikTok Ads 2026](https://segwise.ai/blog/best-ai-tools-tiktok-ads-2026)
- [Influee — Spark Ads Platform](https://influee.co/solutions/tiktok-spark-ads)
- [Influencer Marketing Hub — 7 Best TikTok Spark Ads Agencies](https://influencermarketinghub.com/tiktok-spark-ads-agency/)
- [Influencers Time — TikTok Ad Budget vs Creator Fees](https://www.influencers-time.com/tiktok-ad-budget-vs-creator-fees-a-cac-decision-framework/)

### GitHub repos

- [tiktok/tiktok-business-api-sdk](https://github.com/tiktok/tiktok-business-api-sdk) — Official SDK (Python/Java/JS)
- [ldsink/python-tiktok-business-api-sdk](https://github.com/ldsink/python-tiktok-business-api-sdk) — Python-only fork
- [singer-io/tap-tiktok-ads](https://github.com/singer-io/tap-tiktok-ads) — Singer ETL tap
- [ndinevski/ads-manager](https://github.com/ndinevski/ads-manager) — Unified TikTok + Facebook Python SDK
- [ysntony/tiktok-ads-mcp](https://github.com/ysntony/tiktok-ads-mcp) — Read-only MCP for Claude
- [AdsMCP/tiktok-ads-mcp-server](https://github.com/AdsMCP/tiktok-ads-mcp-server) — Full-feature MCP

### Failure modes

- [Neal Schaffer — Why 80% of TikTok Brands Fail](https://nealschaffer.com/tiktok-organic/)
- [HiveHQ — 8 Spark Ads Best Practices 2026](https://www.hivehq.ai/blog/tik-tok-spark-ads-best-practices)
- [The Short Media — Troubleshooting TikTok Ad Campaigns](https://theshortmedia.com/troubleshooting-tiktok-ad-campaigns-when-metrics-dip/)
- [Stack Influence — TikTok Spark Ads 101](https://stackinfluence.com/blog/tiktok-spark-ads-101-guide-for-sellers-creators)
