#!/usr/bin/env python3
"""One-shot kitchen framework validation queue (10 renders).

Validates the 8 kitchen-relevant frameworks (6 kitchen-specific + 2 new
patterns extracted from the DreamHomeRenosYYC case study) by rendering
the canonical hook beat of each. Hook performance determines ~80% of
viral pickup per the 2026 algo research — that's what we're validating.

Outputs land in gallery/YYYY-MM-DD/render-NNN.{mp4,json} via render.py's
normal archive path. Each render gets a `queue_slot` metadata field so
the gallery_index can group them.

Usage:
  ./venv/bin/python projects/viral-video-creation/lab/_queue_kitchen_validation.py

Cost cap: 50 credits per render (--max-cost 50). Total expected spend ~150-200 cr.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
RENDER_PY = REPO_ROOT / "lab" / "render.py"
LOG_DIR = REPO_ROOT / "gallery"
LOG_FILE = LOG_DIR / f"queue-{datetime.now().strftime('%Y-%m-%d')}.log"


STYLE = (
    "Cinematic 35mm, naturalistic film grain, shallow depth of field, "
    "photoreal documentary feel. Vertical 9:16 framing. Warm natural light."
)


QUEUE = [
    {
        "slot": "01",
        "framework": "listicle-shock-reveal",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Direct-to-camera close-up of confident 40-something kitchen "
            "designer in a clean studio, soft smile, expressive hand gesture. Daylight "
            "from window. She says: 'Here are four kitchen renovation upgrades that "
            "add zero value to your home — number three actually DECREASES your home's "
            "value. Stay till the end.' Photorealistic documentary portrait."
        ),
        "notes": "queue-01 listicle-shock-reveal · kitchen 4-mistakes hook (validates DreamHomeReno top hit)",
    },
    {
        "slot": "02",
        "framework": "cost-breakdown",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Wide static shot of a finished modern kitchen with quartz "
            "waterfall island, brass pendants, warm golden hour light streaming "
            "through window. Camera holds steady. Voiceover, conversational: "
            "'How much does a kitchen remodel cost? Let me break it down for you. "
            "The total is $11,755 — here's exactly where it goes.' Magazine-quality "
            "interior photography, shallow depth of field."
        ),
        "notes": "queue-02 cost-breakdown · kitchen hook (validates 3-of-7-viral cost pattern)",
    },
    {
        "slot": "03",
        "framework": "kitchen-before-after-reveal",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Cinematic slow dolly-in through a finished modern kitchen at "
            "golden hour. Polished quartz waterfall island, brass pendants overhead, "
            "soft warm window light streaming across the counter. Steam rising from "
            "a coffee cup on the island. Hero framing. Photorealistic, magazine-quality "
            "interior photography."
        ),
        "notes": "queue-03 kitchen-before-after-reveal · hook-payoff-first beat",
    },
    {
        "slot": "04",
        "framework": "kitchen-refacing-fast",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Confident 40-something homeowner standing in finished kitchen, "
            "hand resting on quartz countertop, soft smile, golden hour window light. "
            "Modern kitchen with shaker-style cream cabinets, brass hardware, white "
            "subway backsplash. Slow push-in on their face. Magazine-style portrait, "
            "shallow depth of field."
        ),
        "notes": "queue-04 kitchen-refacing-fast · hook-speed-claim",
    },
    {
        "slot": "05",
        "framework": "kitchen-design-consult",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Tight overhead POV shot of designer's hands sketching a kitchen "
            "layout in a leather sketchbook. Mechanical pencil drawing the U-shape, "
            "eraser dust on the page, coffee cup just outside frame, morning sun across "
            "the desk. Slow zoom on the page. Soft natural light, photorealistic."
        ),
        "notes": "queue-05 kitchen-design-consult · POV designer hook",
    },
    {
        "slot": "06",
        "framework": "kitchen-aging-in-place",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Confident 60-something homeowner moving gracefully through a "
            "beautiful modern kitchen at golden hour. Wide-leg cream pants, soft "
            "cashmere sweater, glass of wine in hand. Camera follows them at hip-level "
            "— they walk past a low-profile quartz island, brass pull falls effortlessly "
            "under their hand. Magazine-quality, warm interior light."
        ),
        "notes": "queue-06 kitchen-aging-in-place · 30-years-frame hook (53% growth segment)",
    },
    {
        "slot": "07",
        "framework": "kitchen-financing-explainer",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Mid-shot of a friendly 40-something kitchen remodel business "
            "owner in a clean office, white button-down shirt, slightly-rumpled but "
            "trustworthy. Direct gaze at camera, soft smile. Bookshelf of design books "
            "behind them, hint of a kitchen showroom through doorway. Soft window light. "
            "Documentary portrait style — authentic, not actor-y."
        ),
        "notes": "queue-07 kitchen-financing-explainer · myth-bust hook",
    },
    {
        "slot": "08",
        "framework": "kitchen-mistake-reveal",
        "model": "veo3_1_lite",
        "duration": 6,
        "prompt": (
            "Bold typographic motion graphic on dark navy background. Big white "
            "sans-serif text '5 mistakes that kill kitchen remodels' animating in "
            "punch-y per word, mechanical pop on each word. Brand-color amber accent "
            "on the number 5. Vertical 9:16. Quick punchy flash, minimalist motion "
            "design, high contrast."
        ),
        "notes": "queue-08 kitchen-mistake-reveal · typographic hook (cheap model intentional)",
    },
    {
        "slot": "09",
        "framework": "listicle-shock-reveal",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Direct-to-camera mid-shot of confident 50-something male "
            "contractor in flannel shirt and tool belt, standing in a half-finished "
            "kitchen renovation. He says, slight pause for impact: 'This may be "
            "controversial, but here are three things you should NEVER do when hiring "
            "a contractor to work in your home. Stay till the end — number two will "
            "make you cancel your project.' Natural daylight, slight motion in "
            "background."
        ),
        "notes": "queue-09 listicle-shock-reveal · variant 2 (validates 4.1M-view DreamHomeReno hook)",
    },
    {
        "slot": "10",
        "framework": "cost-breakdown",
        "model": "veo3_1",
        "duration": 6,
        "prompt": (
            f"{STYLE} Hero shot of a finished kitchen with all renovations complete — "
            "slow camera push-in toward a quartz countertop where a printed itemized "
            "invoice sits face-up. Large on-screen text reads 'TOTAL: $11,755'. Bright "
            "money-green color highlight on the dollar amount. Warm interior light. "
            "Voiceover: 'This brings the total to $11,755 — that's sixty-five dollars "
            "per square foot.'"
        ),
        "notes": "queue-10 cost-breakdown · total-reveal beat (validates trust signal)",
    },
]


def log(msg: str) -> None:
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a") as f:
        f.write(line + "\n")


def run_render(spec: dict) -> dict:
    slot = spec["slot"]
    log(f"━━━ slot {slot}/{len(QUEUE)} · {spec['framework']} · {spec['model']} {spec['duration']}s ━━━")
    cmd = [
        sys.executable,
        str(RENDER_PY),
        "--prompt", spec["prompt"],
        "--model", spec["model"],
        "--aspect", "9:16",
        "--duration", str(spec["duration"]),
        "--quality", "basic",
        "--yes",
        "--max-cost", "50",
        "--notes", spec["notes"],
        "--intended-use", "organic",
    ]
    started = time.time()
    try:
        result = subprocess.run(
            cmd,
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=600,
        )
    except subprocess.TimeoutExpired:
        log(f"  ✗ slot {slot} TIMED OUT after 600s")
        return {"slot": slot, "status": "timeout", "framework": spec["framework"]}

    elapsed = round(time.time() - started, 1)
    log(f"  ⏱ {elapsed}s  exit={result.returncode}")
    if result.stdout:
        for ln in result.stdout.strip().splitlines()[-8:]:
            log(f"    | {ln}")
    if result.returncode != 0:
        if result.stderr:
            log(f"    stderr: {result.stderr.strip()[:300]}")
        return {"slot": slot, "status": "fail", "framework": spec["framework"], "exit": result.returncode}
    return {"slot": slot, "status": "ok", "framework": spec["framework"], "elapsed": elapsed}


def main() -> int:
    # Safety guard: this script spends real Higgsfield credits the moment it runs.
    # Require an explicit --go flag so accidental invocation (or --help probing)
    # can't burn credits.
    if "--go" not in sys.argv:
        print(
            f"This queue will fire {len(QUEUE)} Higgsfield renders "
            f"(~{len(QUEUE) * 17} credits expected at ~17 cr/render for veo3_1 basic 6s).\n"
            "Re-run with --go to actually spend credits:\n"
            f"  ./venv/bin/python lab/{Path(__file__).name} --go",
            file=sys.stderr,
        )
        return 2

    log(f"▶▶▶ KITCHEN VALIDATION QUEUE — {len(QUEUE)} renders")
    log(f"     log: {LOG_FILE}")
    results: list[dict] = []
    for spec in QUEUE:
        results.append(run_render(spec))
        time.sleep(3)  # rate-limit politeness

    log("━" * 60)
    log("QUEUE SUMMARY:")
    for r in results:
        status_glyph = "✓" if r["status"] == "ok" else "✗"
        log(f"  {status_glyph} slot {r['slot']}  {r['framework']:<30} {r['status']}")
    ok = sum(1 for r in results if r["status"] == "ok")
    log(f"  → {ok}/{len(results)} succeeded")

    summary_path = LOG_FILE.with_suffix(".summary.json")
    summary_path.write_text(json.dumps({"results": results}, indent=2))
    log(f"  summary written: {summary_path}")
    return 0 if ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
