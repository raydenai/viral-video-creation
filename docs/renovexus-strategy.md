# Renovexus — Content Strategy & Production Map

**Last updated**: 2026-05-10
**Status**: Working draft. Source-of-truth for every Renovexus render.

---

## Business model (the part most creators get wrong)

Renovexus is **not a remodel service**. It is a **lead-generation marketplace**: viral content → homeowner self-identifies as in-market → captures contact + project intent → sold to vetted local contractor as a lead.

This changes the CTA at the end of every video:

- **Wrong**: "Call us for a quote" / "Book a consultation"
- **Right**: "Get matched with 3 vetted contractors in your area — free" / "See if your zip code is covered" / "Find out what your remodel should cost in 60 seconds"

The promise is **clarity + protection + matching**, not service delivery.

---

## Avatar — Sarah Mitchell

| Attribute | Value |
|---|---|
| Age | 42 |
| Income | $85K HHI |
| Situation | Mid-renovation OR planning to renovate before selling |
| Primary fear | Getting ripped off by a contractor |
| Secondary fear | Spending money on the wrong things (no ROI) |
| Trigger emotions | Anxiety, defensiveness, FOMO on missing the "right" choice |
| Trust signals she responds to | Ex-contractors revealing secrets, specific dollar amounts, hidden-camera evidence, before/afters with addresses, "I almost made this mistake too" |
| Distrust triggers | Slick salespeople, vague pricing, "limited time offers", anything that looks corporate |
| Where she lives online | YouTube Shorts (lean-in research mode), Reels (passive scroll), Pinterest (planning mode), Facebook (advice-seeking) |
| Time-to-decision | 3-6 weeks of research before contacting anyone |

**Tonal contract**: Every video must feel like a friend who used to work in the trade quietly tipping her off. Not authoritative. Not corporate. Conspiratorial in her favor.

---

## The 6 Content Pillars (Sarah's pain matrix → format)

| Pillar | Sarah's pain | Best framework | Hook pattern | CTA |
|---|---|---|---|---|
| **Contractor Red Flags** | "How do I know who to trust?" | `proof-stack.yaml` + hidden-camera B-roll | "If your contractor says THIS, run" / "3 things they hope you never check" | "Get 3 pre-vetted bids → renovexus" |
| **Horror Stories** | "What if it goes wrong?" | `listicle-shock-reveal.yaml` | "$2 mistake cost this homeowner $20K" / "She paid the deposit. Then he disappeared." | "Don't get burned. Match with verified contractors → renovexus" |
| **Insider Secrets** | "What aren't they telling me?" | `monologue.yaml` (ex-contractor speaks to camera) | "Ex-contractor reveals: the $12 bathroom secret" / "I built kitchens for 20 years. Here's what I won't tell my own clients." | "Skip the lies. Real bids at renovexus" |
| **Tips & Tricks** | "How do I do this right?" | `hook-story.yaml` | "The bathroom quote LIE that's costing you thousands" / "3 questions every contractor hates" | "Get the full contractor-vetting checklist → renovexus" |
| **Before/After** | "Will it actually work / look good?" | `transformation.yaml` + `kitchen-before-after-reveal.yaml` | "From worst bathroom on the block → $15K over asking" / "She thought it was a teardown. Wait til you see it now." | "Want this for your home? See pricing in 60s → renovexus" |
| **Q&A** | "What's normal? Am I being weird?" | `monologue.yaml` | "Is $40K too much for a kitchen? Honest answer." / "Yes, you should question the change order." | "Want a sanity check on YOUR quote? → renovexus" |

---

## Top 5 Production Picks (from script bank)

Scored on: hook strength × Sarah-pain match × CPL economics (low CPM niches = better margin on lead resale).

1. **"$2 Mistake That Cost This Homeowner $20K"** — Horror Stories pillar. Tightest hook in the bank. Specific dollar tension. Frame: ex-PM camera-direct + grainy "evidence" inserts. Framework: `listicle-shock-reveal.yaml`. Target CPL: under $4.
2. **"From 'Worst Bathroom' to $15K Over Asking"** — Before/After pillar with seller ROI angle. Hits her listing-prep mental state directly. Frame: photo-realistic Veo same-room transform (the v2 kitchen technique). Framework: `transformation.yaml`. Target CPL: under $6 (resellable as both bathroom remodel + seller-prep lead).
3. **"If Your Contractor Says THIS, Run! (Hidden Camera Proof)"** — Contractor Red Flags. The "hidden camera" framing is the cheat code — feels journalistic, not advertorial. Frame: handheld POV + caption-burned dialogue stings. Framework: `proof-stack.yaml`. Target CPL: under $3.
4. **"Ex-Contractor Reveals: The $12 Bathroom Secret"** — Insider Secrets. Curiosity gap is razor-sharp (the $12 is the hook — it could be caulk, a vent fan, anything). Frame: weathered camera-direct in workshop. Framework: `monologue.yaml`. Target CPL: under $4.
5. **"The Bathroom Quote LIE That's Costing You Thousands"** — Tips & Tricks. Defensive education. Frame: explainer overlay + before/after price-card insert. Framework: `hook-story.yaml`. Target CPL: under $5.

These 5 cover 5 of the 6 pillars and stack against the 3 highest-fear states in the pain matrix. Producing them as a batch gives Renovexus a balanced opening salvo on YouTube Shorts and Reels.

---

## Production cost model (per video, Veo 3.1 standard)

| Cost line | Range |
|---|---|
| Higgsfield credits (4-6 generations × ~12cr) | 50-80 cr |
| Orpheus VO (Groq) | ~$0.01 |
| ffmpeg compute (local) | $0 |
| Disclosure/watermark/metadata | $0 |
| **Total per video** | **~$5-8 effective** |

Batch of 5: ~$30-40 in credits + 2-3 hours of pipeline time.

---

## Lead capture infrastructure (the missing half)

Every video links to a landing page. Without the page, the leads leak. Minimum viable funnel:

1. **Landing**: `renovexus.com/[city]/match` — 3 fields (zip, project type, timeline). One CTA: "Show me my contractors."
2. **Match logic**: contractor inventory keyed to zip + project type + capacity. If no match → waitlist + zip waitlist email.
3. **Contractor side**: simple CRM — leads delivered via email + dashboard, paid per lead or tiered.
4. **Compliance**: AI-disclosure on every video. Trust badge on landing page. No fake testimonials. Real reviews only.

**Status**: not in this repo. Lives in main `agency-ai-system` codebase. Future build path — Path C.

---

## What this repo produces

This repo is the **content factory**. Outputs per video:

1. `gallery/<date>-<slug>/<slug>-final.mp4` — master file
2. `gallery/<date>-<slug>/<slug>-PUBLISH.mp4` — AIGC-disclosed + watermarked (organic uploadable)
3. `gallery/<date>-<slug>/PUBLISH-PACK.md` — captions per platform + posting timing + Spark Ads upgrade path
4. `gallery/<date>-<slug>/thumbnail.jpg` — frame pick

Pipeline: refs (nano_banana_2) → beats (Veo 3.1) → VO (Orpheus) → music (ffmpeg synth) → assembly (lab/montage.py) → polish (lab/polish.py) → disclose (lab/disclose.py) → publish pack.

---

## Compliance checklist (every Renovexus render)

- [ ] No fake before/after pairs — must be either real homes (with permission) OR clearly AI-disclosed visualizations
- [ ] AI-generated label burned on screen lower-right
- [ ] AIGC metadata embedded in mp4 (artist, copyright, description, keywords)
- [ ] Disclosure-pack JSON sidecar for audit
- [ ] CTA points to Renovexus landing — never directly to a single contractor
- [ ] No specific city/contractor name claims without legal review
- [ ] No "guaranteed savings" or "save $X" promises without disclaimer

---

## Next-step decision tree

| If you have... | Do this |
|---|---|
| 30 min + 70 credits | Path A — render top pick #1 as a single demo |
| 2-3 hrs + 350 credits | Path B — batch top 5 |
| No credits, 30 min | Path C — sketch lead capture infra (landing + form + contractor CRM schema) in main repo |
| No credits, 20 min | Path D — re-paste the full 28-script bank into a saved file, then I produce the full ranking against Sarah's pain matrix |

The default the next time we touch this repo is Path D — without the persisted script bank, every future session loses context. Save it once, produce against it forever.
