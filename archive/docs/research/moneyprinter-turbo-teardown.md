# MoneyPrinterTurbo Teardown — Integration Plan for `video_creator_agent`

**Status**: research / proposed plan
**Date**: 2026-05-08
**Source**: [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) @ shallow clone in `~/projects/external/MoneyPrinterTurbo` (56.9k ⭐, MIT)
**Related skill**: [`skills/viral-video-creator/SKILL.md`](../../skills/viral-video-creator/SKILL.md)
**Target landing**: a new `video_creator_agent` in [src/graph/agents/layer2_marketing/](../../src/graph/agents/layer2_marketing/)

---

## 1. Why this repo

MPT is the highest-star (56.9k) and most production-mature OSS short-video pipeline. It already solves the four hard problems we'd otherwise hand-build:

1. **Multi-provider TTS** (Edge / Azure / SiliconFlow / Gemini) with submaker timing alignment — so captions auto-sync to audio.
2. **MoviePy + FFmpeg compositor** with subtitle rendering, BGM ducking, transitions, and aspect-ratio handling.
3. **Whisper-based subtitle generation + correction** (Levenshtein-aligned to source script).
4. **Stock footage search** (Pexels / Pixabay) with download + caching.

Their orchestrator (`task.py`, 395 LOC) is small and self-contained. We can lift the four service modules nearly intact and wrap them as LangGraph tools, then replace MPT's task runner with our existing agent pattern.

License is **MIT** — fork-and-vendor or import-as-dep both work.

---

## 2. MPT internals — module map

```text
~/projects/external/MoneyPrinterTurbo/app/services/
├── llm.py            559 LOC    Multi-provider script/terms generation     ❌ skip — UpMax already has Anthropic/OpenAI
├── voice.py         2066 LOC    TTS + submaker timing alignment            ✅ vendor — heaviest lift, highest value
├── material.py       277 LOC    Pexels / Pixabay video search & download   ✅ vendor — small, easy
├── subtitle.py       305 LOC    Whisper ASR + Levenshtein correction       ✅ vendor — small, easy
├── video.py          654 LOC    MoviePy compositor + FFmpeg concat         ✅ vendor — medium lift
├── task.py           395 LOC    Pipeline orchestrator                      🔄 rewrite as LangGraph agent
├── upload_post.py    147 LOC    Cross-platform publish                     ❌ skip — use existing social_media_agent
├── state.py          158 LOC    In-process task state machine              ❌ skip — use LangGraph state
├── utils/                       Helpers (font, sanitization, etc.)         ✅ vendor selectively
```

**Vendor surface**: ~3,300 LOC of Python (voice + material + subtitle + video + utils).
**Replace**: ~700 LOC (task + state + upload + llm).
**External deps added**: `moviepy==2.1.2`, `edge_tts==7.2.7`, `faster-whisper==1.1.0`, `pydub==0.25.1`, `azure-cognitiveservices-speech` (optional). FFmpeg + ImageMagick must be available on the host.

---

## 3. Mapping → UpMax architecture

| MPT module | New UpMax landing spot | Notes |
| --- | --- | --- |
| `voice.py` | [`src/graph/tools/marketing/voice_synthesis.py`](../../src/graph/tools/marketing/) (NEW) | Wrap as `VoiceSynthesisTool`. Start with Edge TTS (free) and Azure (premium); add ElevenLabs as the brand-voice tier (not in MPT). |
| `material.py` | [`src/graph/tools/marketing/footage_sourcing.py`](../../src/graph/tools/marketing/) (NEW) | Wrap Pexels + Pixabay search/download. Add S3/Drive client-asset path as a third source. |
| *(no MPT analogue)* | [`src/graph/tools/marketing/higgsfield_video.py`](../../src/graph/tools/marketing/) (NEW, **Phase 0**) | Subprocess wrapper around the existing `higgsfield` CLI skill. Covers Veo 3.1 / Kling 3.0 / Seedance / Marketing Studio / Soul ID — replaces the entire "AI generation" lane MPT doesn't have. |
| `subtitle.py` | [`src/graph/tools/marketing/subtitle_generator.py`](../../src/graph/tools/marketing/) (NEW) | `faster-whisper` is GPU-friendly; for Railway we'll likely use Edge ASR or Azure ASR cloud as default and keep Whisper as opt-in. |
| `video.py` | [`src/graph/tools/marketing/video_compositor.py`](../../src/graph/tools/marketing/) (NEW) | Heaviest port. MoviePy + FFmpeg. Run inside a worker (not the API process) — see §6 deployment notes. |
| `task.py` | [`src/graph/agents/layer2_marketing/video_creator_agent.py`](../../src/graph/agents/layer2_marketing/) (NEW) | Rewrite as `BaseAgent` subclass. Pipeline becomes a LangGraph subgraph: validate → tts → footage → subtitles → compose → render → handoff. |
| `upload_post.py` | [`src/graph/agents/layer2_marketing/social_media_agent.py`](../../src/graph/agents/layer2_marketing/social_media_agent.py) (existing) | Extend if needed. SchedulePostTool / connected accounts already handle multi-platform. |
| `llm.py` | [`src/services/anthropic_service.py`](../../src/services/anthropic_service.py) (existing) | Skip MPT's multi-provider abstraction — use Claude directly. |
| `state.py` | LangGraph `AgentState` (existing) | MPT's bespoke state machine has no place in our setup. |
| `config.example.toml` | DB-backed `tenant_governance_settings` + per-agent skill registry | Provider keys live in env / Vault, never in checked-in TOML. |

---

## 4. Phased rollout

### Phase 0 — Higgsfield-only video agent (1 PR, 1-2 days) ⭐ ship this first

**Goal**: a working `video_creator_agent` that produces a real MP4 today, with zero MoviePy / FFmpeg / TTS / compositor work. Pure CLI wrapper around the existing [`higgsfield`](../../.claude/skills/higgsfield/SKILL.md) skill (logged into `upmaxsocial@gmail.com`, creator plan, ~4,285 credits as of 2026-05-08).

What ships:

- `HiggsfieldVideoTool` — `subprocess` wrapper that runs `higgsfield generate cost` then `higgsfield generate create ... --wait` and returns the URL.
- `video_creator_agent.py` — minimal LangGraph agent with the tool, system prompt routing to text-to-video / image-to-video / Marketing Studio / Soul ID lookup.
- `tenant_higgsfield_quotas` table — credits-per-tenant gate. Mirrors the existing `SKILL_TOKEN_BUDGET` pattern. Without this we leak credits across tenants.
- `POST /api/v1/video/render` — accepts `{prompt, model, aspect_ratio, duration, image_url?, soul_id?}` and returns the Higgsfield URL.

What's deferred:

- TTS, captions, MoviePy, FFmpeg, MPT vendoring — none of it. Higgsfield Marketing Studio + Veo 3.1 already produce captioned, audio-baked videos.
- Multi-shot timeline composition.
- Replication mode (Mode B) reverse-engineering.

This proves end-to-end "user request → tenant-quota check → Higgsfield call → published-URL return" in our infra in days, not weeks. Detailed scope: [docs/plans/p0-higgsfield-video-agent.md](../plans/p0-higgsfield-video-agent.md).

### Phase 1 — Minimum viable production agent (1-2 PRs, ~5-7 days)

**Goal**: produce a captioned 30s vertical MP4 from an approved script, no stock footage yet — voice-over + simple Ken-Burns over user-uploaded image, with captions.

Surface area:

- `video_creator_agent.py` with one tool: `VoiceSynthesisTool` (Edge TTS only)
- Minimal compositor: voice + single image ken-burns + auto-captions from TTS submaker timestamps
- Pipeline runs synchronously within the request for ≤30s scripts (acceptable on Railway)
- Output stored in client Drive folder via existing Drive integration
- Hand off to `social_media_agent` for scheduling

**Cut from P1**: Whisper, stock footage, AI-generated B-roll, replication mode, multi-language, batch.

This proves the rendering loop works in our infra with one new dep (`moviepy` + `edge_tts`).

### Phase 2 — Stock footage + caption polish (1 PR, ~3-4 days)

- Add `FootageSourcingTool` (Pexels, Pixabay)
- Add `SubtitleGeneratorTool` (faster-whisper or cloud ASR)
- Async render: kick off via worker, return job ID, webhook on completion
- Multiple aspect-ratio derivatives (9:16 master → 1:1 + 16:9)

### Phase 3 — Replication mode (1 PR, scope TBD)

- Mode B replication: frame extraction → vision LLM analysis → structured breakdown → replication prompt
- Mode C batch variation (hook-only regen against locked body+CTA)
- AI footage source is **already shipped in Phase 0** via `HiggsfieldVideoTool` — Phase 3 just adds the analyser + prompt-assembler that feeds it.
- Soul ID training pipeline: per-tenant founder/creator headshot ingestion → `higgsfield soul-id create --soul-2` → store `soul_id` on `tenant_governance_settings`.

### Phase 4 — Brand voice + UGC at scale

- ElevenLabs voice cloning per client/founder (stored as `tenant_governance_settings` voice profile)
- Avatar / lip-sync pipeline (HeyGen or Akool) for talking-head UGC
- Performance feedback loop: pull view-through and engagement data from analytics agent → feed Mode C variation generation

---

## 5. Concrete first-PR scope (Phase 1)

Files to create:

```text
src/graph/agents/layer2_marketing/video_creator_agent.py     ~200 LOC
src/graph/tools/marketing/voice_synthesis.py                  ~150 LOC (wraps edge_tts)
src/graph/tools/marketing/video_compositor.py                 ~250 LOC (port video.py minimum)
src/api/routes/video_render.py                                ~100 LOC (POST /api/v1/video/render)
src/api/schemas/video.py                                      ~50  LOC (pydantic models)
tests/api/test_video_render.py                                ~80  LOC
tests/graph/test_video_creator_agent.py                       ~60  LOC
docs/runbooks/video-render-deploy.md                          ~80  LOC
```

Files to modify:

```text
src/graph/registry.py                                         + register video_creator_agent
src/graph/agents/layer2_marketing/__init__.py                 + import
pyproject.toml                                                + moviepy, edge-tts, pydub
Dockerfile (worker)                                           + apt-get install ffmpeg imagemagick fonts
Makefile                                                      + make video-deps target
```

**Acceptance criteria for the P1 PR**:

1. `POST /api/v1/video/render` accepts `{script, voice_id, image_url}` and returns a Drive URL within 60s for a 30s script.
2. Output MP4 is 1080×1920, voice-over plays clean, captions appear word-by-word.
3. Failure modes return structured errors (no FFmpeg, TTS rate-limited, image fetch failed).
4. `make check` clean. `pytest tests/api/test_video_render.py` passes.
5. Browser smoke: trigger from a client dashboard page, see status update, click through to the rendered file in Drive.

---

## 6. Deployment & infra notes

- **MoviePy + FFmpeg** are CPU-heavy. Do NOT run rendering inside the `api` Railway service — it'll block the event loop and starve unrelated requests. Run it inside the existing `worker` service ([Railway worker id `15972fb8`](../../docs/runbooks/railway-services.md) per project memory) with a queue (the `worker` already has Celery/RQ-style dispatch — confirm during P1 build).
- **Memory ceiling**: 30s 1080p render peaks at ~1.5 GB resident in MoviePy 2.x. Worker memory limits need a check before P1 ships.
- **Disk**: each render produces a temp dir of ~200-400 MB. Auto-cleanup hook required; Railway ephemeral disk is fine if cleanup runs.
- **ImageMagick policy file**: TextClip subtitle rendering breaks on default ImageMagick policy. The Dockerfile must drop a permissive `policy.xml` (MPT's repo has a working example at `resource/policy.xml`).
- **FFmpeg version**: pin to ≥6.0. MPT pins implicitly via Dockerfile; we should pin explicitly.
- **Worker concurrency**: default to 1 video render per worker process. MoviePy is not thread-safe across renders.

---

## 7. Risks & open questions

| Risk | Severity | Mitigation |
| --- | --- | --- |
| MoviePy 2.x is a major API rewrite vs 1.x; community examples mostly target 1.x | Medium | Vendor MPT's `video.py` as-is — they're already on 2.1.2. |
| ImageMagick policy / font path issues on Railway | Medium | Test in P1 worker Dockerfile build before merging the API surface. |
| FFmpeg licensing for redistributed binaries | Low | We don't redistribute binaries; we install via apt at build. LGPL build is fine. |
| Render time per video at scale | Medium | Async + queue from P2. Cache TTS outputs by (text, voice) hash. |
| TTS provider rate limits | Medium | Multi-provider fallback chain (Edge → Azure → ElevenLabs). |
| Storage costs (raw clips + temp files) | Low | TTL-based cleanup on Drive uploads + worker temp dirs. |
| MPT is a single-maintainer Chinese-language project; upstream may break | Low | We vendor selectively, don't track upstream releases. Fork-and-freeze model. |

**Open questions for the user before P1 starts**:

1. **Vendor or import?** — Fork MPT into `vendor/moneyprinter/` (full control, easier patches) vs `pip install moneyprinterturbo` (cleaner but they don't publish to PyPI as a library). Recommendation: vendor selectively (copy the four service files, no fork).
2. **TTS provider tier**: do we ship P1 with Edge TTS only (free, decent) or pay for ElevenLabs out of the gate (premium, brand-voice clones)?
3. **Worker queue**: is the existing `worker` service already wired to a queue, or do we add Celery/RQ as part of P1?
4. **Rendering quota per tenant**: do we meter video renders per `tenant_governance_settings` (like the existing `SKILL_TOKEN_BUDGET` pattern)?

---

## 8. Composition with the new skill

The [`viral-video-creator`](../../skills/viral-video-creator/SKILL.md) skill is the **prompt-time interface** — it tells the agent *how* to think about a viral video request (modes, footage strategy, hook tactics, QC checklist).

The `video_creator_agent` will be the **runtime interface** — it owns the tools and the LangGraph subgraph that actually executes the pipeline.

The skill's "Integration Points" section already cross-links here. When P1 lands, also:

- Register the skill in the agent's `skill_categories` allow-list so it loads tier-2 (per [`docs/runbooks/skills-and-workflows-deploy.md`](../runbooks/skills-and-workflows-deploy.md)).
- Add a Workflow Skill node binding for `viral-video-creator` so workflows can lazy-load it before the video agent runs.

---

## 9. References

- MPT repo: <https://github.com/harry0703/MoneyPrinterTurbo>
- Local clone: `~/projects/external/MoneyPrinterTurbo` (shallow, depth=1)
- Companion skill: [`skills/viral-video-creator/SKILL.md`](../../skills/viral-video-creator/SKILL.md)
- Reverse-engineering inspiration: [dingtom336-gif/viral-video-replicator](https://github.com/dingtom336-gif/viral-video-replicator) — already a Claude Code Skill, model for Mode B implementation in Phase 3.
- Curated landscape: [augstai/awesome-ai-video-generation](https://github.com/augstai/awesome-ai-video-generation), [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) (Creative & Media section).
