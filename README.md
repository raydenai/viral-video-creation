# Viral Video Lab

**Social-media content generation tool.** A CLI workbench around the Higgsfield video API for producing viral short-form video (hooks, transformation reels, product ads, faceless niches). Owned by the social-media team; runs locally; outputs land in `gallery/` ready to publish or hand to editing.

> **Path to scale**: prompts proven here graduate into the UpMax agent platform (`~/projects/agency-ai-system/`) for tenant-facing automation. Until a pattern is rated ★★★★+ in this lab, it's not ready to ship via the agent.
>
> **Standalone since 2026-05-13.** Previously lived at `agency-ai-system/projects/viral-video-creation/`. The companion skill at [skills/viral-video-creator/SKILL.md](skills/viral-video-creator/SKILL.md) is mirrored to `agency-ai-system/skills/viral-video-creator/` for runtime agent use — keep the two in sync when you update either copy.

## Setup (new collaborator, first time)

```bash
git clone <repo-url> viral-video-creation
cd viral-video-creation

# 1. Python venv + deps
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

# 2. Higgsfield CLI (the workhorse — separate install)
#    macOS: brew install higgsfield  (or follow https://higgsfield.ai/cli)
#    Then log in with your own account so credits come off your balance:
higgsfield auth login
higgsfield account status   # should print: email — plan — credit balance

# 3. Anthropic API key (used by score.py / learn.py for pattern surfacing)
export ANTHROPIC_API_KEY=sk-...   # add to your shell profile
```

After setup, jump to "The six commands you'll actually use" below.

---

## Why this exists

The Higgsfield CLI (logged in as `upmaxsocial@gmail.com`, creator plan, ~4,285 credits) is wired up but unproven for our content style. Before exposing it to clients via the agency platform, we need to know:

- Which models actually produce viral-worthy output? (Veo 3.1 vs Kling vs Seedance)
- Which hook patterns consistently rate ★★★★+?
- What's the cost-per-banger ratio?
- What prompts are "AI slop" and what feels organic?

Generate ~50 cheap drafts. Rate them. Find the patterns. Then we ship.

## Layout

```text
viral-video-creation/                   ← repo root (standalone)
├── lab/                                ← daily workbench (CLI scripts)
│   ├── render.py                       single render: cost → confirm → spend → archive
│   ├── batch.py                        hook A/B variants from a locked body
│   ├── compare.py                      cross-model A/B (Veo / Kling / Seedance in parallel)
│   ├── learn.py                        pattern surfacer + winners DB writer
│   └── gallery_index.py                regenerate gallery/index.html
├── frameworks/                         5-beat story scaffolds (YAML)
│   ├── transformation.yaml             before → catalyst → struggle → breakthrough → after
│   ├── hook-story.yaml                 hook → setup → tension → turn → payoff (TikTok-native)
│   └── monologue.yaml                  opener → detail → face → detail → closer (easy character)
├── prompts/                            prompt library (grows over time)
│   ├── genres/                         genre-specific reusable templates
│   │   ├── _TEMPLATE.md                skeleton for new genre files
│   │   ├── _references/                cloned upstream repos (gitignored, read-only inspiration)
│   │   ├── README.md                   why our own genres + how to add one
│   │   ├── cinematic.md                style anchor + 8 hooks + 3 proven examples
│   │   ├── hook-scroll-stopper.md      5 hook archetypes + visual descriptions
│   │   └── product-ad.md               hero / lifestyle / process-reveal patterns
│   ├── hooks/starter-pack.txt          feed to lab/batch.py
│   ├── product-ads/marketing-studio-recipes.md
│   └── faceless-niches/recipes.md
├── characters/                         Soul ID character profiles
│   └── marcus/CHARACTER.md             cabinet-maker placeholder (training instructions)
├── stories/                            production folders for multi-shot stories
│   └── 2026-05-09-cabinet-transformation/  shotlist.yaml + captions.json (pilot)
├── scripts/sync-genre-references.sh    clone upstream genre repos to _references/ (read-only)
├── gallery/                            every output, dated
│   ├── YYYY-MM-DD/render-NNN.mp4
│   ├── YYYY-MM-DD/render-NNN.json      (rating field — fill in after watching)
│   ├── YYYY-MM-DD/story-NNN-*.mp4      (stitched multi-shot stories)
│   └── index.html                      (regenerate via gallery_index.py)
├── db/winners.json                     learn.py output — patterns + graduation candidates
├── notes/learnings.md                  what's working, what's not
└── archive/                            UpMax integration code (DO NOT USE — for reference only)
```

## First-time setup

```bash
# Verify the CLI is reachable + you're logged in (no credits spent)
higgsfield account status

# That should print your email + plan + credit balance.
# If it errors, run: higgsfield auth login
```

## The six commands you'll actually use

All commands assume your working directory is the repo root (`~/projects/viral-video-creation/`). Use the Python from this repo's venv (`./venv/bin/python`) once you've created one.

```bash
# 1. Single render (cheap default: basic / 4s)
./venv/bin/python lab/render.py \
  --prompt "slow cinematic push-in on a coffee mug, soft window light"

# 2. Quote only — no spending
./venv/bin/python lab/render.py \
  --prompt "..." --dry-run

# 3. Hook A/B batch from a file of hooks (locked body, varying openers)
./venv/bin/python lab/batch.py \
  --body "creator stares into camera, no cuts, hands product to viewer" \
  --hooks-file prompts/hooks/starter-pack.txt

# 4. Cross-model A/B — same prompt, multiple models in parallel (THE most useful experiment)
./venv/bin/python lab/compare.py \
  --prompt "Cinematic 35mm, weathered hands working oak with hand plane, warm tungsten light" \
  --duration 4

# 5. Surface winners + write db/winners.json — run after each rating session
./venv/bin/python lab/learn.py
./venv/bin/python lab/learn.py --report-out notes/winners-report.md

# 6. Refresh the visual gallery
./venv/bin/python lab/gallery_index.py
open gallery/index.html
```

## Workflow loop (do this every session)

1. **Pick one question to test.** Example: "Does `kling3_0` hook better than `veo3_1` for finance content?"
2. **Run an experiment.**
   - Same prompt, different models? → `lab/compare.py`
   - Same body, different hooks? → `lab/batch.py`
   - One-off render? → `lab/render.py`
3. **Open the gallery.** Watch every take on a real phone screen (mute the audio — that's the muted-feed test).
4. **Rate each render.** Edit `render-NNN.json` and set `"rating": 4`, fill in `"notes"`. Optionally tag `"hook_archetype"` (one of the 5 from `prompts/genres/hook-scroll-stopper.md`).
5. **Refresh the dashboard.** `lab/gallery_index.py`
6. **Surface patterns.** `lab/learn.py` — writes `db/winners.json` and prints the by-model / by-hook / graduation tables. Becomes useful past ~10 rated renders, decisive past ~30.
7. **Update `notes/learnings.md`** — what won, what flopped, what to test next session.

## Cost discipline (this is your moat)

| Setting | Cost cohort |
| --- | --- |
| `--quality basic --duration 4` | cheap drafts (default) |
| `--quality basic --duration 8` | 2x cost, real-feeling |
| `--quality high --duration 8` | 4-5x cost — only after a prompt has proven itself in cheap drafts |
| `--model veo3_1_lite` or `seedance1_5` | cheaper batch testing |

You have ~4,285 credits. At ~30 cr per cheap draft you can do ~140 drafts. At ~120 cr per high-quality run you can do ~35. Run cheap until you know what wins.

## When to graduate to UpMax

You're done with the lab and ready to integrate when:

- You have ≥10 prompts rated ★★★★+ that work consistently
- You can articulate a 3-5 line "what makes a prompt land" doc in [notes/learnings.md](notes/learnings.md)
- You know which model + duration + quality combo is your default
- You've identified at least one Soul ID candidate (founder face) worth training

At that point: re-enable the UpMax integration via [archive/](archive/) (or pull it back to the live source paths and apply the migration). Your validated prompts become the agent's tool descriptions and the skill's "S-Tier tactics" section.

## Anti-goals (out of scope for this lab)

- Multi-tenant / agency features
- Web UI (use the CLI)
- Scheduled posting (out of scope)
- Frontend at all (this is a terminal tool, on purpose)

## Reference

- Higgsfield CLI skill (commands & patterns): `~/.claude/skills/higgsfield/SKILL.md`
- Skill that defines the agent's prompt-time guidance: [skills/viral-video-creator/SKILL.md](skills/viral-video-creator/SKILL.md) — mirrored to `agency-ai-system/skills/viral-video-creator/` for runtime use
- Original P0 PR plan (deferred for now): `~/projects/agency-ai-system/docs/plans/p0-higgsfield-video-agent.md`
