# Post-Production Polish — Invisible-Cut Framework

Codified from the dragon-story v1→v5 iteration (2026-05-09). What turned a
raw AI montage into a cinematic short was not better prompts or a better
model — it was a **post-production polish pass** with four layered fixes
applied to the already-rendered montage.

Tool: [`lab/polish.py`](../lab/polish.py)
Companion: [`docs/cinematic-anti-patterns.md`](cinematic-anti-patterns.md)

## When to run

Always, between `lab/montage.py` and `lab/score.py`:

```
beats →  montage.py  →  POLISH  →  score.py  →  disclose.py
                       (this doc)
```

Skipping polish is the difference between "AI montage" and "cinematic
short". The whole pass takes ~30s on a 20-second story.

## The four layers

Each layer fixes a class of failure that AI-generated montage produces by
default. Layers are independent — apply only the ones you need, but for a
hero output apply all four.

| Layer | What | Fixes |
|---|---|---|
| L1 | Pose-match boundary trim | "Lag" / freeze at cuts where AI generators duplicate pose across the boundary |
| L2 | Invisible-cut whoosh (J-cut) | Audible cut click, viewer's eye catching the visual cut |
| L3 | Loudness normalization to -14 LUFS | Quiet playback on TikTok feed, ad-rejection from over-compression |
| L4 | Motion-bridged cut | Hard cuts feeling flat between two static close-ups |

---

## L1 — Pose-Match Boundary Trim

### The problem

AI video generators (Kling, Veo, Seedance) often render the same pose at
the **end of beat N** and the **start of beat N+1**, especially when:

* The user uses `--start-image` from the previous beat's last frame
  (chained end-frame mode).
* The action prompted at the end of beat N (e.g. "kid picks up the egg")
  was already executed by the model, and beat N+1's prompt is a
  continuation of the same hold pose.

The result: viewers perceive a **0.5-2.0 second freeze** at the cut. We
diagnosed this in dragon-story-final.mp4 v3 — the kid was already holding
the egg upright at the end of beat 1, and beat 2 started with the same
upright hold for ~1.5s before the crack-open action started.

### The detection workflow

```bash
# 1. Identify all hard-cut boundaries in your montage
ffprobe -v error -show_entries format=duration story.mp4

# Each beat is at multiples of beat-duration. e.g. 4 × 5.04s beats:
# Cut 1 at 5.04, cut 2 at 10.08, cut 3 at 15.12

# 2. Extract frames around each suspect boundary
mkdir /tmp/diag
for t in 4.5 4.9 5.04 5.5 6.0 6.5 7.0; do
  ffmpeg -ss $t -i story.mp4 -frames:v 1 /tmp/diag/t_${t}.jpg
done

# 3. Open all 7 frames. Look for ~1+ second of near-duplicate pose
#    across the boundary. That's the lag.
```

### The fix

Drop the duplicated frames with a hard cut + 50ms acrossfade (inaudible
click prevention). Pose-matched on both sides.

```bash
./venv/bin/python lab/polish.py \
  --input story.mp4 \
  --output story-polished.mp4 \
  --trim-lag 5.04:1.5
```

`5.04:1.5` means "starting at t=5.04s, drop 1.5 seconds". Repeatable.

### Tuning

* **Trim duration** = length of the static segment. Most cases: 1-2s.
  Beyond 2s usually means a beat re-render is the better fix.
* **Trim start** = the post-cut timestamp where the duplicate hold begins.
  Usually equal to the cut timestamp itself.
* **Pose verification** = check the frame at `trim_start - 1f` matches the
  frame at `trim_start + trim_duration + 1f`. If they match, the cut will
  be invisible. If not, you're cutting on motion mismatch — pick a
  different trim window.

---

## L2 — Invisible-Cut Whoosh (J-cut)

### The problem

Hard cuts on visually still scenes feel abrupt because the brain notices
the *change* before it understands the new content. In film this is fixed
with a J-cut: audio of the next scene starts ~200ms before the visual cut,
priming the ear so the cut becomes invisible.

For AI montage with already-baked single-mix audio, splitting per-beat
audio is impractical. The functional equivalent is a **soft whoosh** at
each cut — a 250-450ms filtered brown-noise burst that rises into the cut
and decays after. The whoosh anchors attention forward (J-cut function)
and masks any micro-mismatch (transition-effect function), all in 200ms.

### The whoosh recipe (ffmpeg-synth, no API key)

```bash
ffmpeg -y -f lavfi -t 0.45 \
  -i "anoisesrc=color=brown:sample_rate=48000:amplitude=0.7" \
  -af "highpass=f=250,lowpass=f=2800,\
       afade=t=in:d=0.10:curve=qsin,\
       afade=t=out:st=0.25:d=0.20:curve=esin,\
       volume=2dB" \
  sfx/transitions/whoosh.wav
```

Why these knobs:

* **Brown noise** — naturally rolled-off highs, easier on the ear than
  white/pink noise.
* **Highpass 250 Hz** — clears the low rumble that fights with music bass.
* **Lowpass 2800 Hz** — softens the hiss; the whoosh sits in the
  presence band where speech also lives, but we duck under speech later.
* **Quarter-sine attack / half-sine release** — feels like a *swell*, not
  a click. Critical for the J-cut illusion.
* **+2 dB volume** — pre-bake a hot signal so we have headroom to mix
  *under* the main audio at -10 dB.

### Placement

Each whoosh is centered with **0.30s lead** before the cut. The whoosh
*starts* before the cut, *peaks* at the cut, and *decays* into the
post-cut audio. The 0.30s lead is what produces the J-cut feel.

```bash
./venv/bin/python lab/polish.py \
  --input story.mp4 \
  --output story-polished.mp4 \
  --cuts 5.04,8.58,13.62 \
  --whoosh-lead 0.30 \
  --whoosh-volume -10
```

### Tuning

* `--whoosh-volume`: default -10 dB. Lower (-12 to -14) for quiet
  ambient stories. Higher (-7 to -8) for action/punch-in cuts.
* `--whoosh-lead`: default 0.30s. Increase to 0.40-0.50s if your story
  is slow-paced (gives more anticipation runway). Decrease to 0.15-0.20s
  if your story is fast-cut and the lead time bleeds across nearby cuts.
* `--whoosh-duration`: default 0.45s. Don't go below 0.25s (too click-y)
  or above 0.60s (starts feeling like a transition effect).

### Anti-pattern: visible xfade dissolves

Do **not** use video xfade dissolves between beats for short-form. They
slow the eye, break TikTok pacing, and read amateur. The whoosh is the
right tool — it does the J-cut work without any visible video transition.

---

## L3 — Loudness Normalization

### The problem

* TikTok 2026 plays back at -14 LUFS.
* Reels normalizes to -14 LUFS.
* YouTube Shorts plays back at -14 LUFS.
* Raw AI montages typically ship at -8 to -22 LUFS (high variance).

If your story is too loud, the platform compresses it (audio quality drop)
or rejects the ad. If too quiet, viewers in the feed scroll past because
they think it's broken.

### The fix

```bash
./venv/bin/python lab/polish.py \
  --input story.mp4 --output story-polished.mp4 \
  --loudnorm-i -14 --loudnorm-tp -1.5 --loudnorm-lra 11
```

These are the defaults. Override only when you have a specific reason
(e.g. dialogue-only podcast video → `--loudnorm-i -16` for more headroom).

### What it actually does

* `I=-14` — integrated loudness target (whole-track average).
* `TP=-1.5` — true-peak ceiling (clipping prevention).
* `LRA=11` — loudness range (dynamic range, dB units). 11 is "normal
  pop track". Lower (7-9) for podcasts. Higher (14-16) for cinematic
  scores.

### Single-pass note

`loudnorm` runs in single-pass mode by default. For broadcast-grade
two-pass loudness measurement, run `ffmpeg -af loudnorm=...:print_format=json`
first to extract measured values, then a second pass with those values
fed back. Single-pass is sufficient for short-form social.

---

## L4 — Motion-Bridged Cut

### The problem

Even after L1 (pose-matched trim) and L2 (J-cut whoosh), a hard cut
between two **static close-ups** can still feel flat. The fix is to add a
motion vector across the cut: a push-in zoom on the lead, settling on the
trail. The eye reads the cut as a continuous camera lunge through the
boundary, not a jump.

This is what cinematic editors do with the "smash cut zoom" — but applied
in post-production, not at render time.

### When to use it

* Both sides of the cut are **static framings** (no camera motion already).
* The cut is a **revelation moment** (kid-finds-egg, dragon-emerges, etc.).
* The lead+trail combined is **at most 1.0s** — beyond that, it stops
  feeling like a cut and starts feeling like a Ken Burns pan.

### When NOT to use it

* Either side has its own camera motion (push-in, dolly, whip-pan). Stack
  effects look like After Effects vomit.
* The cut is meant to be jarring (action-to-aftermath, comedy beat-drop).
* The story has 4+ cuts in 15s. Bridges on every cut start fatiguing.

### The fix

```bash
./venv/bin/python lab/polish.py \
  --input story.mp4 --output story-polished.mp4 \
  --motion-bridge 5.04:0.5:0.5:1.10
```

Spec format: `CUT_AT:LEAD:TRAIL:ZOOM`

* `CUT_AT=5.04` — cut timestamp in seconds.
* `LEAD=0.5` — push-in ramps over 0.5s before the cut. Scale goes 1.00 → ZOOM.
* `TRAIL=0.5` — settle ramps over 0.5s after the cut. Scale goes ZOOM → 1.00.
* `ZOOM=1.10` — peak zoom factor at the cut moment. 1.08-1.15 is the
  sweet spot. Above 1.20, viewers see the zoom and the illusion breaks.

### Tuning

* **Asymmetric bridges** (`0.6:0.3:1.10`) — slower lead, faster settle.
  Use when the post-cut content is fast-paced (e.g. action follows).
* **Inverse bridges** (zoom < 1.0) — pull-back from a tight close-up.
  Rare but powerful for "now we see the bigger picture" moments.
* **Multiple bridges** — add `--motion-bridge` per cut. Don't overlap
  windows (the polish tool will reject overlapping bridges).

### Combining with L1

Trim and motion-bridge in one pass is currently unsupported. Run polish
twice:

```bash
# Pass 1: trim
./venv/bin/python lab/polish.py \
  --input rough.mp4 --output trimmed.mp4 \
  --trim-lag 5.04:1.5 \
  --cuts 5.04,8.58,13.62

# Pass 2: motion-bridge on trimmed result
./venv/bin/python lab/polish.py \
  --input trimmed.mp4 --output polished.mp4 \
  --motion-bridge 5.04:0.5:0.5:1.10
```

---

## Verification checklist

After polish, before declaring "done":

1. **Open the result in a player.** Watch end-to-end at 1.0x. Then 0.5x.
   Anything that catches the eye on the slow pass is a problem.
2. **Probe duration drift.** `polish.py` reports it; > 0.2s drift means
   something went wrong.
3. **Probe profile/level.** Should be `h264 High level 4.0`. Wrong values
   here will kick you back to a montage problem (filter graph or input
   spec mismatch).
4. **Check loudness.** `ffmpeg -i out.mp4 -af loudnorm=print_format=json -f null -`
   should report `input_i ≈ -14`.
5. **Headphone check.** Listen for whoosh placement. Each whoosh should
   feel anticipatory, not punctuative. If it fires *after* the cut
   instead of *into* it, your `--whoosh-lead` is too low.

## Credit savings

The dragon-story v3 → v5 polish chain cost **0 credits**. Every previous
attempt to "fix the lag" by re-rendering beats cost ~100-150 credits and
didn't fully solve the problem (because the lag is a montage-level
artifact, not a render-level artifact). Polish first, re-render only if
polish can't reach acceptable quality.

## Anti-pattern callouts

These are documented in [`cinematic-anti-patterns.md`](cinematic-anti-patterns.md)
with full diagnostics:

* **P1** — Boundary duplication lag (L1 fixes)
* **P2** — Visible xfade transitions (avoid; L2 is the right alternative)
* **P3** — Audio loudness cliff between beats (L3 fixes)
* **P4** — Ear-eye desync at cuts (L2 fixes via J-cut)
* **P5** — Hard cut feels flat between static close-ups (L4 fixes)

## Future layers (not yet implemented)

* **L5 — Color continuity LUT match** — sample dominant color of last
  frame of beat N and first frame of beat N+1; apply a 1-frame LUT to
  N+1 to match. Prevents "render reset" feel.
* **L6 — Subtle film grain** — adds 0.5-1% grain over the whole story.
  Hides AI generation seams, gives a unified texture. Best for hero
  outputs.
* **L7 — Speed ramp on action beats** — 1.0x → 1.4x → 1.0x ramp on
  action-revelation beats (egg cracks, dragon emerges). Cinematic
  "force pulse" effect.

## Real example: dragon-story (2026-05-09)

| Version | Changes | Duration | Notes |
|---|---|---|---|
| v1 | Raw montage | 20.17s | Profile mismatch B1 — froze at beat 2 |
| v2 | Re-encoded normalize | 20.17s | Plays through, but lag at egg-pickup |
| v3 | + L1 trim 5.04:1.5 | 18.67s | Hard cut, lag gone, but flat |
| v4 | + L2 whoosh + L3 loudnorm | 18.67s | Cuts feel "polished", -14 LUFS |
| v5 | + L4 motion-bridge 5.04 | 18.67s | Cinematic flow through the egg-find moment |

v1 → v5 transformation cost: **0 additional credits, ~10 minutes wall-clock**.
