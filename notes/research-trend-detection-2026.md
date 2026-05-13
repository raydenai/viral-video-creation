# Trend Detection 2026 — Knowing What to Render NEXT

> Status: research-only. No code yet. Companion docs: `research-best-of-2026.md` (hooks/algos), `research-viral-ads-2026.md` (ad frameworks), `oss-fallback.md` (OSS models). This doc is exclusively about *which topic/sound/format* to render next, not how to render it.

## 1. Why this doc

The lab can render a 30s vertical for ~83 credits. That makes "what should we render?" the binding constraint, not "can we render?". Right now the user picks topics by gut, which works until the cabinet niche saturates or a HVAC trend has already peaked by week-3. This doc maps the 2026 landscape of programmatic and semi-programmatic trend signals so we can wire one signal — not ten — into a weekly `lab/trends.py` scan, and use the output to bias batch generation toward formats/sounds/pain-points that are *rising*, not *peaked*.

## 2. The core insight

**Systematic trend detection beats gut on two specific axes only:** (a) catching an audio trend in the 0–7 day window when the algorithm gives outsized boost (TikTok rewards early adopters of a sound by 2–10x impressions vs. the same content posted at saturation), and (b) cross-platform lead-lag arbitrage — TikTok leads Reels by 3–14 days on audio, so a Tuesday TikTok trend signal becomes Friday's Reels render queue. Everything else (long-tail SEO trends, seasonal demand spikes, "Meta Trends" reports) is a slower-moving content-strategy layer that you can do quarterly and gut-check fine. **The 80/20 of trend detection for this lab is two narrow signals: rising TikTok sounds and rising Reddit pain-points in trade subreddits.** Don't build a trend-prediction empire; build a 30-line cron that gets you one weekly digest and saves the rest of your time for rendering.

## 3. Per-source deep-dives

### 3.1 TikTok Creative Center (the trend gravity well)

**Status:** Creative Center itself is a *browser tool*, not an API. Free, no login required. UI gives Top Ads, Trending Hashtags, Trending Sounds, Trending Creators, Top Products — all filterable by country and 7/30/120-day window.

**Official API path (commercial use):**
- `developers.tiktok.com` exposes the **Discovery API**, **Search API**, **Hashtag Analytics API** (expanded in 2025 — now returns audience demos, country origin, *associated sounds per hashtag*, and historical velocity), and the **Creator Search Insights API** (new in 2026 — first endpoint with demographic data without per-creator OAuth).
- **Research API is academic-only in 2026.** Tightened explicitly to verified non-profit universities in US/EU. Commercial use is blocked. Don't waste time applying.
- Rate limits where disclosed: Research API = 1000 req/day, 100k records/day. Commercial endpoints don't publish hard numbers; expect throttling at the app-credential level.
- Token gotcha (2026): TikTok access tokens **expire silently**. Build refresh monitoring from day one or prepare for 3 a.m. cron failures.

**Unofficial scrape path:**
- **Apify Creative Center scrapers** (`doliz/tiktok-creative-center-scraper`, `automation-lab/tiktok-trends-scraper`). Playwright-driven, no TikTok account needed. Returns structured JSON for hashtags/sounds/creators/videos with country + window filters. Pricing is per-Actor-run, not per-API-call.
- **`davidteather/TikTok-Api`** (6.3k stars, actively updated May 2026) — Python wrapper around TikTok's internal endpoints. Rate-limit fragile, breaks every few months when TikTok ships counter-measures, but free.
- **Ethics/legality:** Creative Center is a public advertiser tool — scraping it is in a gray zone but it's TikTok's own marketing surface, so the case for "commercial misuse" is weaker than scraping FYP or user data. April 2026 ToS update *did* explicitly extend scraping prohibitions to Commercial Content Library where CCL applies. For a personal lab pulling a weekly digest at low volume: low risk, low ethical concern. For a SaaS reselling the data: don't.

**Recommendation for the lab:** Use the Apify Creative Center actor weekly via API call (one run = one weekly digest, costs cents). Skip the official Discovery API — application overhead isn't worth it for a personal lab.

### 3.2 Google Trends (best free signal, with caveats)

**State of pytrends:** **archived April 17, 2025**, GitHub repo read-only, 3.69k stars frozen. Still installs and runs, but unmaintained — when Google shifts their internal widget endpoints, pytrends silently breaks. **Do not build new pipelines on it.**

**Official Google Trends API (2025 launch):** still in alpha, limited endpoints, low quotas, hard to get access. Not production-ready for a personal lab in May 2026.

**Live alternatives (ranked by fit for this lab):**

| Tool | Pricing (2026) | Notes |
|---|---|---|
| **`pytrends-modern`** (yiromo) | Free, OSS | Community fork; retry logic + async; same fundamental fragility as pytrends |
| **`trendspyg`** (flack0x) | Free, OSS | "188k+ config options"; smaller community, 27 stars |
| **Apify Free Google Trends Scraper** (`s-r/free-google-trends-scraper`) | $0.005 / trend_query | Cheapest robust option. Returns interest-over-time + top + rising related queries + topics. Synthetic GA cookies + Chrome 131 TLS impersonation handles RELATED_TOPICS endpoint (the strictest one). |
| **SerpApi** | $25/mo for 1k searches; $75/mo for 5k | Reliable, JSON-clean, but credits shared across all SerpApi endpoints |
| **Glimpse API** | $49/mo Pro plan (or $99/mo on some pricing pages); 10 free lookups/mo | Real *absolute* search volume (not 0–100 index), 12-month forecast, growth rates. Premium price, premium data. |
| **ScrapingBee / Bright Data** | Custom | Enterprise scale, overkill for a personal lab |

**Best-practice for niche-specific weekly rising-queries reports:**
1. Pick 5–10 seed keywords per niche (e.g., for cabinet: "kitchen remodel cost", "cabinet refacing", "white oak cabinets"; for HVAC: "ac not cooling", "hvac filter cost", "heat pump worth it").
2. Run rising related queries weekly (Apify actor, ~$0.05/week).
3. Sort by `extracted_value` (the percent rise number Google returns).
4. Filter out junk (brand names, geo-only modifiers).
5. Output top 10 rising queries per niche → add to weekly digest.

**Limitations:**
- **Sample bias.** Trends data is normalized 0–100 against the time window; you can't compare absolute volume between two queries without an enrichment tool like Glimpse.
- **Geographic skew.** Default is worldwide; for home-services you almost always want `geo='US'` (or specific DMA codes for hyper-local plays — though DMA filtering eats sample size hard).
- **Lag.** Trends data is roughly 1–3 days behind real-time. Fine for weekly cadence, useless for breaking-news reactivity.

### 3.3 Reddit — the pain-point goldmine (post-API-shutdown)

**The 2023 API repricing changed everything.** Commercial use now requires a contract, $0.24 per 1,000 calls for paid tiers. Free tier survives for personal projects + bots inside a 60 req/min limit.

**PRAW (`praw-dev/praw`):** 4.1k stars, actively maintained May 2026. Still the right starting point for a personal-scale lab. Works with the free tier as long as you respect 60 req/min and OAuth properly.

**Pushshift is dead** for public use. PSAW repo is archived. Historical academic access exists for vetted researchers only. **PullPush** (pushshift.io successor) is the current public fallback for deleted-post recovery and historical search; the Apify Reddit scraper uses it as part of its fallback chain.

**Filter strategy for trade-specific subreddits (pain-point gold):**

Recommended subreddits to monitor for the user's niches:
- Plumbing/HVAC/electrical: `r/Plumbing`, `r/hvacadvice`, `r/HVAC`, `r/electricians`, `r/AskElectricians`, `r/Roofing`, `r/HomeImprovement`, `r/HomeMaintenance`, `r/DIY`
- Cabinet/remodeling: `r/Cabinetry`, `r/Kitchen`, `r/Renovations`, `r/HomeDecorating`, `r/Carpentry`
- General DTC / brainrot adjacent (for breadth): `r/BuyItForLife`, `r/Frugal`, `r/declutter`

**Pull pattern:**
1. PRAW `subreddit.top(time_filter='week', limit=100)` per subreddit.
2. Filter to posts where title starts with question patterns: `how do I`, `is it normal`, `why does`, `how much should`, `should I`, `wtf`, `is this`, `am I crazy`. These are 2x as likely to be pain-points than venting.
3. Extract title + top-3 comments.
4. Run sentiment (negative skew = pain-point) + question classification (cost / DIY-fail / scam-fear / how-to / frustration).
5. Surface top 5 weekly per niche to the digest.

**This is gold for hook generation.** A Reddit thread where 200 people upvote "why does my AC blow warm air after 2 hours of running" is a pre-validated hook ("Why your AC blows warm after 2 hours" → render as 30s explainer).

**Tools:**
- **PRAW** — primary.
- **Apify Reddit Scraper (`openclawai/reddit-scraper`)** — $1.25/1k results. Drop-in if PRAW rate-limit becomes annoying.
- **`JosephLai241/URS`** (990 stars, Python Reddit scraper) — CLI-based, useful for one-off historical pulls.
- **PainOnSocial** — purpose-built pain-point analysis SaaS layered on Reddit. Hype-y branding but the underlying idea is right.

### 3.4 Twitter/X — mostly skip in 2026

**Pricing reality:**
- Feb 2026: pay-per-use launched as default for new devs. No more $200 Basic, no more $5000 Pro.
- April 2026: writes containing a URL jumped to **$0.20 per request** (a 1900% increase). Reads remain reasonable.
- Enterprise tier still exists at $42k/mo+ for full firehose.
- Free tier is severely limited and effectively non-functional for systematic trend scanning.

**For trend detection specifically: not worth it for a personal lab.** Even cheap third-party reads (TwitterAPI.io at $0.15/1k tweets, SociaVault credit-based) start to add up if you're scanning 5 niches × weekly with reasonable sample sizes.

**Free alternatives that *do* matter:**
- **Bluesky Jetstream firehose** — fully free, WebSocket, real-time, ~10k posts in 4–5 minutes is a workable sample. Good for emerging-tech / DTC trends. **Probably not where home-services pain-points live yet** (smaller, more tech/political audience), so deprioritize for the user's niches.
- **Threads API** — free. Most Reels-correlating signal. Worth checking quarterly for Meta-side signals; not a primary weekly source.
- **Mastodon** — free but tech-skewed, community pushes back against bulk consumption. Skip.

**Ranking for cross-platform sync (this lab's use case):**
1. TikTok Creative Center (primary signal source)
2. Reddit (pain-points)
3. Google Trends (rising queries)
4. Threads (cross-check on Meta-side migration)
5. Bluesky (interesting if user expands beyond home-services)
6. X — skip unless a specific question demands it

### 3.5 Specialized trend platforms — what's hype, what's real

| Tool | Price (2026) | Real talk |
|---|---|---|
| **Exploding Topics** | $39/mo Entry, ~$249/mo Pro | Best price-to-feature for niche discovery. Aggregates social + search + news + Amazon + podcasts. "Meta Trends" clustering surfaces real sub-niche opportunities. **Worth it if used 2x/month.** |
| **Glimpse** | $49–$99/mo + API | Best Google-Trends enrichment (real volume + 12-mo forecast at 95% backtested accuracy). **Use if your decisions hinge on volume estimates**, not just trend direction. |
| **BuzzSumo** | $99–$499/mo | Best for content-virality intel on web/articles. **Documented gaps for niche industries** like home services. Expensive for what you'd actually use. Skip. |
| **AnswerThePublic** | Free tier + paid | Question discovery — surfaces "people also ask" patterns. Static, not trend-velocity. **Useful as a one-off content-planning tool**, not a weekly trend scan. |
| **TrendTok Analytics** | $19.99/year (or weekly subs) | TikTok sound focus. Weak feature set vs. Creative Center directly. The cheap price is the only attraction. |
| **Trendpop** | Custom, contact sales | Acquired by Collab in 2022. Targets music labels + DTC ecom. Probably too expensive for personal use; ask for pricing if you ever scale. |
| **RivalIQ** | $239/mo entry (last published) | Competitor-benchmarking focus. Not a trend-discovery tool per se. Skip. |

**Verdict for this lab:** Subscribe to **Exploding Topics** ($39/mo) for monthly-cadence niche discovery. Optionally bolt on **Glimpse** ($49/mo) only when a specific decision needs absolute search volume. Skip the rest.

### 3.6 AI trend prediction tools — does anything actually beat manual?

Short answer: **no production tool meaningfully beats "weekly Creative Center scan + Reddit question-mining + Google Trends rising-queries"** as of May 2026. The academic state-of-the-art is interesting but not packaged.

**Academic state-of-the-art (cite if you want to build):**
- **ViralityNet** ([arXiv 2605.02358v1](https://arxiv.org/html/2605.02358v1), May 2026): PostEncoder + temporal cross-attention over trend signals. Uses 256-dim embeddings → t-SNE confirms subreddit clusters separate cleanly but viral posts distribute across clusters (i.e. virality is *within-community*, not a universal signal). Public PyTorch codebase + Reddit/BigQuery scraping pipeline.
- **PeerJ Computer Science (Nov 2025)**: K-means on TF-IDF of 35M Facebook posts, predicts popularity from first 12h of topic-life only. RandomForest/XGBoost/LightGBM/CatBoost head-to-head; LightGBM and XGBoost lead.
- **ViralGCN** (MDPI Mathematics): Graph convnet over diffusion cascades. Identifies four user roles (broadcasters, influential disseminators, active responders, responders' responders) — useful framing if you're picking which creators to seed first.

**Commercial AI-prediction tools** (Dialzara, ViralGraphs, SharedTEAMS, Magai etc.) are mostly marketing wrappers around the same signals you can pull yourself. None demonstrate independently-verified accuracy beats over the simple "rising queries + rising sounds" baseline. **Don't pay for these.**

**The pragmatic AI angle for this lab:**
- Take the weekly digest (TikTok sounds + Reddit pain-points + Google rising queries).
- Throw it at Claude with a prompt like "rank these 30 signals by likely fit for cabinet remodeling content, score 1–10 for both novelty and on-brand fit, return top 5". This is your AI prediction layer. Cost: cents per week. Beats any subscription.

### 3.7 Audio-first trends — TikTok's most valuable signal

This is the *single highest-leverage signal* in 2026 short-form. Trending audio within 48h gets 2–10x impression boost vs. the same content with stale audio. Sound-trend lifecycle: typically peaks in 7–10 days.

**Programmatic access:**
- **TikTok Hashtag Analytics API (2026 expansion)** — returns "associated sounds" per hashtag. Most useful single endpoint if you can get commercial API approval.
- **Apify Trends Scraper** — sounds tab in Creative Center, 100+ countries, 7/30/120-day windows. Easiest path.
- **`davidteather/TikTok-Api`** — has a `sound.py` module; works for direct sound queries but fragile.
- **Tokchart.com** — public web tool, no API, but useful for manual cross-checks.

**Sound-to-content matching workflow (manual, weekly, ~30 min):**
1. Pull top 20 trending sounds for US, last 7 days, via Apify.
2. For each sound that has fewer than 5,000 Reels (i.e. still under-saturated on Instagram side), open the Creative Center page and scan the top 10 videos using it.
3. Note the *visual format* used (talking-head + caption, B-roll + narration, before/after, list-of-X, etc.).
4. Map to your render frameworks (`transformation.yaml`, `hook-story.yaml`, `monologue.yaml`).
5. Flag top 3 sounds where format is reproducible with the lab pipeline → those go to next batch.

**The under-saturation gate is the key insight.** A sound at 50k Reels is already late. A sound at <5k Reels is the window. Buffer's 2026 guidance: post within 24–48h of spotting a rising sound.

**Tools that didn't pan out / are mostly hype:**
- **Hashtagsforlikes** — search returned no current 2026 documentation; appears defunct or rebranded.
- **Tokboard** — likely a stale brand name; nothing current. Use Tokchart instead.

## 4. Cross-platform lead-lag relationships

The single most actionable cross-platform fact for 2026:

> **TikTok leads Instagram Reels by 3–14 days on audio trends, and 1–2 weeks on format trends.**

Specifically:
- Audio: median lead 3–7 days, sometimes longer for non-US originated trends.
- Format: 3–4 week saturation lifecycle on Reels vs. ~2 weeks on TikTok.
- Watermark penalty: cross-posting with TikTok watermark is suppressed by Reels by 30–50%. Always re-render natively per platform — or for this lab, render once at platform-agnostic 9:16 then export with platform-specific captions.

**Implication for the lab:** Run the trend-scan on **TikTok Creative Center first**, treat it as the leading indicator, and queue Reels renders on a 3-day delay relative to TikTok renders. This way, when you publish on Reels you're hitting the rising edge of the Meta-side adoption curve, not the saturated tail.

YouTube Shorts: weaker correlation with TikTok, slower decay (Shorts lifecycles run weeks-to-months). YouTube Shorts trends are more stable / less worth chasing.

## 5. OSS GitHub tools — what's maintained in 2026

| Repo | Stars | Status May 2026 | Verdict for this lab |
|---|---|---|---|
| [`davidteather/TikTok-Api`](https://github.com/davidteather/TikTok-Api) | 6,345 | Active (updated May 9, 2026) | **Use cautiously.** Best free TikTok wrapper, but expect to babysit through TikTok counter-measures. |
| [`praw-dev/praw`](https://github.com/praw-dev/praw) | 4,119 | Active (May 2026) | **Use.** Canonical Reddit lib. Works with free tier at 60 req/min. |
| [`GeneralMills/pytrends`](https://github.com/GeneralMills/pytrends) | 3,690 | **Archived Apr 2025** | Skip — use a fork. |
| [`pat310/google-trends-api`](https://github.com/pat310/google-trends-api) | 957 | Active (May 2026) | JS/Node — useful if your stack is JS, less so for Python lab. |
| [`JosephLai241/URS`](https://github.com/JosephLai241/URS) | 990 | Active (May 2026) | Reddit CLI — useful for ad-hoc historical pulls. |
| [`akvise/trends-checker`](https://github.com/akvise/trends-checker) | 209 | Active (May 2026) | Python CLI built on pytrends + rate-limit / cookie-auth handling. Decent enterprise wrapper. |
| [`suryasev/unofficial-google-trends-api`](https://github.com/suryasev/unofficial-google-trends-api) | 220 | Active (Mar 2026) | Alt Python option. |
| [`yiromo/pytrends-modern`](https://github.com/yiromo/pytrends-modern) | 24 | Active (May 2026) | Modern fork — async, retry. **Worth a shot for this lab.** |
| [`flack0x/trendspyg`](https://github.com/flack0x/trendspyg) | 27 | Active (Apr 2026) | Newer pytrends-alt. Smaller community. |

Star counts low for Reddit-side tools (e.g. `Bilal-Anarwala/RedditScraperPython`) reflect that PRAW dominates. Skip the small repos.

The 6 viral-content-prediction repos surfaced (winni50927, devendrakushwah80, etc.) are all 0-star academic exercises. Not production-ready. Use the PeerJ + arXiv ViralityNet approaches as inspiration if you ever build your own predictor.

## 6. `lab/trends.py` — concrete spec

Goal: a single Python script that runs weekly, pulls signals from 3 sources, ranks them with a small AI pass, and writes a digest the user can read in <5 minutes to set the next week's render queue.

### Args

```bash
./lab/trends.py --week 2026-W19          # ISO week
./lab/trends.py --niche cabinet,hvac,plumbing  # default: all configured
./lab/trends.py --geo US                 # default
./lab/trends.py --dry-run                # don't hit paid APIs, show what would run
./lab/trends.py --sources tiktok,reddit,gtrends  # default: all
```

### Data model (JSON Schema, simplified)

```json
{
  "week": "2026-W19",
  "generated_at": "2026-05-12T10:00:00Z",
  "geo": "US",
  "sources": {
    "tiktok_sounds": [
      {
        "sound_id": "7382...",
        "title": "...",
        "creator": "...",
        "rank": 7,
        "rank_delta_7d": -3,
        "estimated_uses": 4200,
        "saturation_flag": "rising",
        "url": "https://...",
        "associated_hashtags": ["#kitchenrenovation", "..."]
      }
    ],
    "tiktok_hashtags": [...],
    "reddit_painpoints": [
      {
        "subreddit": "Plumbing",
        "title": "Why does my drain gurgle after every flush",
        "url": "...",
        "upvotes": 412,
        "comment_count": 87,
        "question_pattern": "why_does",
        "extracted_painpoint": "drain gurgling after flush",
        "potential_hooks": ["Why your toilet gurgles (and what it costs)"]
      }
    ],
    "gtrends_rising": [
      {
        "niche": "hvac",
        "query": "heat pump tax credit 2026",
        "rise_pct": 250,
        "geo": "US"
      }
    ]
  },
  "ai_ranked_recommendations": [
    {
      "rank": 1,
      "signal_type": "tiktok_sound",
      "signal_id": "7382...",
      "niche_fit": "cabinet",
      "why": "Sound under 5k Reels, format is satisfying-transformation B-roll which matches cabinet pilot success",
      "suggested_framework": "transformation.yaml",
      "suggested_render_count": 3
    }
  ]
}
```

### Output paths

```
db/trends/
  2026-W19.json           # the full digest
  2026-W19.md             # human-readable summary (top 5 per niche)
  index.json              # rolling list of weeks for `gallery_index.py` to pick up
```

### Source modules (skeleton)

```python
# lab/trends/
#   __init__.py
#   tiktok.py      # Apify Creative Center actor call
#   reddit.py      # PRAW + question-pattern filter
#   gtrends.py     # pytrends-modern OR Apify Google Trends actor
#   rank.py        # Claude API ranking pass
#   render.py      # write JSON + MD digest
```

### Weekly cron pattern

```bash
# Every Monday 9 AM local
0 9 * * 1  cd /Users/sezars/projects/agency-ai-system/projects/viral-video-creation && ./venv/bin/python lab/trends.py --geo US >> logs/trends.log 2>&1
```

Better: trigger manually on Monday morning as a 30-second `make trends` target so you actually read the output before opening `batch.py`. Cron makes it forgettable.

### Lab integration

- **`prompts/`** — the digest's `ai_ranked_recommendations[].suggested_framework` field maps directly to existing `frameworks/*.yaml` and a new prompt template can be auto-generated by piping the recommendation through Claude.
- **`gallery/`** — every render saved during the week tags itself with the week's `trend_signal_id` (the originating signal it was responding to). `gallery_index.py` gets a new column `trend_signal` so we can correlate post-hoc which signals produced winners.
- **`notes/learnings.md`** — at end of session, the user logs `Signal X → 3 renders → 1 winner`. Over 8–12 weeks this generates the actual ROI table for each signal source.
- **`batch.py`** — reads `db/trends/<latest>.json` if `--from-trends` flag is passed, auto-generates a 5-shot batch from the top recommendation.

### Cost estimate per week

- Apify TikTok Creative Center actor: ~$0.10–0.30 / weekly run
- Apify Google Trends (10 queries × 3 niches): ~$0.15
- Reddit (PRAW free tier): $0
- Claude API ranking pass (~5k tokens): ~$0.05
- **Total: <$0.60/week (~$30/year).** Order of magnitude cheaper than any subscription tool and produces niche-specific output, not generic trend lists.

## 7. Recommended weekly trend-detection workflow

Total time budget: **~45 minutes/week**, of which 30 min is reading and 15 min is mechanical.

### Monday morning (30 min, reading the digest)

1. **`make trends`** runs `lab/trends.py` (cron-equivalent, manual trigger). 90 seconds.
2. Open `db/trends/2026-W{N}.md`. Read the AI-ranked top 10 across all niches.
3. For the top 3 recommendations: open the source links (TikTok sound page, Reddit thread, Google Trends chart). Eyeball whether the recommendation makes sense — AI ranking will sometimes pull a misfit.
4. Pick **2 signals** to render against this week. Note them in `notes/learnings.md` under the upcoming session header.

### During the week (15 min, mechanical)

5. Generate prompts for the 2 picked signals. Use the framework recommended in the digest (e.g., transformation.yaml for a satisfying-cabinet sound).
6. Run `batch.py --from-trends` to render. Two batches × ~83 credits = ~166 credits/week assuming 5-shot stories.
7. Stitch + post on TikTok first. Note publish timestamp.
8. **3 days later:** repost natively on Reels (no watermark, fresh upload). Cross-platform lead-lag arbitrage in action.

### End of week (5 min, learning)

9. Log results to `learnings.md`. Which signal produced views? Which flopped?
10. Update `db/trends/<week>.json` post-hoc with actual performance per signal.

### Quarterly (1 hour)

11. Open Exploding Topics, scan Meta Trends in the user's niches, write 1-paragraph "topic outlook" memo.
12. Decide if any new niches/seed-keywords should be added to `lab/trends.py` config.

## 8. Anti-patterns (trend-jacking pitfalls)

1. **Bandwagon fatigue.** If a sound has >50k Reels or a hashtag has >100k posts in 7 days, you're late. The algo is already deprioritizing new uploads with that audio. **Hard rule: the under-saturation gate is non-negotiable.**
2. **Niche mismatch.** A trending sound that fits "fitness motivation" is *not* a fit for HVAC just because it's trending. The lab should bias toward signals where the AI ranking score for your niche is ≥7/10 — anything below is forced.
3. **Late-to-trend cost.** Rendering a 5-shot story takes ~83 credits + ~30 min stitch + caption time. If you start that 7 days after a sound peaks, you're spending real money to chase a tail. Set a 48-hour signal-to-publish target or skip the signal.
4. **Over-indexing on TikTok.** TikTok is the leading indicator, not the only platform. Reels gets you slower-decay reach; YouTube Shorts gets you SEO-adjacent discovery. Rendering 3x identical platform-specific cuts costs ~0 marginal credits — do it.
5. **Trend-tunnel-vision.** ~30% of the user's content should still be evergreen pain-point answers (Reddit-mined questions that aren't trending but always trend). The Reddit signal source produces evergreen *and* recency signals — treat them differently in the digest.
6. **Subscribing to too many trend tools.** Exploding Topics + the lab's own `trends.py` is enough. Adding BuzzSumo + Glimpse + Trendpop + RivalIQ buys nothing the AI-ranked digest doesn't already cover, at 5–10x the cost.
7. **Building a predictor before validating signals.** Don't train a virality model on 50 lab renders. The PeerJ paper used 35M Facebook posts. Your N is too small. Use the academic methods as inspiration, not implementation.
8. **Ignoring TikTok token expiry.** If you ever do go for the official Discovery API, build refresh monitoring on day one. Silent expiry is the #1 production failure for TikTok integrations in 2026.
9. **Cross-posting with watermarks.** 30–50% reach penalty on Reels for TikTok-watermarked content. Render natively, always.
10. **Ignoring the geo filter.** Worldwide Google Trends is junk for US-home-services queries. Always set `geo='US'` (or specific DMAs if the niche is hyper-local).

## 9. Sources

### TikTok APIs and Creative Center
- [TikTok Creative Center 2026: Trending Songs, Hashtags, URL & Tutorial — Admapix](https://www.admapix.com/blog/ad-intelligence/tiktok-creative-center-tutorial)
- [TikTok Creative Center for Advertisers (2026 Guide) — Birch](https://bir.ch/blog/tiktok-creative-center)
- [TikTok Creative Center Scraper API — Apify](https://apify.com/doliz/tiktok-creative-center-scraper/api)
- [TikTok Trends Scraper — Hashtags, Sounds & Creators — Apify](https://apify.com/automation-lab/tiktok-trends-scraper)
- [TikTok Trends API: Real-Time Insights — Data365](https://data365.co/blog/tiktok-trends-api)
- [TikTok Content Discovery: Search API — Phyllo](https://www.getphyllo.com/post/tiktok-content-discovery-how-developers-use-the-tiktok-search-api-iv)
- [TikTok Research API FAQ — TikTok for Developers](https://developers.tiktok.com/doc/research-api-faq)
- [TikTok Research Tools: Access and Eligibility — TikTok for Developers](https://developers.tiktok.com/products/research-api/)
- [Guide to Using the TikTok Research API — TikTok for Developers](https://developers.tiktok.com/doc/research-api-get-started)
- [TikTok's Creator Marketplace API and What It Means — Grin](https://grin.co/blog/tiktoks-creator-marketplace-api-influencer-marketing/)
- [TikTok Next 2026 Trend Report (TikTok official)](https://newsroom.tiktok.com/introducing-tiktok-next-2026-our-trend-forecast-for-marketers-for-the-year-ahead?lang=en)
- [Top trending songs on TikTok today — Tokchart](https://tokchart.com/)
- [How to Find Trending TikTok Sounds in 2026 — Buffer](https://buffer.com/resources/how-to-find-trending-tiktok-sounds/)
- [TikTok Trending Audios 2026 — MeetEdgar](https://meetedgar.com/blog/top-tiktok-trending-audios-2026)

### Google Trends
- [Best Google Trends Scraping APIs for 2026 — ScrapingBee](https://www.scrapingbee.com/blog/best-google-trends-api/)
- [Google Trends API with Python (PyTrends alternative) — SerpApi](https://serpapi.com/blog/scraping-google-trends-with-python-pytrends-alternative/)
- [Top 4 Pytrends Alternatives (2026) — Glimpse](https://meetglimpse.com/software-guides/pytrends-alternatives/)
- [Free Google Trends API — Apify](https://apify.com/s-r/free-google-trends-scraper)
- [Trend Data API Pricing Comparison 2026 — Trends MCP](https://www.trendsmcp.ai/trends-api-pricing-comparison)
- [Best Google Trends Scraper in 2026 — ScrapeBadger](https://scrapebadger.com/blog/best-google-trends-scraper-in-2026-every-tool-compared-honestly)
- [I Tested 6 Google Trends Scrapers — Vasram (Medium)](https://vasram.medium.com/i-tested-6-google-trends-scrapers-so-you-dont-have-to-here-s-what-actually-works-in-2026-a381b6bd2fd4)

### Reddit
- [Reddit API Alternative: 5 Best Options for 2026 — PainOnSocial](https://painonsocial.com/blog/reddit-api-alternative)
- [Reddit API Alternatives: 7 Better Options for 2026 — PainOnSocial](https://painonsocial.com/blog/reddit-api-alternatives)
- [Reddit API Pricing in 2026: Complete Breakdown — Octolens](https://octolens.com/blog/reddit-api-pricing)
- [How Much Does Reddit API Cost? 2026 Guide — PainOnSocial](https://painonsocial.com/blog/how-much-does-reddit-api-cost)
- [Reddit Scraper — No API Key Needed — Apify](https://apify.com/openclawai/reddit-scraper)
- [Reddit Scraper GitHub: What Works in 2026 — Thunderbit](https://thunderbit.com/blog/reddit-scraper-github-guide)

### X (Twitter), Bluesky, Threads, Mastodon
- [Twitter/X API Pricing 2026: All Tiers Compared — Xpoz](https://www.xpoz.ai/blog/guides/understanding-twitter-api-pricing-tiers-and-alternatives/)
- [X API Costs $42K/Mo — Cheaper Alternatives — Xanguard](https://xanguard.tech/blog/x-api-pricing-alternatives/)
- [Twitter API Alternatives: 7 Tools for Developers in 2026 — TwitterAPI.io](https://twitterapi.io/articles/twitter-api-alternatives-tools-for-developers-2026)
- [Top 5 Twitter/X Data Providers 2026 — Bright Data](https://brightdata.com/blog/web-data/best-twitter-x-data-providers)
- [Bluesky Firehose Documentation — Bluesky](https://docs.bsky.app/docs/advanced-guides/firehose)
- [Analyzing trends and topics from Bluesky's Firehose — Glaforge](https://glaforge.dev/posts/2025/01/06/analyzing-trends-and-topics-from-blueskys-firehose-with-generative-ai/)
- [Bluesky vs Threads: A Complete 2026 Comparison — Lovable](https://lovable.dev/guides/bluesky-vs-threads)
- [What's the Difference Between Mastodon, Bluesky, and Threads? — EFF](https://www.eff.org/deeplinks/2024/06/whats-difference-between-mastodon-bluesky-and-threads)

### Specialized trend platforms
- [7 Best Exploding Topics Alternatives (2026 Ranked) — AEO Engine](https://aeoengine.ai/blog/exploding-topics-alternatives)
- [Exploding Topics vs. Glimpse: 2026 Comparison — Optimixed](https://www.optimixed.com/exploding-topics-vs-glimpse-in-depth-comparison-for-2026/)
- [BuzzSumo Review 2026 — TheCMO](https://thecmo.com/tools/buzzsumo-review/)
- [BuzzSumo Software Pricing 2026 — Capterra](https://www.capterra.com/p/177181/BuzzSumo/)
- [Trendpop Reviews 2026 — G2](https://www.g2.com/products/trendpop-trendpop/reviews)
- [TrendTok Creator Tool Review (2025) — Influencer Marketing Hub](https://influencermarketinghub.com/trendtok/)
- [Glimpse Reviews 2026 — G2](https://www.g2.com/products/glimpse-glimpse/reviews)
- [Trends MCP vs Glimpse: Feature and Pricing Comparison](https://www.trendsmcp.ai/trendsmcp-vs-glimpse)

### AI prediction / academic
- [Predicting Post Virality with Temporal Cross-Attention — arXiv 2605.02358v1](https://arxiv.org/html/2605.02358v1)
- [Predicting emerging trends — PeerJ Computer Science (Nov 2025)](https://peerj.com/articles/cs-3245/)
- [ViralGCN: Temporal-Spatial Cascade Convolutional Learning — MDPI Mathematics](https://www.mdpi.com/2227-7390/11/14/3059)
- [ICASSP 2026 Accepted Papers (Barcelona)](https://cmsworkshops.com/ICASSP2026/papers/accepted_papers.php)
- [AI Trend Forecasting: How to Predict Social Media Trends — Dialzara](https://dialzara.com/blog/how-ai-predicts-social-media-trends-before-they-happen)

### Cross-platform lead-lag
- [Short-Form Video Mastery: TikTok, Reels, YouTube Shorts 2026 — ALM](https://almcorp.com/blog/short-form-video-mastery-tiktok-reels-youtube-shorts-2026/)
- [How to Go Viral on Instagram Reels in 2026 — Deftsoft](https://deftsoft.com/how-to-go-viral-on-instagram-reels-in-2026-12-tactics-backed-by-real-data/)
- [Instagram Reels Trends: Trending Audio This Week (2026) — SocialPilot](https://www.socialpilot.co/blog/instagram-reels-trends)
- [Instagram Trends: May 2026 — New Engen](https://newengen.com/insights/instagram-trends/)
- [TikTok vs Instagram Reels Statistics 2026 — Phantom Digital](https://phantomdigital.co.uk/tiktok-vs-reels-statistics/)

### Home services niche
- [TikTok for Trades: How Toronto Contractors Are Going Viral — Makacek Media](https://www.makacekmedia.com/blog/tiktok-for-trades-how-toronto-contractors-are-going-viral-without-being-cringe)
- [Why HVAC, Plumbing & Pest Control Are Winning on Social Media — TrueFuture Media](https://www.truefuturemedia.com/articles/boring-business-boom-hvac-plumbing-pest-control-social-media)
- [HVAC Social Media Marketing: The Complete Guide [2026] — HVAC SEO Agency](https://hvac-seo.agency/blog/hvac-marketing/hvac-social-media-marketing/)
- [Plumbing Social Media Mastery 2026 — HVAC Marketing Xperts](https://hvacmarketingxperts.com/plumbing-social-media/)
- [2026 Social Media Trends for Home Service Businesses — WeAssist](https://www.weassistbusiness.com/post/2026-social-media-trends-for-home-service-businesses-engagement-relationship-building)

### OSS (GitHub)
- [`davidteather/TikTok-Api`](https://github.com/davidteather/TikTok-Api) (6.3k stars, active)
- [`praw-dev/praw`](https://github.com/praw-dev/praw) (4.1k stars, active)
- [`GeneralMills/pytrends`](https://github.com/GeneralMills/pytrends) (3.7k stars, **archived**)
- [`pat310/google-trends-api`](https://github.com/pat310/google-trends-api) (957 stars)
- [`JosephLai241/URS`](https://github.com/JosephLai241/URS) (990 stars)
- [`yiromo/pytrends-modern`](https://github.com/yiromo/pytrends-modern) (24 stars, modern fork)
- [`flack0x/trendspyg`](https://github.com/flack0x/trendspyg) (27 stars)
- [`akvise/trends-checker`](https://github.com/akvise/trends-checker) (209 stars)
