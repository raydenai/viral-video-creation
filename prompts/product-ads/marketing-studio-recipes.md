# Marketing Studio recipes (`marketing_studio_video`)

Higgsfield's `marketing_studio_video` model bakes audio + captions in. It's
the **fastest path** from "client product" → "TikTok ad" because you skip
TTS, captions, and compositing entirely.

Ingredients you can reference (pre-built, fetch with `higgsfield marketing-studio {avatars|hooks|products} list`):

- `--avatars <id>` — pre-trained on-camera people
- `--hook_id <id>` — proven hook structures
- `--product_ids <id>` — products you've registered

## Recipe 1 — UGC product review
```bash
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --model marketing_studio_video \
  --aspect 9:16 \
  --duration 15 \
  --quality basic \
  --prompt "casual UGC review of the product, kitchen setting, hands-on demonstration with natural reactions"
```

Pair with `--soul-id` once you've trained your founder/creator.

## Recipe 2 — Before/after transformation
```
"split-screen: left side shows frustrated user with old method, right side shows same user happy with the product, smooth transition at midpoint"
```

## Recipe 3 — Pattern-interrupt opener
```
"creator stares directly at camera holding product, mouths 'wait' for first 1.5 seconds, then snaps into demonstrating the product with energetic movements"
```

## Recipe 4 — Skit / reaction
```
"two-character skit: skeptic on left tries the OLD way and fails; same person on right uses [PRODUCT] and immediately succeeds. Comedic timing."
```

## Tips

- **Always run `marketing-studio {avatars|hooks|products} list` first** — using a pre-registered hook ID is cheaper than describing the structure in prose.
- **Duration 15** is the sweet spot for paid ads; 8 for organic Reels; 30+ for YouTube Shorts narrative.
- For batch testing, drop hook variations into a hooks file and feed [`lab/batch.py`](../../lab/batch.py).
