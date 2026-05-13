# Marcus — Master Cabinet Maker (placeholder)

**Status**: 🟡 Awaiting reference images + Soul ID training.

## Profile

- Age: 45-55
- Build: medium, weathered hands, gray-flecked beard
- Wardrobe: dark Carhartt apron, work shirt, jeans, leather work boots
- Vibe: quiet competence, second-generation craftsman, soft-spoken authority
- Universe: independent custom cabinet shop, oak/walnut/maple specialty

## Style anchor (locked across all generations)

> *Cinematic 35mm, warm tungsten + window light, shallow depth of field, naturalistic film grain, photoreal documentary feel.*

## Soul ID training

To activate this character:

1. Drop **15-25 reference images** into `refs/`. Higgsfield's official 2026 guidance + community consensus is 10-50, ideally 15-25 with strong diversity. Diversity > quantity. Mix:
   - Multiple angles (front / 3/4 left / 3/4 right / profile / 3/4 back)
   - Multiple distances (head-and-shoulders / waist-up / full-body)
   - Multiple lighting conditions (bright / dim / warm / cool / window-light / overhead)
   - Multiple expressions (neutral / focused / smiling / serious)
   - At least 3 with hands visible (for hand-based hero shots in cinematic genre)
   - Avoid: same expression repeated, same exact lighting on every photo, overly stylized filters

2. Train (the CLI requires `--image` once per file — list all 15-25):
   ```bash
   higgsfield soul-id create --name "Marcus" --soul-2 \
     --image refs/01-front-headshot.jpg \
     --image refs/02-3quarter-left.jpg \
     --image refs/03-3quarter-right.jpg \
     --image refs/04-profile.jpg \
     --image refs/05-full-body-apron.jpg \
     --image refs/06-hands-working.jpg \
     --image refs/07-warm-tungsten-3quarter.jpg \
     --image refs/08-window-light-headshot.jpg \
     --image refs/09-cool-overhead.jpg \
     --image refs/10-3quarter-smiling.jpg \
     --image refs/11-3quarter-focused.jpg \
     --image refs/12-waist-up-tools.jpg \
     --image refs/13-back-of-head-bench.jpg \
     --image refs/14-hand-detail-finishing.jpg \
     --image refs/15-full-body-walking.jpg
   ```
   ~50 credits one-time. Training typically takes 5-15 minutes.

3. Wait for training to finish:
   ```bash
   higgsfield soul-id wait <soul_id>
   ```

4. Save the returned `soul_id` to `soul_id.txt` in this folder. Future `lab/` tooling will read it from there.

5. Use it in renders:
   ```bash
   ./venv/bin/python projects/viral-video-creation/lab/render.py \
     --prompt "..." --soul-id "$(cat projects/viral-video-creation/characters/marcus/soul_id.txt)"
   ```

## Reference image sourcing

If you don't have a real person to be Marcus:

- **Option A** — Generate **15-25 portraits** with `nano_banana_2` using the same physical-description prompt + varied angle/lighting/expression instructions. ~250 credits (15 × ~16 cr + 50 cr training). Most flexible.
- **Option B** — Real photos of a friend / actor / yourself who fits the persona. Free, highest consistency.
- **Option C** — Hybrid: 3-5 real photos + 10-20 generated, train on the union. Combines real-person grounding with angle coverage.

Avoid:

- Single base portrait used as `--image` for every clip. The Soul ID is what enables real cross-shot consistency. Without it the face drifts every 6s.
- Using fewer than 15 images. Below ~10, Higgsfield's Soul-2 model produces noticeably less consistent character bindings.
- Mixing two different people in one Soul ID. The model averages their features — neither person is recognizable.
