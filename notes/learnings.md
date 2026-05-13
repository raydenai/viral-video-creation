# Lab Learnings

> Fill this in after each session. The pattern you can't articulate is the pattern you can't ship.

## Format

```markdown
## YYYY-MM-DD — N renders, X credits

### Session goal
What you were testing.

### Winners (★4-5)
- render-NNN — why it worked, what to keep
- render-NNN — why it worked

### Losers (★1-2)
- render-NNN — what failed, hypothesis why

### Patterns observed
- Hook strategy that consistently lands
- Visual style that reads as "AI" (avoid)
- Aspect / duration sweet spots for this niche

### Cost notes
- Veo 3.1 basic 4s ≈ ___ credits
- veo3_1_lite ≈ ___ credits
- Marketing Studio ≈ ___ credits

### Next session
- What to test
- What to lock as a "settled" prompt template
```

---

## (Fill in below as you go)

## 2026-05-09 — 6 renders, 115.5 credits

### Session goal
Prove end-to-end viral story pipeline (Higgsfield → ffmpeg concat → captions) with a 5-beat transformation framework. Validate that scene-driven (no character) story still reads as a coherent narrative.

### Renders ported from earlier dogfooding
- `render-006` — first-ever standalone 6s vertical (cabinet maker, hand-finishing oak). Cost endpoint quoted 16.5, billed 33 (2x). **Possible first-run quirk** — see calibration note.
- `render-001..005` — cabinet-transformation 5-shot story batch (`batch_id=cabinet-tx`). Quoted 16.5/shot, billed 16.5/shot (1x exact). Total 82.5.
- `story-001-cabinet-transformation.mp4` — stitched 30s vertical with burned captions, no audio, no music yet. **First proof the story-pipeline works.**

### Cost calibration
- Veo 3.1 9:16 6s basic: cost endpoint billing **inconsistent**. Single shot 2x. 5-shot batch 1x. Treat quoted as **lower bound**, verify via `higgsfield account status` after each run.
- Per-shot baseline: ~16.5 credits at 1x.
- 5-beat 30s story baseline: ~83 credits.

### Patterns observed (early — needs more renders)
- Style anchor at top of every prompt (`Cinematic 35mm, naturalistic film grain, shallow depth of field, photoreal documentary feel. Vertical 9:16 framing.`) reads consistently across all 5 cabinet shots — **lock this as default style header for transformation/hook frameworks**.
- Color-palette transition (cold blue → warm amber → tungsten → golden hour) carried emotional arc without character continuity. Scene-driven storytelling viable for v1.
- Hard cuts between shots hide micro-drift better than dissolves (per research-agent finding; matches pilot result).

### Open questions for next session
- Does Veo 3.1 vs Kling 3.0 produce noticeably different aesthetics for the same beat? (`compare.py` will answer.)
- Does Soul ID + `soul_cast` model raise quality enough to justify the +50 credit training cost?
- Hook framework variants A/B'd via `batch.py` — which hook patterns retain attention past 1.5s on a muted feed?

### Frameworks now available
3 reusable 5-beat scaffolds at `frameworks/`:
- `transformation.yaml` — before→catalyst→struggle→breakthrough→after (used for cabinet pilot)
- `hook-story.yaml` — hook→setup→tension→turn→payoff (TikTok-native)
- `monologue.yaml` — opener→detail→face→detail→closer (easiest character consistency)

### Note on gallery
`gallery_index.py` doesn't yet show story-NNN.json files (only render-NNN.json). Story-level metadata is captured but not surfaced in the index. Low priority — pick this up if/when stories become the primary unit.
