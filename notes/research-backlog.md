# Research Backlog — Strategic Index

**Why this doc**: instead of asking "what do we research next" each session, this is a ranked catalog of every research topic we've considered. Done topics link to their docs. Open topics are scoped + prioritized.

**Update rule**: when a research doc lands, mark the entry ✅ and link it. When a new research need surfaces, add an entry below.

---

## ✅ Completed research (3 docs)

| Topic | Doc | Key delivered |
|---|---|---|
| Top GitHub repos + 2026 hook frameworks + algo benchmarks | [research-best-of-2026.md](research-best-of-2026.md) | Quantitative targets (thumbstop >30%, hold >70%@3s), 5 hook archetypes, 3-Layer UGC, VBench-2.0 axes, top OSS models |
| OSS video-gen fallback models | [oss-fallback.md](oss-fallback.md) | Wan 2.2 / LTX-Video / Mochi / SkyReels — when to switch from Higgsfield |
| Viral ads (paid) framework + compliance + tools | [research-viral-ads-2026.md](research-viral-ads-2026.md) | PAS framework, Direct Product Demonstration, persona-based testing, AIGC compliance, Foreplay equivalent |

---

## 🔥 Tier 1 — research that unblocks current work (do next)

### 1. TikTok Spark Ads vs native ad upload

**Why now**: cheapest path from organic story to ad. Cabinet-transformation could be a Spark Ad with zero new render budget. Unlocks "build organic, boost winners" as the dominant workflow.

**Open questions**:
- Performance delta: organic → Spark vs native ad upload of same creative
- Workflow integration: how does our `gallery_index.py` flag Spark-eligible renders?
- AIGC disclosure: does Spark inherit organic disclosure or need re-tagging?
- Cost model: Spark CPM vs native CPM in 2026
- API access: TikTok Marketing API for Spark vs manual

**Effort**: 1-2 hours web research + 30 min draft framework
**Leverage**: 10x — turns our ENTIRE organic workflow into ad ammo

### 2. Vertical-specific patterns for home services

**Why now**: per repo memory, UpMax serves cabinet makers, HVAC, plumbing, electrical, roofing. We've been rendering generic content. Each niche has different performant formats:

- Cabinet/woodworking: macro craft shots, before/after kitchens, "I built this" reveals
- HVAC: emergency-call hooks, savings-claim hooks, behind-the-truck UGC
- Plumbing: explainer ("here's what's actually clogging your drain"), price transparency
- Electrical: safety hooks (real-time stakes), code-violation reveals
- Roofing: storm-damage hooks, drone overhead reveals, before/after curb appeal

**Open questions**:
- Top-performing ad creative per niche (study via FB Ad Library)
- Hook archetypes that beat for trades vs DTC
- Aspect ratio + duration sweet spots per platform per niche
- Content quotas / RPM per niche
- Sub-niche opportunity matrix (commercial vs residential, urban vs rural)

**Effort**: 4-6 hours (each niche = ~45 min of research + writeup)
**Leverage**: massive once we transition from lab to client-facing

### 3. Trend detection — "what should we render NEXT"

**Why now**: we've been picking topics by gut. Without trend signal we're behind by 2-3 weeks per cycle.

**Open questions**:
- TikTok Creative Center API + 2026 Moments/Signals/Forces taxonomy — programmatic access?
- Google Trends API integration into our lab (auto-pull rising queries in our niches weekly)
- Exploding Topics, BuzzSumo, AnswerThePublic — which actually works in 2026?
- TrendTok, Trendpop, RivalIQ for short-form trend tracking
- AI-based trend prediction tools (any beat manual scanning?)
- Reddit-based topic mining (r/HVAC, r/Plumbing, r/RoofingSocial — pain-point sources)

**Effort**: 2 hours research + `lab/trends.py` build
**Leverage**: shifts us from "creative quality" to "creative quality × topic timeliness"

### 4. Lip sync + talking-head pipeline

**Why now**: Soul ID is for static faces; talking-head ads need lip movement. Most performant UGC ads are talking head.

**Open questions**:
- Wav2Lip vs MuseTalk vs SadTalker vs RAD-NeRF — quality + cost per second
- Higgsfield's Soul Cast → does it do lip sync natively?
- ElevenLabs voice clone + Wav2Lip pipeline — end-to-end cost per 30s ad
- Latentsync, LipDub AI, HeyGen — commercial alternatives
- Real-time vs batch lip sync (does latency matter for our use case?)

**Effort**: 2 hours research + 1-2 hr pipeline prototype
**Leverage**: unlocks talking-head UGC ads, the highest-converting creative format

---

## 🟡 Tier 2 — improves quality + scale (after Tier 1)

### 5. Voice cloning + brand voice deep-dive

ElevenLabs is the assumed standard but we haven't compared. PlayHT, Resemble, OpenAI TTS, Suno (for music), Coqui (OSS).

**Open questions**: cost per char, voice quality at $5/$20/$100 tiers, multilingual coverage, voice cloning legal/ethical edges (consent docs needed for client work), batch generation vs real-time.

**Effort**: 1.5 hours

### 6. Storyboarding + pre-production tools

We render straight from prompt. Pro shops storyboard first.

**Open questions**: AI shot list generators, Boords, StoryboardThat, ChatGPT-as-storyboarder workflows, when does pre-vis save vs cost credits?

**Effort**: 1.5 hours

### 7. Content repurposing / atomization

One winner → 30 derivatives across formats.

**Open questions**: Opus Clip, Vizard, Munch, Repurpose.io. Academic patterns for atomization. Auto-cropping algorithms (we already noted SamurAIGPT's smart-crop). Cross-platform sync rules (one creative → TikTok + Reels + Shorts + LinkedIn + X).

**Effort**: 2 hours

### 8. Image-to-video model head-to-head

We use Veo/Kling/Seedance via `compare.py` but no systematic I2V quality benchmark.

**Open questions**: I2V quality per model per scene type (product shot, talking head, B-roll, motion), cost per second, motion artifact clusters, prompt sensitivity.

**Effort**: 2 hours research + 200-400 cr in `compare.py` runs to validate

### 9. Multi-language + localization

If we go global, hook patterns shift per region (Japanese hooks ≠ US hooks).

**Open questions**: auto-dub tools (HeyGen, Rask AI), regional hook preference research, RTL caption rendering, voice cloning across languages, regional ad-policy quirks.

**Effort**: 2 hours

### 10. Music-to-beat sync + caption-on-beat

Captions that pop with the speech cadence beat smooth subtitles. We've burned plain captions; on-beat is the next level.

**Open questions**: Captacity, AutoSubs, Submagic-equivalents (commercial). FFmpeg drawtext fade-in tied to whisper word-level timestamps. Beat-detection libraries (librosa, aubio).

**Effort**: 2 hours research + `lab/captions.py` upgrade

---

## 🟢 Tier 3 — scale + agency-tier concerns (later)

### 11. Distribution / posting layer

We produce; we don't post. Postiz (OSS, **highest leverage here**), Buffer, Later, Metricool, Sprout. Multi-account management. Optimal posting time research per platform.

**Effort**: 2 hours

### 12. Performance attribution + analytics

After posting, what worked? UTM strategy, pixel tracking, attribution models. Hawky/Madgicx are paid. OSS: Metabase, Apache Superset, Plausible.

**Effort**: 3 hours

### 13. Engagement automation / community management

Comment moderation, DM auto-reply at scale, sentiment monitoring. Especially critical for ads at volume.

**Effort**: 2 hours

### 14. Landing page + ad-page MARS alignment

Meta MARS scores ad+landing page as one unit. We don't track landing pages.

**Open questions**: landing page templates that match short-form ads, Carrd/Framer/Webflow patterns, conversion-rate baselines per niche.

**Effort**: 2 hours

### 15. Influencer/UGC marketplace alternative paths

When is it cheaper to pay a real creator? Billo, Trend, Insense, JoinBrands research. UGC creator vs synthetic UGC cost+quality matrix.

**Effort**: 1.5 hours

### 16. A/B testing statistical rigor

When to call winners — minimum impressions, significance thresholds, multi-armed bandit vs traditional A/B. The 50-conversions-per-variant rule, conversion windows.

**Effort**: 2 hours

### 17. Email/CRM follow-up integration

Viral → traffic → click → ?. Klaviyo, Mailchimp, Beehiiv integration patterns for video-driven funnels.

**Effort**: 1.5 hours

### 18. Batch production orchestration

n8n vs Zapier vs Make for the full pipeline (script → render → caption → post → notify). Already noted in repo memory; needs research depth.

**Effort**: 2 hours

---

## ⚪ Tier 4 — exploratory / situational

### 19. Live streaming with AI hosts

Higgsfield doesn't do live but voice-cloned hosts in live formats are emerging. Ephemeral viral content.

### 20. Long-form derivatives from short-form winners

Reverse of clipping — pull short-form winners into 5-15 min YouTube long-form. Different SEO play, different RPM tier.

### 21. AI character ethics + audience trust

How do viewers respond when they realize content is AI? Beyond legal compliance — disclosure as positioning.

### 22. Niche-specific RPM analysis

Which niches actually pay (in 2026)? Finance ($25-50 RPM), tech ($15-25), home services ($10-20), entertainment ($3-7). Per-niche monetization deep-dive.

### 23. Voice synthesis for languages we don't speak

Cantonese, Vietnamese, Tagalog hooks for SE Asian DTC. Cultural nuance research per language.

### 24. AR/3D Mode (Higgsfield Cinema Studio 2.5+)

Gaussian Splatting, 3D Mode for product showcase. Higher production but new visual lane competitors haven't tapped.

### 25. Adversarial / red-team research

How do platforms detect AI content? What slips through? Survey of jailbreaks, watermark removal, C2PA bypass research (academic papers). **Not for use** — for awareness so we know what's coming.

---

## 📊 Recommended next 3 research waves (in order)

```
Wave 1 (this week):     #1 Spark Ads — turns existing organic into free ad funnel
Wave 2 (next week):     #2 Vertical patterns — unblocks UpMax client transition
Wave 3 (week after):    #3 Trend detection — fixes "what to render" problem
```

After those three, we re-evaluate. The answers to each shape what's relevant in Tier 2.

---

## 🚦 Decision rules for adding to backlog

A research topic earns a slot when:

1. **Unblocks a build** — we've stalled on something pending an answer
2. **Compounds** — the research output stays valuable for 6+ months (not just news cycle)
3. **Has an actionable artifact** — produces a doc, a script, a framework, OR a no-go conclusion (negative findings have value)
4. **Doesn't duplicate** — check the completed list first

If none of those: don't research, just build.

---

## 🛑 Anti-research list (don't waste time on these)

- Generic "best AI tools" listicle articles (already covered, returns diminishing)
- "How to go viral" mass-market content (we have the algorithmic data)
- AI hype-cycle pieces (don't change tactics)
- Tool reviews for SaaS we're not paying for (we know the landscape)
- Marketing-blog SEO-bait pieces (low signal-to-noise)
