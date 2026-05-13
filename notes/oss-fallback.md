# OSS Video-Gen Fallback (insurance doc)

**Recommendation: don't switch.** Higgsfield with creator-plan credits is faster than self-hosting any of the open-source models below. Self-hosting a video model is a side-quest, not the path to viral content.

This doc exists as **insurance** for two scenarios:

1. **Credit exhaustion**: we burn through 4,169 credits faster than expected and need to keep iterating without paying overage.
2. **Higgsfield outage / rate-limit / account ban**: hard dependency on a single SaaS is a known risk; OSS gives us a manual-mode fallback.

## Top OSS models (May 2026)

| Model | Approx VRAM | Strength | Weakness | Use when |
|---|---|---|---|---|
| **Wan 2.2** | 16-24 GB | MoE image-to-video, no watermark, runs on consumer GPU. Top community recommendation 2026. | Slower than Veo 3.1; less natural human motion. | Image-to-video drafts, no-budget periods. |
| **LTX-Video** (Lightricks) | 32+ GB | Real-time on RTX A6000, 30fps at 1216×704. Speed-optimized. | Lower visual fidelity than Veo; weaker prompt adherence. | Iterating on motion / camera moves cheaply. |
| **CogVideoX-5B** | 12 GB | Lightweight, 6s clips at 720×480. Runs on a 4090. | Low resolution, dated aesthetics. | Quick draft passes when you just need a placeholder shot. |
| **SkyReels V2** | 14-43 GB | Cinematic human-centric, the most "people-aware" OSS model. | Heavy VRAM, slow. | If we need consistent character work and Higgsfield Soul ID is unavailable. |
| **Mochi 1** (Genmo) | 24 GB | Open text-to-video, customizable, Apache 2.0. | Smaller than commercial models. | Custom-prompt experimentation we don't want to send to a SaaS. |
| **MAGI-1** | 16 GB | Long-form coherence via autoregressive chunked generation. | Newer, less battle-tested. | When we need 30+ second outputs without stitching. |
| **Open-Sora 2.0** | 32 GB | 11B params, benchmark-competitive with HunyuanVideo. | Heavy, fragile setup. | Only if Higgsfield's whole video lineup goes down. |

## What you'd need to operate

A single workstation with **at least 24 GB VRAM** (RTX 4090 or A6000) running Linux + CUDA. None of these run usefully on Apple Silicon. We don't have such a machine — we'd need to rent (RunPod / Vast.ai / GMI Cloud), which adds minutes-to-spin-up latency to every render and reintroduces the SaaS-dependency risk we were trying to avoid.

**Cost math (May 2026)**:

- RunPod RTX 4090 spot: ~$0.40/hr
- ~3 minutes to spin up + 30s-2min per render = ~3-5 renders per hour at $0.40 → ~$0.10/render compute, plus storage and bandwidth
- vs Higgsfield Veo 3.1 basic 4s @ ~$0.16/credit × 11 credits = $1.76/render

OSS is ~20x cheaper *per render* IF you can amortize the 3-min spin-up across many renders in a session. For one-off drafts the spin-up tax dominates. **Run OSS in batches, never one at a time.**

## What to do if Higgsfield goes down today

1. Switch the lab to read-only mode — no new renders, watch + rate the existing 6.
2. Do prompt engineering work that doesn't need rendering: write more genre files, expand archetype-bank.md, refine framework YAMLs.
3. If outage > 24h: rent a RunPod RTX 4090, use **Wan 2.2 image-to-video** for new drafts. Document each as `gallery/YYYY-MM-DD/render-NNN.json` with `model: "wan2.2_oss"` and `output_url: null` (since it's local-only).

## What we'd need to build to actually use OSS

We don't have any of this; treat it as a 1-2 day project IF we ever need it:

- A `lab/render_oss.py` that does image-to-video against a remote RunPod instance with the same JSON archive shape as our current `lab/render.py`.
- A docker image we can push to RunPod that has Wan 2.2 + ComfyUI + a tiny FastAPI shim to accept prompts via HTTP.
- Cost-tracking parallel to credit-tracking (compute hours, storage, egress).

## Why we're documenting this without building it

`compare.py` already gives us a measurable lens on Higgsfield's three model families (Veo / Kling / Seedance). If they all simultaneously fail OR get expensive, we have this doc. Until then, building OSS infra now is premature: it's a 2-day project to escape a hypothetical that hasn't happened.

## Sources

- [Top 7 OSS Video Models Hyperstack 2026](https://www.hyperstack.cloud/blog/top-7-open-source-video-models-2026)
- [Open Source AI Video 2026 Pixazo](https://pixazo.com/blog/open-source-ai-video-2026)
- [Wan 2.2 release notes](https://github.com/Wan-Video/Wan2.2)
- [LTX-Video repo (Lightricks, 9.3k⭐)](https://github.com/Lightricks/LTX-Video)
