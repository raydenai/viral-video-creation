# Research: Lip Sync + Talking-Head Pipelines (2026)

**Why this doc**: Talking-head UGC is the highest-converting paid format in 2026 and our existing scene-driven framework cannot produce it. This doc benchmarks every viable path from "voice clone + script" → "lip-synced talking-head MP4" — OSS, hybrid, and SaaS — with 2026 prices, GitHub health, GPU specs, and concrete failure modes. Sibling docs: [research-viral-ads-2026.md](research-viral-ads-2026.md) (the PAS / paid-ads framework that consumes these renders), [research-best-of-2026.md](research-best-of-2026.md) (organic).

---

## 1. Bottom-line recommendation

For a small lab making **5–20 talking-head ads/week**, do **not** roll OSS lip-sync in-house. The economics are wrong and the failure modes (jaw flicker, teeth artifacts, identity drift on bilabials) cost more in ad spend than the SaaS price.

The decision tree:

| Tier | Stack | Cost / 30s ad | Quality | When to use |
|---|---|---|---|---|
| **Default (chosen)** | Higgsfield Lip-Sync Studio (Speak v2 / lipsync-2) + ElevenLabs Starter cloned voice + Soul ID for the face | ~$0.10–0.40 of credits + $5/mo flat | Top-tier (Sync Labs lipsync-2 under the hood) | Already on the lab subscription, plugs into Soul ID |
| **Quality-max** | Arcads ($110/mo, 10 videos) for the casting library + ElevenLabs Creator ($22/mo) for our cloned voice OR Arcads built-in voices | $11/video + $22/mo | Best in market for UGC realism | Performance ads where identity must be a stranger, not the founder |
| **Realtime / interactive** | Hedra Live Avatars at $0.05/min via LiveKit + any LLM | $0.025 per 30s (live) | Sub-100ms latency | NOT our use case — log for later |
| **DIY / sovereignty** | Veo 3.1 native dialogue (already on Higgsfield) + Sync.so lipsync-2 retouch only when needed | $0.04/sec lipsync = $1.20 for a 30s redub | Mid-tier; native Veo is already 70% there | When we want a single-pass shot from existing scene-driven pipeline |

**Pick the default.** We are already paying Higgsfield. Soul ID gives identity consistency that Arcads cannot (Arcads is stranger actors). ElevenLabs $5 is the cheapest commercial-rights voice clone on Earth. Skip Arcads until we have evidence that founder-voice ads underperform stranger-voice ads at our scale.

**Skip OSS entirely** unless you have a 24GB+ GPU sitting idle. Wav2Lip's 96×96 mouth resolution looks like 2020. MuseTalk's 256×256 is acceptable but install pain (PyTorch 2.0.1 + CUDA 11.8 + four model checkpoints) eats a day every time the env breaks.

---

## 2. OSS lip-sync models

### 2.1 Health-check table (verified via `gh repo view`, May 2026)

| Repo | Stars | Forks | Last commit | License | Status |
|---|---|---|---|---|---|
| [Rudrabha/Wav2Lip](https://github.com/Rudrabha/Wav2Lip) | 12,975 | 2,809 | 2025-06-22 | None declared | Maintained-ish, commercial route is Sync Labs |
| [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | 5,709 | 812 | 2025-09-26 | Other (research) | Active, v1.5 shipped |
| [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | 13,788 | 2,626 | 2024-06-26 | Other | Effectively frozen |
| [ashawkey/RAD-NeRF](https://github.com/ashawkey/RAD-NeRF) | 929 | 158 | 2024-04-04 | MIT | Research-only |
| [bytedance/LatentSync](https://github.com/bytedance/LatentSync) | 5,663 | 930 | 2025-06-20 | Apache-2.0 | Active, ByteDance-backed |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 45,248 | 6,074 | 2024-08-16 | MPL-2.0 | Frozen — Coqui shut down Dec 2025; community fork at idiap/coqui-ai-TTS |

### 2.2 Per-model verdict

**Wav2Lip** (Rudrabha, 2020). Still the sync-accuracy champion (LSE-C metric is what it was trained against), but the 96×96 mouth-region resolution is *visibly* artifact-ridden in 2026 — blurry mouth, jaggy lip edges, flicker on plosives. The original authors now run [Sync Labs](https://sync.so/) commercially and 2.x mouths are an order of magnitude better than the OSS Wav2Lip. **Verdict: skip the OSS path; pay Sync.so $0.04/sec instead.**

**MuseTalk** (Tencent, v1.5 in 2025). Latent-space inpainting at 256×256, 30fps+ on a Tesla V100, real-time-capable. Best-in-class FID and CSIM (visual quality + identity preservation) per [the v2 paper](https://arxiv.org/html/2410.10122v2). Install: conda + Python 3.10, PyTorch 2.0.1 + CUDA 11.8, four model checkpoints (musetalk + dwpose + face-parse-bisent + sd-vae-ft-mse + whisper-tiny). VRAM: ~6–8 GB at FP16, 12+ GB recommended for stable 30fps, 16+ GB for FP32. **Verdict: the only OSS model worth running locally if you must.**

**SadTalker** (OpenTalker, CVPR 2023, last commit June 2024). Single-image-to-talking-portrait via 3DMM. Strength: full head motion (nods, tilts) from one photo, runs on consumer GPUs. Weakness: lip sync is noticeably less precise than Wav2Lip; effectively unmaintained. **Verdict: useful only when you have a single still and need head motion — for video-based pipelines, MuseTalk wins.**

**RAD-NeRF / ER-NeRF** (ashawkey, MIT). Per-person NeRF training takes hours per subject. 929 stars total, last commit April 2024. Beautiful demos, terrible production economics. **Verdict: research-only.**

**LatentSync** (ByteDance, 5.7K stars, Apache-2.0). Diffusion in latent space, strong identity preservation, can be slower than pixel-space. The pick if visual fidelity beats sync accuracy. **Verdict: viable secondary OSS option, but MuseTalk's v1.5 sync-loss training closed the gap.**

**VASA-1** (Microsoft Research). Demo only. Microsoft has explicitly stated no plans to release an API, demo, product, or implementation details until safety evaluations clear. As of May 2026, status unchanged. **Verdict: ignore until Microsoft ships.**

**EMO** (Alibaba). Integrated into Alibaba consumer apps (Tongyi Qianwen) but no general production API. **Verdict: ignore for Western lab use.**

**DiffTalk, GeneFace++**. Diffusion-based research talkers. GeneFace++ requires per-subject training (hours of GPU). No active commercial use we can find. **Verdict: skip.**

**The OSS reality check:** Wav2Lip's authors built Sync Labs commercially, MuseTalk is by Tencent's commercial entertainment arm, LatentSync is by ByteDance. The "OSS lip sync" landscape is increasingly research drops from companies whose paid product is the actual deliverable. Running any of these locally means running last quarter's paid model.

---

## 3. Commercial SaaS lip-sync

### 3.1 Comparison table

| Tool | Cheapest tier | Per-video cost | Lip-sync quality | Voice clone | API | Best for |
|---|---|---|---|---|---|---|
| **Higgsfield Lip-Sync Studio** | Already on creator plan | ~$0.10–0.40 in credits | Top-tier (multi-model) | ElevenLabs integrated | Yes | What we already pay for |
| **Arcads** | $110/mo (10 vids) | $11/video | Best UGC realism in market | Bundled actors | Yes | Stranger-actor UGC ads |
| **HeyGen** | $29/mo Creator | 200 credits = ~10 min Avatar IV | Excellent (Avatar IV) | ElevenLabs integrated | Yes ($5+ PAYG) | Avatar library + multilingual |
| **Synthesia** | $29/mo Starter | 10 min/mo | Stable for long-form, less expressive | Custom avatar $1k/yr add-on | Yes | Enterprise training, 160+ languages |
| **D-ID** | $5.99/mo Lite (10 min) | $3.33/min on Pro | Mid-tier, mechanical | Yes | Yes (all paid tiers) | Photo-to-talking-head only |
| **Captions.ai** | varies | n/a | Short-form/social focus | Yes | Limited | Captioning-first social workflow |
| **Hedra** | $10/mo (free 100 cr) | Live: $0.05/min | Character-3 strong; live <100ms | Via LiveKit/ElevenLabs | Yes (Feb 2026) | Real-time interactive avatars |
| **Akool** | $15/mo | 5 cr/10s 1080p | Strong, esp. face swap | Yes | Yes (REST) | Real-time in 150+ languages |
| **DupDub** | Free tier | varies | Decent | Yes (instant) | Limited | Multi-language localization |
| **Sync.so (Sync Labs)** | $5/mo Hobbyist | $0.04–0.133/sec | Best pure-lipsync API | No (lipsync only) | Yes (Python/TS SDK) | Adding lipsync to existing video |

### 3.2 Per-tool notes

**Higgsfield Lip-Sync Studio** is multi-model under one roof: Speak v2, lipsync-2 (Sync Labs), InfiniteTalk, Kling AI Avatar, Kling Lipsync, and Veo 3 are all selectable. Soul ID-trained characters work directly inside the studio. Workflow: Image (Soul/Nano Banana) → Character (Soul ID) → Video & Voice (Veo 3 or Lip-Sync Studio) → Polish. Voice cloning is via integrated ElevenLabs. InfiniteTalk handles >1 minute clips without identity drift. This is the single best fit for our existing stack and what the recommendation hinges on.

**Arcads** ($110/mo Starter, 10 videos = $11/video) is genuinely the most realistic UGC engine. Avatars are mocap'd from 1,000+ real consenting humans, not synthetic — micro-expressions and natural pauses are noticeably more convincing. Lip sync is best-in-class for short ads. *Limitations*: scripts >30s start to feel robotic, no built-in editor (export to CapCut), no free trial, credits don't roll over on lower tiers. Backed by $16M Eurazeo seed (Dec 2025). 6,000+ clients, ~100k videos/month. **Buy when you need stranger-actor diversity that Soul ID can't give us.**

**HeyGen** is the closest mainstream competitor. $29/mo Creator gets unlimited avatar videos at 1080p, 200 Premium Credits/month. Avatar IV is full-body with hand gestures and micro-expressions. Voice cloning is ElevenLabs-powered. API is separate ($5 minimum PAYG, charged per second generated). Median enterprise customer pays $10K/yr per [CheckThat.ai data](https://checkthat.ai/brands/heygen/pricing). **Skip in our stack — Higgsfield does the same things via the same underlying engines.**

**Synthesia** wins enterprise but loses creators. 240+ avatars, 160+ languages, 60K+ businesses, 90% of Fortune 100. Custom avatar costs $1,000/yr add-on on non-Enterprise plans. Stronger than HeyGen for long-form (10–15 min training modules) but less expressive for short-form ads. **Wrong shape for our lab.**

**D-ID** is the cheapest entry point ($5.99/mo) and the only major option for static photo-to-talking-head. But Pro at $49.99/mo for 15 min = $3.33/min — among the most expensive per minute. Lip sync visibly mechanical vs HeyGen/Arcads in side-by-side. **Skip unless we need photo-to-video on a $6 budget.**

**Captions.ai** is short-form-social-first. Auto-captioning + AI editing. Decent for TikTok-native quick edits. Not a serious lip-sync engine. **Adjacent tool, not a primary pick.**

**Hedra** Character-3 is solid; the breakthrough is **Live Avatars at $0.05/min** with sub-100ms latency via LiveKit. Bring your own LLM (OpenAI, Gemini, Claude) and TTS (ElevenLabs, Cartesia, OpenAI). Platform API launched Feb 2026. **Watch for live-conversation use cases; not relevant to batch ad rendering.**

**Akool** ($15+/mo) hit #1 on 2025 Inc. 5000 with $40M ARR. Strong on real-time + face swap + 150+ language streaming. Per-seat pricing punishes teams (10-person Business = $5K/mo list). Reviewers report 60+ min waits on Pro. **Pass.**

**DupDub** is a decent free-tier baseline with 700+ voices and instant cloning. Useful as a free testbed but not a primary tool.

**Sync.so (Sync Labs)** — pure lipsync API, no avatar generation. Built by the Wav2Lip authors. Models: lipsync-1.9 ($0.02/sec), lipsync-2 ($0.04/sec, $3/min on fal.ai), lipsync-2-pro ($5/min), sync-3 ($0.133/sec, handles obstructions, can open silent lips). Active speaker detection on multi-person video. **The right call when we have a Veo 3.1 clip whose lipsync is 90% there but needs a touch-up.**

---

## 4. Voice cloning layer

### 4.1 Comparison table

| Tool | Cheapest cloning tier | Languages | Quality | Cloning sample needed | API | Best for |
|---|---|---|---|---|---|---|
| **ElevenLabs** | $5/mo Starter (instant clone) | 70+ | Top of market (v3 model GA Mar 2026) | 60s instant / 3 min PVC | Yes | Default |
| **PlayHT** | $31.20/mo paid | 142 (cross-language) | Strong long-form | Instant | Yes | Multilingual long-form |
| **Resemble AI** | PAYG | Fewer | Enterprise-grade | 10s Rapid / more for Pro | Yes | SOC 2, deepfake detection |
| **OpenAI gpt-4o-mini-tts** | $15/1M chars | Many | Steerable, instructable | No clone — preset voices + custom | Yes | OpenAI-native dev workflow |
| **XTTS-v2 (Coqui)** | Free OSS | 17 | 85–95% similarity at 10s | 6s | Self-host | Sovereignty / unlimited volume |
| **Resemble Chatterbox** | Free OSS (MIT) | English-first | Beat ElevenLabs in 63.8% blind tests | 5–10s | Self-host | Free OSS clone of name-brand quality |
| **Suno / Udio** | Music-first | n/a | Voice is incidental | n/a | Limited | Music beds, not VO |

### 4.2 Per-tool notes

**ElevenLabs** Starter at $5/mo unlocks commercial rights + instant voice cloning + 30k credits/mo (~30 min of multilingual TTS or ~60 min of Flash). Creator at $22/mo unlocks Professional Voice Cloning (PVC) — the high-fidelity tier that holds up across long scripts. v3 model went GA in March 2026 with materially better emotion. **Lock in Starter as the lab's default voice line. Upgrade to Creator only when a 30-second ad is doubling >$10K/mo in spend and PVC fidelity matters.**

**PlayHT** ($31.20/mo entry) wins one job: cross-language voice cloning across 142 languages from a single English clone. **Defer until we are running multi-region ad sets.**

**Resemble AI** is the SOC-2 / regulated-industry pick. 22kHz audio cap is below ElevenLabs' 44.1kHz. Their open-source [Chatterbox](https://github.com/resemble-ai/chatterbox) is MIT-licensed and beat ElevenLabs in 63.8% of blind A/Bs — **interesting standby for sovereignty mode**.

**OpenAI gpt-4o-mini-tts** ($15/1M chars) excels at *steerability* — you instruct it not just on what to say but how. Lower word-error-rate than competitors. No true voice cloning; presets + a custom voice option. **Useful for the lab's agent layer, not for cloning founder voice.**

**XTTS-v2 / Coqui** is the only OSS path worth a paragraph. 17 languages, 24kHz output, 85–95% similarity from 10s of reference. Coqui shut down Dec 2025; community fork at [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS). **Coqui Public Model License (CPML)** — *not standard OSS*; commercial usage is ambiguous. Run on 8GB+ VRAM at minimum. **Reserve for batch dubbing where API costs would exceed self-host.**

**Suno / Udio** are music-generation tools. Not voiceover engines. Use only for music beds.

### 4.3 Voice-clone consent (mandatory before any client work)

Per [Magic Hour's 2026 legal guide](https://magichour.ai/blog/ai-voice-cloning-laws-and-ethics) and [DupDub's annotated template](https://www.dupdub.com/blog/voice-cloning-agreement), every cloned voice we use needs a signed consent doc with:

1. Explicit informed consent — names AI, names tools, names the voice donor
2. Defined scope: media types, languages, territories, duration
3. Revocation terms with destruction protocol and timeline
4. Compensation model (flat fee / royalty / inclusive of role)
5. **Explicit ban on AI training reuse** — without this, a vendor can argue training rights fall under "all media now known"
6. Disclosure obligations — TikTok, Meta, FTC require disclosure of cloned voices that mimic identifiable people

**California AB 1836** (2024) covers deceased likenesses. **NY A8887-B / S1228-C** mandates synthetic-performer disclosure. **EU AI Act** transparency obligations fully apply Aug 2, 2026. We need a single template at `notes/legal/voice-clone-consent.md` before we onboard our first client voice.

---

## 5. End-to-end pipeline diagrams

### Stack A — Pure-OSS (sovereignty)

```
Script (.txt)
   │
   ▼
XTTS-v2 (or Chatterbox) ──── 6-10s reference audio
   │ 24kHz WAV
   ▼
MuseTalk v1.5 ──── 1 still image OR 4-8s base clip
   │ 256x256 mouth, 30fps
   ▼
ffmpeg ──── B-roll cuts, captions, music bed
   │
   ▼
talking-head-NNN.mp4  (1080p)
```

**Cost per 30s ad**: $0 marginal + electricity + your time. **Quality bar**: mid-tier — visible mouth-region softness vs Arcads/HeyGen, identity holds. **Failure modes**: env breaks (PyTorch/CUDA mismatch), MuseTalk weights drift on uncommon faces, XTTS-v2 mispronounces unusual proper nouns. **GPU floor**: 12 GB VRAM. **Use only if** sovereignty matters more than 2 hours of pipeline-fixing per session.

### Stack B — Hybrid (Higgsfield-native + targeted lipsync touch-up)

```
Script with embedded dialogue ("...")
   │
   ▼
Veo 3.1 via Higgsfield ──── medium close-up shot, "no background music"
   │ 8s 1080p with native dialogue + lipsync
   ▼
[verify lip sync visually]
   │
   ├── PASS ──> done, ship
   │
   └── FAIL ──> Sync.so lipsync-2 retouch
                   │ $0.04/sec = $0.32 for 8s
                   ▼
                ffmpeg merge
                   │
                   ▼
                talking-head-NNN.mp4
```

**Cost per 30s ad**: ~$0.50–2 in Higgsfield credits + $0–1.20 lipsync touch-up. **Quality bar**: top-tier when Veo's native sync passes (~70% of takes per the lip-sync prompting docs). **Failure modes**: Veo hates >6s of dialogue per shot, robotic-voice tendency, fewer mouth closures on plosives. **Mitigation**: clone the founder voice via ElevenLabs and dub-overlay via Sync.so when Veo's voice fails the realism bar.

### Stack C — Pure SaaS (Arcads max-speed)

```
Script (.txt)
   │
   ▼
Arcads ──── pick from 1,000+ mocap actors
   │ ~5 minutes generation
   ▼
talking-head-NNN.mp4 (1080p, 30s, no editor inside)
   │
   ▼
CapCut for captions/B-roll/music
```

**Cost per 30s ad**: $11. **Quality bar**: best UGC realism in market. **Failure modes**: scripts >30s feel off, no identity continuity (different actor each batch unless you re-pick), no built-in editor. **Use when** stranger-actor UGC matters and we don't need founder identity.

### Stack D — Higgsfield-native (recommended default)

```
Founder photos (20+) ──> Soul ID training ──> persistent character
                                                  │
ElevenLabs ──── 60s reference of founder voice ──> instant clone (Starter $5/mo)
                                                  │
Script (.txt) ──> PAS framework (frameworks/pas-ad.yaml from research-viral-ads-2026.md)
                                                  │
                                                  ▼
                            Higgsfield Lip-Sync Studio
                            (Speak v2 / lipsync-2 / InfiniteTalk)
                                                  │ Soul ID face + cloned voice
                                                  ▼
                                  talking-head-NNN.mp4 with AIGC label baked
```

**Cost per 30s ad**: ~$0.10–0.40 in Higgsfield credits + $5/mo flat ElevenLabs. **Quality bar**: top-tier. **Failure modes**: Soul ID drift on extreme expressions, InfiniteTalk needed for >60s scripts, multilingual pickup is 70+ languages (Higgsfield Audio) vs Synthesia's 160+. **This is what we build.**

---

## 6. The Higgsfield Soul ID + voice clone + lip sync workflow

The **end-to-end "founder spokescharacter"** pipeline, step-by-step:

1. **Train Soul ID once.** Upload 20+ high-quality photos of the founder — same lighting, no sunglasses, varied expressions but consistent identity. Soul ID stores facial geometry, lighting, tone, and motion cues for cross-shot consistency. One-time setup. Output: a persistent `soul_id` token reusable across every render.

2. **Clone the founder voice once.** ElevenLabs Starter ($5/mo). Upload 60+ seconds of clean studio audio. Output: a `voice_id` reusable across every render. Sign + file [`notes/legal/voice-clone-consent-founder.md`](legal/voice-clone-consent-founder.md) before this step.

3. **Pick a framework + write the script.** PAS for ads (see [research-viral-ads-2026.md §2](research-viral-ads-2026.md)) or transformation/monologue for organic. Keep each shot's dialogue ≤6 seconds for Veo / Lip-Sync Studio sync stability.

4. **Render via Lip-Sync Studio.** From inside Higgsfield, choose Speak v2 (default) or lipsync-2 (Sync Labs under the hood, premium). Provide: Soul ID face, voice_id audio, script. For >60 seconds, switch to InfiniteTalk.

5. **AIGC compliance.** Higgsfield outputs from Veo 3 carry SynthID. For ads, also tick the AIGC box in TikTok Ads Manager and Meta Ads Manager — automated detection will flag anyway, but pre-disclosure preempts strikes.

6. **Edit / caption / music bed.** CapCut or our own scripts/.

7. **Archive.** Drop into `gallery/YYYY-MM-DD/render-NNN.mp4` + render-NNN.json with the new schema fields below.

The single biggest lift here is **step 1** — Soul ID trains *once* per identity. After that, every ad is a 5-minute job: write script, hit render, ship.

---

## 7. 2026 quality benchmarks + failure modes

### 7.1 Head-to-head quality (synthesized from [lipsync.com benchmark](https://lipsync.com/blog/open-source-lip-sync) + [MuseTalk v2 paper](https://arxiv.org/html/2410.10122v2))

| Metric | Wav2Lip | MuseTalk | LatentSync | SadTalker | Sync.so lipsync-2 | Higgsfield Speak v2 |
|---|---|---|---|---|---|---|
| Sync accuracy (LSE-C) | Highest | Comparable | Strong | Lower | Highest commercial | Highest commercial |
| Visual fidelity (FID) | Lower (96×96) | Highest OSS | High | Mid | Top-tier | Top-tier |
| Identity preservation (CSIM) | Moderate | Highest OSS | Strong | Mid | Top-tier | Top-tier |
| Output resolution | 96×96 mouth | 256×256 mouth | Latent | Frame-level | 1080p+ | 1080p+ |
| Real-time? | Fast | 30fps+ on V100 | Slower than pixel-space | Offline | Per-second API | Studio batch |

### 7.2 Failure modes that distinguish top vs mid-tier

- **Bilabial plosives (p, b, m).** Top-tier (Arcads, Higgsfield Speak v2, Sync.so lipsync-2-pro) actually *closes* the lips. Mid-tier and OSS often render the consonant without closure — instant uncanny-valley tell.
- **Jaw sliding / teeth flicker.** Wav2Lip and SadTalker both exhibit this. Diffusion models (MuseTalk, LatentSync) flicker less.
- **Eye tracking break.** SadTalker keeps eyes alive; Wav2Lip freezes them. MuseTalk can drift on long clips. Veo 3.1 with a long single take can get glassy-eyed at 6s+.
- **Hand/body cutoff.** All single-image talkers (SadTalker, D-ID, Hedra Character-3) cut at the shoulders or stiffen below the neck. Veo 3.1 and HeyGen Avatar IV are the only pipelines that produce believable hand gestures.
- **Identity drift past 30s.** Most models (including HeyGen non-Avatar-IV) drift after 30s. **InfiniteTalk** is the only model documented to maintain identity past 60s without per-shot re-anchoring.
- **Multilingual tells.** Cloned voices speaking a non-trained language often pronounce "th" / "rr" / tonal Mandarin wrong. Translated lip sync (Synthesia, HeyGen) is *better* than translated voice cloning at hiding this.

### 7.3 Real-time vs batch (latency)

For our use case (paid-ad rendering), **latency does not matter**. We're shipping pre-rendered MP4s to ad platforms. Real-time pipelines (Hedra Live Avatars at $0.05/min, Akool streaming) are for chatbots, sales agents, virtual receptionists. Note the cost asymmetry: Hedra Live is $0.025 for 30 seconds — *cheaper than batch* — because the model is amortized across many concurrent users. Useful when we eventually build agent-like products; irrelevant for ads.

### 7.4 Has anyone published a true 2026 head-to-head?

The closest things to comprehensive 2026 benchmarks are [lipsync.com's OSS roundup](https://lipsync.com/blog/open-source-lip-sync) and the [MuseTalk v2 paper](https://arxiv.org/html/2410.10122v2). Neither benchmarks SaaS (Arcads, HeyGen, Higgsfield) against OSS in a controlled study. **Recommendation**: when we deploy this pipeline, run our own 30-second scripted test through Stack A, B, C, D in parallel and rate each on a `vbench_axes` extension (lip_sync_accuracy, identity_preservation, mouth_artifacts, eye_aliveness, hand_naturalness 1–5).

---

## 8. AIGC labeling + compliance

C2PA Content Credentials are the universal substrate. As of 2026:

- **TikTok**: automated C2PA detection (Jan 2025). 1.3B+ AI videos auto-labeled. **Immediate strikes** for unlabeled AI ads (no warnings). 51,618 synthetic-media takedowns in H2 2025. Voice cloning of identifiable people: must be labeled or rejected. Generic TTS: exempt.
- **Meta**: dual-track. C2PA metadata reading auto-applies "AI Info" label. Ads Manager has a mandatory disclosure toggle. Failure to disclose = ad rejection + retroactive flagging.
- **YouTube**: manual creator-side flagging required.
- **EU AI Act**: full transparency obligations Aug 2, 2026. Fines up to €15M or 3% global turnover. Applies to anyone targeting EU users.

### What this means for our pipeline

- **Veo 3.1** auto-embeds SynthID. **Sora 2** auto-embeds C2PA. **Higgsfield** outputs from these inherit the metadata. ✅
- **MuseTalk / Wav2Lip / Sync.so** outputs are *not* C2PA-marked by default. We need to explicitly add disclosure when we use these.
- **Cloned founder voice** speaking "as the founder" in the founder's lab → low risk (it's the founder's own voice, consented). ✅
- **Cloned founder voice** voicing an Arcads stranger-actor → must be labeled. The voice impersonates the founder over a different face, which is a synthetic composite.
- **Add to `lab/disclose.py`**: extend the existing AIGC disclosure helper to cover lip-synced renders (`tts_provider`, `lip_sync_provider`, `voice_id` all entered into the disclosure metadata pre-upload).

---

## 9. What to add to the lab

### 9.1 New file: `lab/talking_head.py`

A single CLI orchestrator that takes a script + character reference and produces a lip-synced MP4 in `gallery/YYYY-MM-DD/render-NNN.mp4`. Mirrors the existing [`lab/render.py`](../lab/render.py) shape.

**CLI shape:**

```
./venv/bin/python projects/viral-video-creation/lab/talking_head.py \
  --script "your 30-second script body" \
  --character marcus \
  --voice-id 21m00Tcm4TlvDq8ikWAM \
  --tts-provider elevenlabs \
  --lip-sync-provider higgsfield \
  --duration 30 \
  --aspect 9:16 \
  --quality high
```

**Pipeline steps inside the script:**

1. Resolve character → look up Soul ID token in `characters/<name>/soul_id.json`.
2. Resolve voice → look up voice clone metadata in `characters/<name>/voice.json` (new file).
3. Generate audio via TTS provider (ElevenLabs default, Resemble/PlayHT optional).
4. Submit to Higgsfield Lip-Sync Studio with Soul ID + audio. (Fallback: Sync.so for retouch on a Veo 3.1 clip.)
5. Download, write `render-NNN.mp4` + `render-NNN.json`.
6. Call `lab/disclose.py` to verify AIGC labeling fields are populated before any ad upload.

**Provider abstraction**: `--lip-sync-provider` accepts `higgsfield` | `arcads` | `sync.so` | `musetalk-local`. Default = higgsfield. Each is a thin adapter under `lab/providers/`.

### 9.2 Schema additions to `gallery/YYYY-MM-DD/render-NNN.json`

Extend the existing render schema (see [render-002.json](../gallery/2026-05-09/render-002.json)) with a `talking_head` block:

```json
{
  "render_id": "render-007",
  "framework": "pas-ad",
  "beat_name": "agitate",
  "...existing fields...": "...",
  "talking_head": {
    "enabled": true,
    "character_id": "marcus",
    "soul_id_token": "soul-xyz789",
    "tts_provider": "elevenlabs",
    "voice_id": "21m00Tcm4TlvDq8ikWAM",
    "voice_clone_consent_doc": "notes/legal/voice-clone-consent-marcus.md",
    "lip_sync_provider": "higgsfield",
    "lip_sync_model": "speak_v2",
    "script_text": "...",
    "audio_path": "gallery/2026-05-09/render-007.audio.wav",
    "audio_duration_sec": 28.4,
    "lip_sync_quality": {
      "bilabial_closure": 5,
      "identity_preservation": 5,
      "eye_aliveness": 4,
      "hand_naturalness": 4,
      "mouth_artifacts_present": false
    },
    "aigc_label_applied": true,
    "c2pa_present": true,
    "synthid_present": true
  }
}
```

The existing `vbench_axes` block stays for raw video metrics. The new `talking_head.lip_sync_quality` block is talking-head-specific (rate after watching the take).

### 9.3 New file: `characters/<name>/voice.json`

```json
{
  "voice_id": "21m00Tcm4TlvDq8ikWAM",
  "provider": "elevenlabs",
  "tier": "starter_instant_clone",
  "reference_audio": "characters/marcus/voice-reference.wav",
  "consent_doc": "notes/legal/voice-clone-consent-marcus.md",
  "consent_signed_at": "2026-05-08",
  "permitted_languages": ["en", "es"],
  "permitted_uses": ["paid_ads", "organic_social", "internal"]
}
```

### 9.4 New folder: `notes/legal/`

Add three template stubs:

- `notes/legal/voice-clone-consent-template.md` — adapted from [DupDub's annotated template](https://www.dupdub.com/blog/voice-cloning-agreement) with the 7 mandatory clauses.
- `notes/legal/aigc-disclosure-checklist.md` — TikTok / Meta / EU pre-upload checklist.
- `notes/legal/founder-voice-clone-consent-self.md` — the founder signing a consent for their own voice, since clients/lawyers sometimes need this on file.

### 9.5 Cost estimates per pipeline (30-second ad)

| Stack | Cost per 30s ad | Time per ad | When to use |
|---|---|---|---|
| **Stack A** Pure-OSS (XTTS-v2 + MuseTalk + ffmpeg) | $0 marginal | 30–90 min incl. env wrangling | Sovereignty mode only |
| **Stack B** Hybrid (Veo 3.1 + Sync.so retouch) | $0.50–2 Higgsfield + $0–1.20 Sync.so | 5–15 min | When the scene-driven pipeline already has a near-passing take |
| **Stack C** Arcads | $11 + ElevenLabs ($0.20 amortized) | 5 min + CapCut | Stranger-actor UGC |
| **Stack D** Higgsfield Lip-Sync Studio + Soul ID + ElevenLabs | $0.10–0.40 + $5/mo flat | 5 min | **Default** |

For 20 ads/week:
- Stack D: ~$10–35/week + $5/mo flat = ~$40–145/month
- Stack C: $220/week = $880/month
- Stack A: $0 marginal but ~30 hours of human time (a real cost)

**Stack D wins on every axis except identity diversity, which Stack C solves only when needed.**

---

## 10. Sources

### OSS lip-sync
- [Rudrabha/Wav2Lip GitHub](https://github.com/Rudrabha/Wav2Lip)
- [TMElyralab/MuseTalk GitHub](https://github.com/TMElyralab/MuseTalk)
- [MuseTalk v2 paper (arxiv)](https://arxiv.org/html/2410.10122v2)
- [TMElyralab/MuseTalk on HuggingFace](https://huggingface.co/TMElyralab/MuseTalk)
- [OpenTalker/SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
- [bytedance/LatentSync GitHub](https://github.com/bytedance/LatentSync)
- [ashawkey/RAD-NeRF GitHub](https://github.com/ashawkey/RAD-NeRF)
- [5 Best Open-Source Lip Sync Tools (2026)](https://lipsync.com/blog/open-source-lip-sync)
- [21 Best AI Tools for Lipsync, Talking Avatars and Digital Humans in 2026](https://aifreeforever.com/blog/lip-sync-ai)
- [MuseTalk Deep Dive (Communeify)](https://www.communeify.com/en/blog/musetalk-tencent-real-time-ai-lip-sync/)

### Commercial SaaS
- [Higgsfield Soul Cast](https://higgsfield.ai/soul-cast)
- [Higgsfield Lip-Sync Studio](https://higgsfield.ai/lipsync-studio)
- [Higgsfield Soul Cast intro](https://higgsfield.ai/soul-cast-intro)
- [How to Create Talking AI Avatars With Higgsfield's Lip-Sync Studio (Scribe)](https://scribehow.com/page/How_to_Create_Talking_AI_Avatars_With_Higgsfields_Lip-Sync_Studio_in_2026__55RJhn-yTIi2yeS3EmookA)
- [Idea to Talking Character (Higgsfield blog)](https://higgsfield.ai/blog/Higgsfield-Google-Bring-Your-Character-to-Life)
- [Arcads.ai homepage](https://www.arcads.ai/)
- [Arcads AI pricing 2026 (eesel AI)](https://www.eesel.ai/blog/arcads-ai-pricing)
- [Arcads AI Review 2026 (Filmora)](https://filmora.wondershare.com/video-editor-review/arcads-review.html)
- [HeyGen pricing](https://www.heygen.com/pricing)
- [HeyGen API pricing](https://www.heygen.com/api-pricing)
- [HeyGen Pricing 2026 (CheckThat.ai)](https://checkthat.ai/brands/heygen/pricing)
- [Synthesia vs D-ID 2026 (FahimAI)](https://www.fahimai.com/synthesia-vs-d-id)
- [Synthesia Pricing 2026 (CostBench)](https://costbench.com/software/ai-video-generators/synthesia/)
- [HeyGen vs Synthesia (Colossyan)](https://landing.colossyan.com/posts/heygen-vs-synthesia/)
- [10 Best Synthesia Alternatives (Mirra)](https://www.mirra.my/en/blog/best-synthesia-alternatives)
- [D-ID alternatives (ngram.com)](https://www.ngram.com/blog/top-9-ai-video-creator-alternatives-to-d-id-in-2026-reviewed-and-compared)
- [Hedra AI Review 2026 (max-productive)](https://max-productive.ai/ai-tools/hedra/)
- [Hedra Live Avatars launch](https://news.aibase.com/news/19893)
- [Hedra AI talking avatar](https://www.hedra.com/uses/ai-talking-avatar)
- [Akool pricing (aimojo)](https://aimojo.io/akool-pricing/)
- [Sync.so pricing](https://sync.so/pricing)
- [Sync.so docs intro](https://sync.so/docs/introduction)
- [Sync Lipsync 2.0 on fal.ai](https://fal.ai/models/fal-ai/sync-lipsync/v2)
- [VASA-1 Microsoft Research](https://www.microsoft.com/en-us/research/project/vasa-1/)
- [VASA-1 paper (arxiv)](https://arxiv.org/html/2404.10667v1)

### Voice cloning
- [ElevenLabs pricing](https://elevenlabs.io/pricing)
- [Complete Guide to ElevenLabs Plans 2026 (Flexprice)](https://flexprice.io/blog/elevenlabs-pricing-breakdown)
- [ElevenLabs Pricing 2026 (BIGVU)](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/)
- [PlayHT vs ElevenLabs 2026 (FahimAI)](https://www.fahimai.com/play-ht-vs-elevenlabs)
- [Voice Generation Models Compared 2026 (SurePrompts)](https://sureprompts.com/blog/voice-generation-models-compared-2026)
- [coqui/XTTS-v2 on HuggingFace](https://huggingface.co/coqui/XTTS-v2)
- [Coqui TTS Review 2026 (qcall.ai)](https://qcall.ai/coqui-tts-review)
- [Coqui TTS GitHub](https://github.com/coqui-ai/TTS)

### Veo 3.1 / native audio
- [Veo 3 Native Audio Prompt Guide 2026](https://www.veo3ai.io/blog/veo-3-native-audio-prompt-guide-2026)
- [How to Make Characters Speak in Veo 3.1 (GlobalGPT)](https://www.glbgpt.com/hub/how-to-make-characters-speak-in-veo-3-1-the-ultimate-guide-to-dialogue-audio-lip-sync/)
- [AI Video Models with Native Audio Compared (Atlas Cloud)](https://www.atlascloud.ai/blog/guides/ai-video-models-native-audio-compared)
- [Veo 3.1 on fal.ai](https://fal.ai/models/fal-ai/veo3.1)

### Compliance / consent
- [TikTok AI Content Labeling 2026](https://www.auditsocials.com/blog/tiktok-ai-content-disclosure-rules-2026)
- [AI Video Ad Disclosure Requirements 2026 (Virvid)](https://virvid.ai/blog/ai-video-ad-disclosure-requirements-2026-meta-youtube-tiktok)
- [AI Disclosure Rules by Platform (Influencer Marketing Hub)](https://influencermarketinghub.com/ai-disclosure-rules/)
- [TikTok C2PA Content Credentials](https://newsroom.tiktok.com/en-us/partnering-with-our-industry-to-advance-ai-transparency-and-literacy)
- [AI Voice Cloning Laws 2026 (Magic Hour)](https://magichour.ai/blog/ai-voice-cloning-laws-and-ethics)
- [Voice Cloning Agreement Template (DupDub)](https://www.dupdub.com/blog/voice-cloning-agreement)
- [Synthetic Media Right of Publicity 2026 (Holon Law)](https://holonlaw.com/entertainment-law/synthetic-media-voice-cloning-and-the-new-right-of-publicity-risk-map-for-2026/)
- [9 Essential AI Clauses for Entertainment Contracts (Rodriques Law)](https://rodriqueslaw.com/blog/ai-clauses-entertainment-contracts/)
