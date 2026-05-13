# Viral Video Lab — Handoff to parallel agent

**Status as of 2026-05-09**: lab v0.1 is built and smoke-tested. CLI reachable, ~4,169 credits, ~11 cr per Veo 3.1 basic 4s render. Zero credits spent in this session. Awaiting first real render and the 5 proposed differentiator features.

> Read this file top-to-bottom. It's everything the other agent (or future you) needs to continue without re-doing the research.

---

## 1. TL;DR

The user is dogfooding viral-video generation locally before integrating into UpMax (the agency platform). Two stacks coexist:

- **The lab** (`~/projects/viral-video-creation/`, this repo — standalone since 2026-05-13) — personal CLI workbench. **Active.**
- **The UpMax integration** (canonical paths under `~/projects/agency-ai-system/{src,supabase,tests}/`) — frozen until lab proves quality. Migration NOT applied. Frontend NOT built.

Pick up from §6 below for the next concrete moves.

---

## 2. Repo state (what's on disk right now)

### Lab — actively used

```text
viral-video-creation/          ← standalone repo root
├── README.md                  workflow guide
├── HANDOFF.md                 this file
├── lab/
│   ├── render.py              single render: cost → confirm → spend → archive
│   ├── batch.py               hook A/B variants from a locked body
│   └── gallery_index.py       regenerate gallery/index.html
├── prompts/
│   ├── hooks/starter-pack.txt              (8 hook patterns)
│   ├── product-ads/marketing-studio-recipes.md
│   └── faceless-niches/recipes.md          (5 niche recipes)
├── gallery/                   empty; renders land here as YYYY-MM-DD/render-NNN.{mp4,json}
│   └── index.html             (regenerable; currently 0 renders)
├── notes/learnings.md         daily review template
└── archive/                   the integrated P0 source code (frozen reference)
```

### UpMax integration — frozen but live in registry

```text
src/services/higgsfield_cli.py                        364 LOC  CLI subprocess wrapper
src/services/higgsfield_quota_service.py              297 LOC  per-tenant credit budget
src/services/soul_id_service.py                       151 LOC  Soul ID training orchestration
src/workers/soul_id_training_worker.py                104 LOC  long-poll worker
src/graph/tools/marketing/higgsfield_video.py         384 LOC  3 LangChain tools
src/graph/agents/layer2_marketing/video_creator_agent.py 86 LOC  registered as VIDEO_CREATOR_AGENT
src/api/routes/video_render.py                        200 LOC  POST /api/v1/video/render
src/api/routes/video_soul_id.py                       112 LOC  POST/GET /api/v1/video/soul-id*
src/api/schemas/video_render.py                        68 LOC
src/api/schemas/video_soul_id.py                       49 LOC
supabase/migrations/20260518000002_higgsfield_video_agent.sql   3 tables + RLS — NOT applied yet
tests/services/test_higgsfield_cli.py                 162 LOC  19 tests
tests/services/test_higgsfield_quota_service.py       159 LOC   9 tests
tests/services/test_soul_id_service.py                174 LOC   6 tests
tests/api/test_video_render_schemas.py                 76 LOC  10 tests
```

44/44 tests passing. Ruff clean. Agent shows up in the registry list. **Do NOT touch the integration paths until the lab graduates** (criteria in `README.md`).

### Skill + docs

```text
skills/viral-video-creator/SKILL.md                   prompt-time skill (270th in catalog)
docs/research/moneyprinter-turbo-teardown.md          MPT integration plan, archived
docs/plans/p0-higgsfield-video-agent.md               P0 PR scope
```

---

## 3. Smoke test results (verified)

```bash
$ which higgsfield
/opt/homebrew/bin/higgsfield

$ higgsfield account status
upmaxsocial@gmail.com — creator plan, 4169.25 credits

$ ./venv/bin/python lab/render.py \
    --prompt "slow cinematic push-in on a coffee mug, soft window light from the left" \
    --duration 4 --quality basic --dry-run
  cost quote: 11 credits  (balance after: ~4158 of 4169)
```

**Cost data point**: Veo 3.1 basic 4s ≈ **11 credits**. At 4,169 credits that's ~378 cheap drafts or ~50 high-quality 8s finishes. Run cheap until winners are identified.

---

## 4. Competitive landscape (GitHub research, 2026-05-09)

### The top 3 Higgsfield repos on GitHub

| Repo | ⭐ | Pattern | What they have | What they're MISSING |
|---|---|---|---|---|
| [beshuaxian/higgsfield-seedance2-jineng](https://github.com/beshuaxian/higgsfield-seedance2-jineng) | 478 | 15 Claude skill files (MIT) | 2-second hook framework, camera encyclopedia, sound design, 5+ example prompts/genre, bilingual EN/ZH | NO automation, NO gallery, NO cost gating, NO ratings — "paste output into the Higgsfield web UI" |
| [AKCodez/higgsfield-claude-skills](https://github.com/AKCodez/higgsfield-claude-skills) | 98 | 19 slash commands + Playwright browser automation | UGC pipeline (character → image → video), web-UI automation | Brittle browser scripts, no cost gating, no measurement, no gallery |
| [OSideMedia/higgsfield-ai-prompt-skill](https://github.com/OSideMedia/higgsfield-ai-prompt-skill) | 60 | 20 sub-skills, 10 genre templates, MCSLA formula | `seedance_lint.py` preflight, `db/quality-memory.json`, model-selection guide, Soul ID consistency | No execution loop, no cost data, no gallery, no rating |

### Plus

- [higgsfield-ai/cli](https://github.com/higgsfield-ai/cli) (109⭐) — official CLI, MIT
- [higgsfield-ai/higgsfield-client](https://github.com/higgsfield-ai/higgsfield-client) (42⭐) — official Python SDK
- [higgsfield-ai/higgsfield-js](https://github.com/higgsfield-ai/higgsfield-js) (19⭐) — official Node SDK
- [geopopos/higgsfield_ai_mcp](https://github.com/geopopos/higgsfield_ai_mcp) (27⭐) — MCP server

### Pattern across all of them

**Every public Higgsfield repo is a prompt cookbook. Nobody has built the execution + measurement loop.** That's our open lane.

---

## 5. Where the lab already wins

| Capability | Lab | beshuaxian | AKCodez | OSideMedia |
|---|---|---|---|---|
| Cost quote before spend | ✅ | ❌ | ❌ | ❌ |
| Local gallery with metadata | ✅ | ❌ | ❌ | ❌ |
| Rate-after-watching workflow | ✅ | ❌ | ❌ | ❌ |
| Hook A/B batch | ✅ | ❌ | ❌ | ❌ |
| Reproducibility (per-render JSON) | ✅ | ❌ | ❌ | ❌ |
| Cost discipline defaults | ✅ | ❌ | ❌ | ❌ |
| Direct CLI (no browser scripting) | ✅ | ✅ | ❌ | ✅ |
| Genre prompt template count | **3** | **15** | 15 | **20** |
| Camera/lighting encyclopedia | ❌ | ✅ | ✅ | ✅ |
| Soul ID consistency helpers | ❌ | partial | ✅ | ✅ |
| Replication (viral URL → prompt) | ❌ | ❌ | ❌ | ❌ |
| Cross-model parallel A/B | ❌ | ❌ | ❌ | ❌ |
| Winners-memory DB | ❌ | ❌ | ❌ | partial |

---

## 6. The 5 highest-leverage features to add (proposed, NOT yet built)

These are ranked by leverage. The user has approved the concept; specific scope was the open question when this handoff was written.

### Feature 1 — Genre prompt library import (1 hour)

**Problem**: We have 3 starter recipes; competitors have 15-20.

**Plan**: Pull MIT-licensed `beshuaxian/higgsfield-seedance2-jineng` skills into [prompts/genres/](prompts/genres/). Preserve attribution (LICENSE file + README link).

**Files to create**:
```
prompts/genres/
├── README.md                      attribution + index
├── 01-cinematic.md
├── 02-3d-cgi.md
├── 03-cartoon.md
├── 04-comic-to-video.md
├── 05-fight-scenes.md
├── 06-motion-design-ad.md
├── 07-ecommerce-ad.md
├── 08-anime.md
├── 09-product-360.md
├── 10-music-video.md
├── 11-social-hook.md
├── 12-brand-story.md
├── 13-fashion-lookbook.md
├── 14-food-beverage.md
└── 15-real-estate.md
```

Each is a focused `.md` extracted from the upstream `SKILL.md`. Use them as Claude prompt context when designing renders. **Do not just clone the repo — extract the prompt content into our format**, since their content is `Claude skill` shaped, not `.txt prompt files` shaped.

**Pull command**:
```bash
git clone --depth 1 https://github.com/beshuaxian/higgsfield-seedance2-jineng /tmp/hf-genres
# Extract prompts/templates from /tmp/hf-genres/skills/*/SKILL.md → prompts/genres/
```

### Feature 2 — `lab/compare.py` (cross-model parallel A/B)

**Problem**: Nobody has same-prompt-many-models comparison. We can answer "which model wins for THIS prompt" empirically per render.

**Spec**:
```bash
./venv/bin/python lab/compare.py \
  --prompt "slow cinematic push-in on coffee mug, golden hour" \
  --models veo3_1 kling3_0 seedance1_5 \
  --duration 4 --quality basic
```

**Behavior**:
1. Quote each model in parallel (or serial if rate-limited).
2. Display total cost across all models.
3. Confirm once.
4. Render all in sequence.
5. Tag with `compare_id` in metadata so gallery groups them.

**Implementation pattern**: copy `lab/batch.py` and adapt — body is fixed, hook is fixed, **model varies**.

**Output**: All renders share `compare_id` field in metadata; `gallery_index.py` already supports the badge style — extend the renderer to group `compare_id` siblings into a side-by-side row instead of stacking.

### Feature 3 — `lab/winners.py` (quantitative pattern surfacer)

**Problem**: After 50 renders, we need to know what works. No competitor has this.

**Spec**:
```bash
./venv/bin/python lab/winners.py
# or
./venv/bin/python lab/winners.py --by hook --min-rating 4
```

**Output** — a markdown table on stdout:
- Average rating by model
- Average rating by hook type (regex-grouped: contains "POV", "Are you still", numeric claim, etc.)
- Cost-per-★4+ render
- Cost-per-★5 render
- Top-10 best-rated renders with their prompts
- Failure clusters (what consistently rates ★1-2)

**Data source**: `gallery/**/render-*.json` files, no DB needed.

**This is the moat.** After 3 weeks of dogfooding, this report tells the user exactly which prompts to ship to UpMax.

### Feature 4 — Replication mode (`lab/replicate.py`)

**Problem**: Nobody has "paste a viral URL, get a prompt that replicates it." This is the original Mode B from the skill.

**Spec**:
```bash
./venv/bin/python lab/replicate.py \
  --reference "https://www.tiktok.com/@user/video/123" \
  --niche "skincare-ugc"
```

**Steps**:
1. Download reference video (yt-dlp; document install path).
2. Extract frames at 3 fps via `ffmpeg`.
3. Build a contact-sheet image (PIL — 4×4 grid of thumbnails).
4. Send contact sheet + audio transcript to Claude Vision API (use `claude-opus-4-7` per project memory model preferences).
5. Get back a structured analysis: hook, body beats, CTA, camera moves.
6. Auto-assemble a Higgsfield prompt that replicates the structure.
7. Show it to the user; user can pipe into `lab/render.py`.

**Implementation note**: Anthropic SDK is already in the repo's `pyproject.toml`. Use vision via the messages API with `image` content blocks. Model: `claude-opus-4-7`.

**Cost**: API tokens for Claude Vision (~$0.05 per analysis) + 11 credits for the replication render. Cheap.

**WARNING**: Don't redistribute downloaded videos — they're someone else's content. Use locally only, delete after analysis.

### Feature 5 — `db/winners.json` (auto-graduation memory)

**Problem**: Compounding learning loop. Every winning prompt becomes a future suggestion.

**Spec**:
- After every session, `lab/learn.py` updates `db/winners.json`:
  ```json
  {
    "patterns": [
      {"hook_type": "POV", "model": "veo3_1", "duration": 4, "avg_rating": 4.3, "n": 7, "example_prompts": ["...", "..."]}
    ],
    "graduation_candidates": [
      {"render_id": "render-007", "rating": 5, "ready_for_high_quality": true, "expected_cost_at_high": 80}
    ]
  }
  ```
- `lab/render.py` reads `db/winners.json` and prints "💡 nearest winning pattern: ..." before quoting.
- `lab/graduate.py` takes a render_id from graduation_candidates and re-runs at `--quality high --duration 8`.

**Data source**: same gallery JSON files. No new dependency.

---

## 7. Recommended execution order

```
1 (genres)   → 1 hour, biggest gap-closer, no risk
2 (compare)  → 1 hour, single most useful experiment
5 (winners)  → 1 hour, starts compounding from render 1
4 (replicate)→ 2-3 hours, killer differentiator, needs Claude Vision
3 (winners.py)→ 30 min, pure analytics over JSON
```

Total ~5-6 hours. Or pick the first 3 (~3 hours) and defer (4)+(5) until 20+ renders exist.

---

## 8. Decisions still open (need user input)

These were unresolved when this handoff was written. Don't guess — ask before committing:

1. **Should we mirror the integrated P0 schemas** (`tenant_higgsfield_quotas`, `tenant_soul_ids`, `higgsfield_render_audit`) **into a local SQLite for the lab**, or stay file-based (current approach)? File-based is simpler and works for solo use; SQLite would let us reuse the same code paths when graduating to UpMax.
2. **Cost ceiling for the lab** — should we add a `db/budget.json` that tracks daily/weekly spend and refuses to render if exceeded? User mentioned cost discipline matters.
3. **Soul ID training in the lab** — same pattern as UpMax (5+ headshots, 10-min worker poll), or punt entirely until the lab graduates? My read: punt. Soul ID training shines when you've already validated which faces work in your niche.
4. **License for the lab itself** — currently no LICENSE file. If the lab is going to be a public repo eventually (it could be — "the missing measurement layer for Higgsfield"), pick MIT now.

---

## 9. Don't-duplicate-this list

If the parallel agent is also working on this, here's what's DONE so they don't redo:

- ✅ `lab/render.py` — single-render with cost gating + gallery save
- ✅ `lab/batch.py` — hook A/B from locked body
- ✅ `lab/gallery_index.py` — HTML gallery with ratings
- ✅ `prompts/hooks/starter-pack.txt` — 8 hook templates
- ✅ `prompts/product-ads/marketing-studio-recipes.md`
- ✅ `prompts/faceless-niches/recipes.md`
- ✅ `notes/learnings.md` template
- ✅ `README.md` — workflow guide
- ✅ Smoke test verified: CLI live, account good, dry-run loop works
- ✅ `archive/` — frozen P0 UpMax integration code, do not edit
- ✅ The full UpMax integration in canonical paths (`src/`, `tests/`, `supabase/migrations/`) — 44 tests passing, agent registered, but migration NOT applied
- ✅ Competitive research — top 3 GitHub repos analyzed (above)
- ✅ Skill: [skills/viral-video-creator/SKILL.md](../../skills/viral-video-creator/SKILL.md)
- ✅ Plans: [docs/plans/p0-higgsfield-video-agent.md](../../docs/plans/p0-higgsfield-video-agent.md), [docs/research/moneyprinter-turbo-teardown.md](../../docs/research/moneyprinter-turbo-teardown.md)

---

## 10. Important conventions

- **All scripts use the venv**: `./venv/bin/python lab/<script>.py`
- **All scripts import from canonical paths**: `from src.services import higgsfield_cli`. They run from repo root.
- **Cost discipline is the prime directive**: every spend path quotes first, confirms, then renders.
- **Rating is manual**: edit `render-NNN.json` after watching, set `"rating": 1-5` and `"notes": "..."`.
- **Test cheaply, graduate winners**: `--quality basic --duration 4` is the default. High quality only after a prompt rates ★4+.
- **Don't push generated MP4s to git**: `gallery/` should be gitignored. (TODO: confirm `.gitignore` covers it.)

---

## 11. Useful CLI references

```bash
# Higgsfield basics
higgsfield account status                       # email, plan, credits
higgsfield model list --video                   # available video models
higgsfield model list --image                   # available image models
higgsfield model get veo3_1                     # exact params for one model
higgsfield generate cost <model> --prompt "..." # quote (free)
higgsfield generate create <model> --prompt "..." --wait
higgsfield soul-id list
higgsfield soul-id create --name X --soul-2 --image x5+
higgsfield marketing-studio {avatars|hooks|products} list

# Lab
./venv/bin/python lab/render.py --help
./venv/bin/python lab/batch.py --help
./venv/bin/python lab/gallery_index.py
open gallery/index.html

# Tests for the integrated UpMax stack (NOT the lab — lab has no tests yet)
./venv/bin/python -m pytest tests/services/test_higgsfield_cli.py tests/services/test_higgsfield_quota_service.py tests/services/test_soul_id_service.py tests/api/test_video_render_schemas.py -q
```

---

## 12. External references

- Higgsfield CLI skill (commands & patterns): `~/.claude/skills/higgsfield/SKILL.md`
- Local Higgsfield CLI binary: `/opt/homebrew/bin/higgsfield`
- MoneyPrinterTurbo (cloned for reference, not used in lab): `~/projects/external/MoneyPrinterTurbo`
- UpMax canonical CLAUDE.md: `~/projects/agency-ai-system/CLAUDE.md`
- UpMax auto-memory: `~/.claude/projects/-Users-sezars-projects-agency-ai-system/memory/`
- Companion skill mirror (runtime): `~/projects/agency-ai-system/skills/viral-video-creator/SKILL.md`
- Original P0 PR plan: `~/projects/agency-ai-system/docs/plans/p0-higgsfield-video-agent.md`

---

## 13. Open background tasks

- **kimi-task pid 58316** — adversarial review of the UpMax integration (race conditions, shell injection, SSRF, tenant isolation, error path symmetry). Status: running when this handoff was written. Check with `~/.claude/scripts/kimi-task.sh result 58316` once finished. Findings would surface real bugs in the integrated code paths under `src/`.
- **Codex sidecar**: gated. `codex-task.sh check` returns silent exit 1. Don't try to dispatch — fall back to Claude solo + Kimi review only.

---

**End of handoff.** Pick up at §6 (5 features) or §8 (open decisions). Everything in §9 is done.
