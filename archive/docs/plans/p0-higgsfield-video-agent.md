# P0 — Higgsfield-only video agent

**Status**: planned, ready to scope into a single PR
**Date**: 2026-05-08
**Owner**: TBD
**Estimated effort**: 1-2 days, single PR
**Parent plan**: [docs/research/moneyprinter-turbo-teardown.md](../research/moneyprinter-turbo-teardown.md)
**Companion skill**: [skills/viral-video-creator/SKILL.md](../../skills/viral-video-creator/SKILL.md)

---

## 1. Why P0 before P1

The Higgsfield CLI is already logged in (`upmaxsocial@gmail.com`, creator plan, ~4,285 credits as of 2026-05-08) and exposes Veo 3.1, Kling 3.0, Seedance, Wan, Marketing Studio, nano_banana_2, product photoshoot, and Soul ID through one binary. We can ship a working `video_creator_agent` in 1-2 days **without touching MoviePy, FFmpeg, TTS, or compositor code**.

Marketing Studio + Veo 3.1 already produce captioned, audio-baked vertical videos. For the most common request shape — "make me a short ad for this product" — there is no need for the heavy MPT-vendored pipeline at all.

P1 (MPT compositor) becomes valuable only when bespoke multi-shot scripts arrive. Build P0 first, learn what real demand looks like, then decide whether to invest the ~5-7 days of P1 work.

## 2. Scope

### In scope (P0)

- `HiggsfieldVideoTool` — subprocess wrapper, cost-check + generate, returns URL
- `HiggsfieldImageTool` — `nano_banana_2` + product photoshoot
- `HiggsfieldSoulIdTool` — **full automation**: create + poll-to-completion + store `soul_id` against tenant config; lookup by name from agent runtime
- `video_creator_agent.py` — minimal LangGraph agent, system prompt routes to text-to-video / image-to-video / Marketing Studio / Soul ID lookup
- `tenant_higgsfield_quotas` table + `tenant_soul_ids` table + RLS policies + Pydantic models
- `POST /api/v1/video/render` route + Pydantic schemas
- `POST /api/v1/video/soul-id` route (training kickoff, returns job_id), `GET /api/v1/video/soul-id/{id}` (status), `GET /api/v1/video/soul-ids` (list per-tenant)
- Worker job for Soul ID training (long-poll the CLI, ~10 min) — uses existing `worker` service ([Railway service id `15972fb8`](../runbooks/))
- Frontend trigger from a single client dashboard page (render button + Soul ID upload UI)
- Tests: tool unit tests with mocked subprocess, route happy-path, quota-exceeded path, Soul ID training happy-path, Soul ID training failure refund
- Runbook: `docs/runbooks/higgsfield-video-agent.md`

### Explicitly out of scope (P0)

- MoviePy / FFmpeg / ImageMagick — not installed
- TTS providers (Edge / Azure / ElevenLabs) — Marketing Studio handles audio
- Whisper / faster-whisper captions — Higgsfield bakes captions in
- Multi-shot timeline composition
- Replication / Mode B reverse-engineering
- Batch / variation orchestration (Mode C)
- Stock B-roll (Pexels / Pixabay)
- Per-platform publishing — output is a Higgsfield URL the user can hand to existing `social_media_agent`
- HTTP API integration — Higgsfield only ships a CLI; subprocess is the only path

## 3. Architecture

```text
                  ┌─────────────────────────────────┐
                  │  POST /api/v1/video/render      │
                  │   {prompt, model, ...}          │
                  └────────────┬────────────────────┘
                               │
                  ┌────────────▼────────────────────┐
                  │  video_creator_agent (LangGraph)│
                  │  - validates request            │
                  │  - chooses model                │
                  │  - invokes tool                 │
                  └────────────┬────────────────────┘
                               │
       ┌───────────────────────┼────────────────────────┐
       │                       │                        │
┌──────▼────────┐    ┌─────────▼────────┐    ┌──────────▼─────────┐
│Higgsfield     │    │HiggsfieldImage   │    │HiggsfieldSoulId    │
│VideoTool      │    │Tool              │    │Tool                │
│(subprocess)   │    │(subprocess)      │    │(subprocess, read)  │
└──────┬────────┘    └─────────┬────────┘    └──────────┬─────────┘
       │                       │                        │
       └───────────────────────┴────────────────────────┘
                               │
                  ┌────────────▼────────────────────┐
                  │  `higgsfield` CLI (logged in)   │
                  │  - generate cost (gate)         │
                  │  - generate create --wait       │
                  └─────────────────────────────────┘

                  ┌─────────────────────────────────┐
                  │  tenant_higgsfield_quotas       │
                  │  (RLS, gate before each spend)  │
                  └─────────────────────────────────┘
```

## 4. Files to create

```text
src/graph/tools/marketing/higgsfield_video.py             ~180 LOC  HiggsfieldVideoTool, HiggsfieldImageTool, HiggsfieldSoulIdTool
src/graph/agents/layer2_marketing/video_creator_agent.py  ~150 LOC  agent with the three tools
src/services/higgsfield_quota_service.py                  ~100 LOC  per-tenant quota + audit log
src/api/routes/video_render.py                             ~80 LOC  POST /api/v1/video/render
src/api/schemas/video_render.py                            ~60 LOC  Pydantic request/response
supabase/migrations/2026MMDDHHMMSS_higgsfield_quotas.sql   ~50 LOC  table + RLS + indexes
tests/graph/tools/test_higgsfield_video.py                ~120 LOC  mocked subprocess paths
src/api/routes/video_soul_id.py                           ~120 LOC  POST/GET /api/v1/video/soul-id*
src/api/schemas/video_soul_id.py                            ~60 LOC  Pydantic
src/services/soul_id_service.py                            ~150 LOC  orchestrates training job + storage
src/workers/soul_id_training_worker.py                     ~100 LOC  long-running poller for `higgsfield soul-id wait`
tests/api/test_video_render.py                             ~80 LOC  route happy-path + quota-exceeded
tests/api/test_video_soul_id.py                            ~80 LOC  training kickoff + status + list
tests/services/test_higgsfield_quota_service.py            ~70 LOC  unit tests
tests/services/test_soul_id_service.py                     ~70 LOC  unit tests
docs/runbooks/higgsfield-video-agent.md                    ~80 LOC  oncall + cost monitoring runbook
frontend/components/video/HiggsfieldRenderButton.tsx       ~80 LOC  single-button trigger
frontend/components/video/SoulIdUploadDialog.tsx          ~120 LOC  5+ headshot picker + status polling
frontend/lib/hooks/use-higgsfield-render.ts                ~50 LOC  React Query mutation
frontend/lib/hooks/use-soul-id.ts                          ~70 LOC  React Query for create/list/status
```

## 5. Files to modify

```text
src/graph/registry.py                                     + register video_creator_agent
src/graph/agents/layer2_marketing/__init__.py             + import
src/api/routes/__init__.py                                + mount /video/render and /video/soul-id routers
src/services/skills_service.py                            + map video_creator_agent → viral-video-creator skill (tier-2)
frontend/lib/api/index.ts                                 + renderVideo() client (uses apiFetch)
frontend/app/dashboard/clients/[id]/tasks/page.tsx        + render button entry point (or wherever the natural CTA lives)
```

## 6. Data model

```sql
-- supabase/migrations/2026MMDDHHMMSS_higgsfield_quotas.sql
CREATE TABLE IF NOT EXISTS tenant_higgsfield_quotas (
    tenant_id           uuid PRIMARY KEY REFERENCES organizations(id) ON DELETE CASCADE,
    monthly_credit_cap  integer  NOT NULL DEFAULT 500,
    credits_used        integer  NOT NULL DEFAULT 0,
    period_start        date     NOT NULL DEFAULT date_trunc('month', now())::date,
    paused              boolean  NOT NULL DEFAULT false,
    paused_reason       text,
    updated_at          timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS higgsfield_render_audit (
    id              bigserial PRIMARY KEY,
    tenant_id       uuid NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    user_id         uuid REFERENCES users(id),
    model           text NOT NULL,
    prompt          text NOT NULL,
    credits_quoted  integer,
    credits_charged integer,
    output_url      text,
    job_id          text,
    error           text,
    created_at      timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX higgsfield_render_audit_tenant_created_idx
    ON higgsfield_render_audit (tenant_id, created_at DESC);

CREATE TABLE IF NOT EXISTS tenant_soul_ids (
    id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id       uuid NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    display_name    text NOT NULL,                          -- "Founder", "CEO", brand-creator name
    higgsfield_id   text,                                   -- the soul_id returned by the CLI; null until trained
    status          text NOT NULL DEFAULT 'training',       -- training | ready | failed
    error           text,
    image_paths     text[] NOT NULL,                        -- Drive paths or storage URIs the user uploaded
    created_by      uuid REFERENCES users(id),
    created_at      timestamptz NOT NULL DEFAULT now(),
    ready_at        timestamptz,
    UNIQUE(tenant_id, display_name)
);

CREATE INDEX tenant_soul_ids_tenant_status_idx
    ON tenant_soul_ids (tenant_id, status);

ALTER TABLE tenant_higgsfield_quotas ENABLE ROW LEVEL SECURITY;
ALTER TABLE higgsfield_render_audit  ENABLE ROW LEVEL SECURITY;
ALTER TABLE tenant_soul_ids          ENABLE ROW LEVEL SECURITY;

-- Standard tenant isolation (matches the rest of the repo)
CREATE POLICY higgsfield_quotas_tenant_isolation
    ON tenant_higgsfield_quotas FOR ALL
    USING (tenant_id = get_current_org_id());

CREATE POLICY higgsfield_audit_tenant_isolation
    ON higgsfield_render_audit FOR ALL
    USING (tenant_id = get_current_org_id());

CREATE POLICY tenant_soul_ids_tenant_isolation
    ON tenant_soul_ids FOR ALL
    USING (tenant_id = get_current_org_id());
```

Period rollover: handled in service code — when `period_start` is older than the current month, reset `credits_used = 0` and update `period_start`. Done atomically inside the same transaction as the quota check.

## 7. API surface

```text
POST /api/v1/video/render
Authorization: Bearer <token>

Request:
{
  "prompt": "slow cinematic push-in on a cabinet maker hand-finishing oak",
  "model": "veo3_1",                          // optional, default veo3_1
  "aspect_ratio": "9:16",                     // 9:16 | 16:9 | 1:1
  "duration": 8,                              // seconds
  "quality": "basic",                         // basic | standard | high
  "image_url": null,                          // optional, image-to-video
  "soul_id_name": "Founder",                  // optional, resolves to soul_id via lookup
  "marketing_studio": null,                   // optional bundle for ad mode
  "dry_run": false                            // if true, only return cost; don't spend
}

Response (success):
{
  "job_id": "hf_...",
  "output_url": "https://higgsfield.../video.mp4",
  "credits_charged": 80,
  "credits_remaining": 4205,
  "model": "veo3_1",
  "duration_seconds": 8,
  "audit_id": 1234
}

Response (quota exceeded, 402):
{
  "error": "QUOTA_EXCEEDED",
  "message": "Tenant cap of 500/month reached. Used 510, requested 80.",
  "credits_used": 510,
  "monthly_credit_cap": 500
}

Response (paused, 423):
{
  "error": "TENANT_PAUSED",
  "message": "Higgsfield rendering is paused for this tenant.",
  "paused_reason": "Manual review pending."
}
```

### Soul ID API surface

```text
POST /api/v1/video/soul-id
{
  "display_name": "Founder",
  "image_urls": ["...", "...", "...", "...", "..."]   // 5+ Drive/storage URLs
}
→ 202 Accepted
{
  "soul_id_record_id": "uuid",
  "status": "training",
  "estimated_completion_seconds": 600
}

GET /api/v1/video/soul-id/{id}
→ 200
{
  "id": "uuid",
  "display_name": "Founder",
  "status": "training | ready | failed",
  "higgsfield_id": "hf_soul_..." | null,
  "error": null | "string",
  "ready_at": "..." | null
}

GET /api/v1/video/soul-ids        # list per-tenant
→ 200 { "soul_ids": [ ... ] }
```

The render route accepts `soul_id_name` as a string; the agent resolves it to a `higgsfield_id` via `tenant_soul_ids` and refuses if status != ready.

## 8. Tool behavior contract

```text
HiggsfieldVideoTool.run(model, prompt, aspect_ratio, duration, quality, image_path?, soul_id?):
    1. shell out: `higgsfield generate cost <model> --prompt ... [--image ...]`
    2. parse credit cost from stdout
    3. call quota_service.try_charge(tenant_id, credits_quoted) — raises if cap or paused
    4. shell out: `higgsfield generate create <model> --prompt ... --wait --wait-timeout 20m`
    5. parse output URL
    6. quota_service.confirm_charge(audit_id, credits_charged)  # in case actual differs
    7. return {output_url, job_id, credits_charged}

    Failure paths:
    - cost-check fails (auth, model, bad param) → roll back nothing, raise typed error
    - quota check fails → never shell out generate create
    - generate create fails after charge → mark audit row as failed, refund the quota row in the same txn
    - timeout → return job_id with status="pending"; user can poll later

SoulIdService.train(display_name, image_urls, tenant_id, user_id):
    1. validate: len(image_urls) >= 5; tenant doesn't already have display_name
    2. download each image_url to a temp dir (curl, since CLI requires local paths)
    3. insert tenant_soul_ids row with status="training"
    4. dispatch worker job: soul_id_training_worker(record_id, display_name, local_paths)
    5. return record_id immediately

soul_id_training_worker(record_id, display_name, local_paths):
    1. shell out: `higgsfield soul-id create --name <display_name> --soul-2 --image x5+`
    2. parse soul_id from stdout
    3. shell out: `higgsfield soul-id wait <soul_id> --timeout 30m` (long-poll)
    4. on success: UPDATE tenant_soul_ids SET higgsfield_id, status='ready', ready_at=now()
    5. on failure: UPDATE tenant_soul_ids SET status='failed', error=<msg>
    6. cleanup: rm temp dir
    7. exceptions caught and persisted to error column — never crash the worker silently

    Failure paths:
    - any image download fails → mark failed before creating CLI invocation, no credits charged
    - CLI create fails → mark failed with stderr captured
    - wait timeout → mark failed with "training_timeout"; user can retry by creating a new record
```

## 9. Frontend

Two entry points on a client asset page:

```text
[Generate AI Video] → opens render modal:
   prompt: textarea
   model:  select (Veo 3.1 / Kling 3.0 / Marketing Studio)
   duration: 4 / 6 / 8
   aspect: 9:16 / 16:9
   image:  optional file picker
   soul_id: dropdown of tenant's `ready` Soul IDs (or "none")
   [Show cost] → calls /video/render with dry_run=true → displays credits + monthly remaining
   [Generate]  → calls /video/render → spinner → on completion shows preview + URL + Drive copy button

[Train a Soul ID] → opens upload dialog:
   display_name: text input ("Founder", "Sarah", etc.)
   images: 5+ headshot file picker (drag-drop)
   [Train]  → uploads to Drive → POST /api/v1/video/soul-id → status banner appears
            → polls every 30s until status=ready or status=failed (~10 min)
            → toast on completion; soul_id appears in render-modal dropdown
```

Real-time progress: simple polling at 5s intervals on the audit row (renders) and 30s on the Soul ID record (training). SSE/WS not required for P0.

## 10. Acceptance criteria

A reviewer can verify P0 is done by:

1. **Tool unit tests pass.** `pytest tests/graph/tools/test_higgsfield_video.py tests/services/test_soul_id_service.py -q` — green. Mocks `subprocess.run` and asserts CLI args, parsing, error paths.
2. **Render route happy path.** `POST /api/v1/video/render` with `{prompt, model: "veo3_1", duration: 4, quality: "basic"}` returns a real Higgsfield URL within 4 minutes. Audit row written with non-zero `credits_charged`.
3. **Quota exceeded path.** Set tenant cap to 1, attempt render — returns 402 with structured error, no audit row charged.
4. **Pause kill-switch.** Set `paused=true` on the tenant row, attempt render — returns 423, no CLI invocation.
5. **Soul ID training (automated).** Upload 5 headshots through the UI → status polls show `training` → within ~12 min, status flips to `ready`, `higgsfield_id` populated. Render with `soul_id_name="Founder"` then uses that avatar end-to-end.
6. **Soul ID failure refund.** Send only 4 images via API — returns 422 (validation) before any CLI call. Force a CLI failure (mocked in test) — record marked `failed` with stderr captured.
7. **Tier 1 gates.** `make check` clean, ruff + tsc clean, browser smoke from the trigger page works with no console errors and no broken network requests.
8. **Audit log review.** After 5 test renders + 1 Soul ID training, audit + soul-id tables show all rows with cost, output URLs, and timing.

## 11. Operational notes

- **Where the agent runs**: API service is fine — `higgsfield generate create --wait` blocks for 1-4 minutes which is OK for a dedicated render endpoint, but starves the event loop for any unrelated request. Two safe options: (a) spawn the subprocess on the worker service via the existing dispatcher and return job_id immediately + poll the audit row, or (b) run on API but cap `--wait-timeout 4m` and use a dedicated uvicorn worker for `/video/render`. Recommendation for P0: option (a) using the existing `worker` service ([Railway service id `15972fb8`](../runbooks/) per project memory).
- **CLI binary location**: must be on `$PATH` for the worker container. Add to Dockerfile.worker. If Higgsfield doesn't ship a Linux binary, fall back to a `pip install` of the Python package and call it as `python -m higgsfield`.
- **Auth token**: `higgsfield auth token` prints the current token. Store it in Railway env (`HIGGSFIELD_AUTH_TOKEN`) and write a `~/.higgsfield/config.json` at container boot from the env var, so the CLI sees a logged-in state.
- **Concurrency**: the `--wait` blocking call holds a process slot. Cap concurrent renders per worker at 4 (creator-plan rate-limit territory; verify with `higgsfield account status` first).
- **Cost monitoring**: cron job on `scheduler` service ([Railway service id `b7547654`](../runbooks/)) that runs `higgsfield account status --json` every 6h and emits a Slack/email alert if balance < 500 credits.

## 12. Resolved decisions & remaining open questions

**Resolved (2026-05-08):**

- ✅ **Subprocess vs HTTP API** → **CLI subprocess only.** Higgsfield does not expose a public HTTP API; the CLI is the only integration path.
- ✅ **Soul ID training in P0 vs P3** → **Ship in P0, fully automated.** Self-serve flow: 5+ headshot upload → background worker job → ~10 min training → record flips to `ready` → available in render dropdown.

**Still open (need product/founder input):**

1. **Tenant cap defaults**: what should the default `monthly_credit_cap` be for new tenants? 500 is a guess — at ~80 credits per high-quality Veo 3.1 render, that's ~6 videos/month. Needs a product call.
2. **Per-user vs per-tenant**: cap by tenant only, or also per-user within a tenant? P0 ships tenant-only unless flagged.
3. **Output retention**: Higgsfield URLs are publicly accessible. Should we mirror them to private Drive immediately on completion? P0 leaves them on Higgsfield's CDN; revisit if any client objects.

## 13. Linked artifacts

- **Skill**: [skills/viral-video-creator/SKILL.md](../../skills/viral-video-creator/SKILL.md)
- **MPT teardown**: [docs/research/moneyprinter-turbo-teardown.md](../research/moneyprinter-turbo-teardown.md)
- **Higgsfield CLI skill**: [`~/.claude/skills/higgsfield/SKILL.md`](../../.claude/skills/higgsfield/SKILL.md)
- **Repo memory**: [`memory/MEMORY.md`](../../.claude/projects/-Users-sezars-projects-agency-ai-system/memory/MEMORY.md) — credentials, quotas pattern (`SKILL_TOKEN_BUDGET`), Railway service IDs.
