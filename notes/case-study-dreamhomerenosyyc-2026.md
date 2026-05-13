# Case Study: DreamHomeRenosYYC (95 videos, May 2026)

**Account**: Calgary-based basement + kitchen remodeler. Instagram-first. Mix of cost-breakdown educational content + transformation reels + Calgary-specific incentive content.

**Why this matters**: this is the closest possible competitor dataset to UpMax's home-services niche (specifically kitchen remodeling + basement development). Manual content iteration over 12+ months. Real performance data, not vendor benchmarks. Single best validation source we have for our framework taxonomy.

> Companion docs: [research-kitchen-remodeling-2026.md](research-kitchen-remodeling-2026.md) (frameworks), [research-home-services-2026.md](research-home-services-2026.md) (5-niche cross-cut), [research-best-of-2026.md](research-best-of-2026.md) (algo benchmarks).

---

## 1. Dataset overview

- **95 videos**, IG Reels format, 9:16 vertical
- **Total views across dataset**: ~24.6M (mean ~258K, median ~10K)
- **Viral hit rate (1M+)**: 7 videos = **7.4%** — exceptional for organic short-form
- **Top 10% threshold**: ~120K views
- **Floor**: ~1.5K views (vanity / low-hook content)
- **Niche**: home services / basement build / kitchen reno / Calgary-localized
- **Format**: B-roll of construction work + voice-over narration + on-screen text overlays
- **Voice**: zero polish, conversational, Canadian-direct, no "Hey guys" openers (validates audio rule from Wave 1)

---

## 2. The 7 viral hits (1M+ views)

| Rank | Views | Likes | Comments | Pattern | Hook |
|---|---|---|---|---|---|
| 1 | **6,673,113** | 63,190 | 757 | Listicle-shock | "Here are four renovation upgrades that add zero value... **Number three actually DECREASES the value**" |
| 2 | **4,103,169** | 68,762 | 482 | Anti-pattern listicle | "This maybe controversial, but here are three things you should never do when hiring a contractor" |
| 3 | **1,769,429** | 13,536 | 1,074 | Cost-breakdown | "How much does it cost to build a basement? Let me break it down for you" |
| 4 | **1,452,554** | 13,622 | 163 | Cost-breakdown (framing) | "The framing on this legal basement suite costs $2,476" |
| 5 | **1,296,094** | 725 | 351 | Cost-breakdown | "How much does it cost to build a basement? Here's a quick breakdown" |
| 6 | **1,155,369** | 5,327 | 73 | Listicle-positive | "Number 3 will add at least $80,000 to your home value, so be sure to consider that one" |
| 7 | **1,006,369** | 3,823 | 195 | Listicle-shock | "Number four... under no circumstances should you consider number four. It's a clear mistake" |

**4 of 7 use the "Number X is the shocker" pattern. 3 of 7 are cost breakdowns.** That's the entire formula.

---

## 3. The killer pattern (extracted formula)

```
"Here are [N] [mistakes / upgrades / things] that [SPECIFIC PROMISE].
 Number [X] [will SHOCK / DECREASE value / SAVE you / IS A CLEAR MISTAKE].
 Stay till the end..."
```

Variables observed:
- **N**: usually 3, 4, or 5 (most consumable counts)
- **Promise**: cost-related, value-related, mistake-avoidance, time-saving
- **X**: usually 3 or 4 — the penultimate item, never the last
- **Tease verb**: "decreases", "shock", "you'll never believe", "is a clear mistake"

This pattern absent from our framework set as of writing. **Adding `frameworks/listicle-shock-reveal.yaml` is the single highest-leverage gap-fill from this analysis.**

---

## 4. Pattern frequency analysis (across all 95)

| Pattern | Count | Avg views | Median views | Verdict |
|---|---|---|---|---|
| **Listicle-shock-reveal** ("Number X is...") | ~12 | **1.4M** | 480K | ⭐⭐⭐ S-tier |
| **Cost-breakdown** ("How much does X cost?") | ~10 | **480K** | 50K | ⭐⭐⭐ S-tier |
| **Calgary-localized** (incentives, permits, neighborhoods) | ~8 | 51K | 25K | A-tier consistent |
| **Day-in-the-life process docs** | ~6 | 18K | 16K | B-tier — niche audience |
| **Anti-DIY / contractor-vs-DIY** | ~3 | 60K | 9K | A-tier when controversial |
| **Tip/educational explainer** ("3 ways to...") | ~10 | 18K | 9K | B-tier solid |
| **Before/after transformation reels** | ~8 | **3K** | 2K | ❌ **C-tier for organic** (paid-ads format) |
| **Brand vanity / handover celebrations** | ~5 | **3K** | 2.5K | ❌ D-tier — kill these |

**Surprise**: classic before/after transformation reels, the format every kitchen remodeler defaults to, **bottom out for organic reach** in this account. They're a paid-ads format, not an organic-reach format. This contradicts intuition and our earlier kitchen-remodeling research.

---

## 5. Validation matrix vs our existing frameworks

| Framework | Validated by videos | Verdict |
|---|---|---|
| `kitchen-mistake-reveal.yaml` (top-funnel save-bait) | 19, 26, 28, 34 — all 1M+ | ⭐⭐⭐ S-tier — this is THE pattern |
| `kitchen-financing-explainer.yaml` (cost transparency) | 7, 39, 45 — all 1M+ | ⭐⭐⭐ S-tier — cost-breakdowns dominate |
| `proof-stack.yaml` (Andromeda PAS) | 33 (152K) — contractor-scam story | A-tier validated |
| `transformation.yaml` (5-beat story arc) | 21 (26K) — basement journey | B-tier consistent but capped |
| `kitchen-before-after-reveal.yaml` (full remodel) | 88 (1.9K), 85 (1.8K), 73 (3.2K) | ⚠️ **Demote** — organic reach < paid use case |
| `kitchen-design-consult.yaml` (POV designer) | none in dataset | Untested |
| `kitchen-aging-in-place.yaml` (53% growth segment) | none in dataset | Untested — possible white-space confirmed |
| `kitchen-refacing-fast.yaml` (refacing speed-flex) | none in dataset | Untested |

---

## 6. Anti-patterns identified (from low performers)

| Anti-pattern | Examples | Floor views | Why it tanks |
|---|---|---|---|
| Brand handover celebrations | 4 | 6.7K | Pure self-congratulation, no viewer value |
| Generic "design tips" without specific number tease | 55, 92, 93 | 1.5-6K | No curiosity gap, no surprise |
| Pretty static aesthetic content with music | 84, 88, 89 | 1.8-3K | No verbal hook, no specificity |
| "Wait till you see the final result" without setup | 63, 64, 70 | 3.2-4.4K | Vague tease, no payoff promise |
| Faucet/fixture showcases | 47, 75 | 22.7K, 3.4K | Single-product focus, no broader hook |

**Common thread**: these all violate the audio-hook rule. They lead with visual instead of a verbal pattern interrupt.

---

## 7. Engagement ratio analysis

| Metric | Top 7 (1M+) average | Bottom 20 average |
|---|---|---|
| Like rate (likes/views) | **0.94%** | 1.34% |
| Comment rate | **0.025%** | 0.09% |
| Comment-driven amplification | **HIGH** (1,074 comments on video 39) | LOW |

**Interesting**: bottom-20 videos have HIGHER like-rate and comment-rate as a *percentage*, but their absolute reach is so low that engagement doesn't trigger algorithmic pickup. The viral hits get a smaller % of viewers to engage but the funnel is 100-1000× larger.

**Implication**: don't optimize for like-rate at low reach. Optimize for the hook → 100K floor → then engagement-rate compounds.

---

## 8. The "Tell me your city" engagement loop

Cost-breakdown videos consistently end with: "How much would it cost to build a basement in your city?" / "How much in your city?"

**Effect**: 
- Video 39: 1,074 comments
- Video 7: 351 comments  
- Video 41: 18 (lower because no city CTA)
- Video 36: 22 (lower because no city CTA)

The CTA is the lever. Without it, even great cost-breakdown content underperforms on comments. **Add this CTA pattern to `cost-breakdown.yaml` as a locked beat**.

---

## 9. Localization plays (Calgary-specific)

| Video | Topic | Views |
|---|---|---|
| 31 | "$10,000 grant for secondary suites" | 113K |
| 15 | "Just made our client $10,000 (city grant)" | 25K |
| 25 | "18 Calgary neighborhoods + permit types" | 23K |
| 20 | "7 things for legal basement (Calgary code)" | 56K |

**Insight**: hyper-local hooks (specific city + specific dollar incentive + specific neighborhood) outperform generic content within their geographic ICP. **Pattern**: lead with the city name + a specific dollar amount + a regulatory hook. This transfers to other cities — "Toronto's $5,000 garden suite grant" or "Phoenix's HVAC tax credit."

---

## 10. Transferable patterns for other home-services niches

This account's lessons port directly to UpMax's other client niches (per [research-home-services-2026.md](research-home-services-2026.md)):

| Niche | Listicle hook to test | Cost-breakdown hook to test |
|---|---|---|
| HVAC | "5 mistakes that fry your A/C in summer — Number 4 voids your warranty" | "How much does it really cost to install a new furnace? Let me break it down" |
| Plumbing | "4 things you should NEVER flush — Number 3 is in your kitchen" | "How much does a slab leak repair actually cost?" |
| Electrical | "5 outlets you should never plug a space heater into — Number 2 is illegal in 12 states" | "Cost to rewire a 2,400 sqft home — full breakdown" |
| Roofing | "4 contractor red flags after a hailstorm — Number 3 will void your insurance" | "How much does a 30-square asphalt roof cost in [city]?" |

**Each of these is a 1-shot prompt-template instantiation of the killer pattern.** Drop into `prompts/ad-hooks/` per-niche.

---

## 11. The "controversy gradient" insight (proposed metric)

Pattern: videos that take a clear opinion ("you should NEVER", "this is a CLEAR mistake", "stop doing this") outperform neutral educational content by 50-100×.

Proposed addition to `render-NNN.json` schema:

```json
{
  "controversy_score": 4,  // 1=neutral, 5=strong opinion
  "opinion_keywords": ["never", "clear mistake", "you're throwing away"]
}
```

Then `learn.py --by controversy_score` surfaces the relationship between opinionatedness and viral pickup. Hypothesis: scores 4-5 correlate with 1M+ reach. Testable after 30+ rated renders.

---

## 12. Methodology — how to repeat this analysis on the next competitor

For future competitor CSVs (HVAC, plumbing, electrical, roofing accounts):

1. **Ingest** via `lab/swipe.py` (sibling artifact to this doc)
2. **Sort by views**, identify top 5%, top 10%, viral threshold
3. **Extract first sentence** of transcription as the "hook" field
4. **Pattern-match** against archetype taxonomy (listicle-shock, cost-breakdown, transformation, etc.)
5. **Compute pattern frequency** + average views per pattern
6. **Validate or invalidate** existing frameworks per the `Validation matrix` template above
7. **Extract niche-specific hooks verbatim** into `prompts/ad-hooks/<niche>-bank.md`
8. **Add a 7-day render queue** of niche-specific listicle + cost-breakdown variants

Process should take ~2 hours per competitor account. After 5 competitor analyses, the framework library should be densely validated.

---

## 13. The 5 takeaways for UpMax

1. **The "Number X is the shocker" pattern is the cheat code** for home-services organic reach. Build a framework around it (now in `frameworks/listicle-shock-reveal.yaml`).
2. **Cost transparency is the second moat.** Specific dollar amounts + "what's it cost in your city?" CTA. Now in `frameworks/cost-breakdown.yaml`.
3. **Demote pretty before/after reels for organic.** Keep them for paid Meta carousels. Don't let clients waste organic budget on this format.
4. **Localize aggressively.** City + dollar incentive + neighborhood-level specificity beats national content for converting clicks to clients.
5. **Controversial opinions outperform neutral education** by 50-100×. Take a stance. "Never do this" beats "consider this."

---

## 14. The dataset itself

Source: user-shared CSV in May 2026, captured from `@dreamhomerenosyyc` on Instagram. 95 rows, columns: video name, description, transcription, comments, likes, views, video URL, post link, drive link.

Recommended preserve location: `db/swipe/dreamhomerenosyyc-2026-05.csv` (gitignored due to copyright on transcripts; metadata only in version control).
