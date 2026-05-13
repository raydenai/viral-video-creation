#!/usr/bin/env python3
"""Pattern surfacer over rated renders — the moat builder.

Reads every ``render-*.json`` in the gallery, extracts what scored ★4+, and
surfaces the dimensions where winners cluster (model, duration, quality, hook
archetype, batch context). Emits:

  * A human-readable Markdown report to stdout (or ``--report-out PATH``).
  * A machine-readable winners DB at ``db/winners.json`` (used by future
    revisions of ``render.py`` / ``batch.py`` to suggest defaults from history).
  * A list of "graduation candidates" — individual prompts that earned ★4+
    at ``--quality basic`` and are worth re-rendering at ``--quality high``.

Why this matters: every other Higgsfield repo on GitHub ships a prompt cookbook
and stops there. We measure outcomes per render, then this script feeds the
data back into our defaults. After ~30 rated renders the suggestions become
empirically grounded — that's the compounding loop nobody else has.

Usage::

  ./venv/bin/python projects/viral-video-creation/lab/learn.py
  ./venv/bin/python projects/viral-video-creation/lab/learn.py --min-rating 4
  ./venv/bin/python projects/viral-video-creation/lab/learn.py --report-out notes/winners-report.md

The script is idempotent — run it after every rating session. ``db/winners.json``
is overwritten each run; commit it to git so the team can see the trend over
time.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LAB_ROOT = Path(__file__).resolve().parent.parent
GALLERY = LAB_ROOT / "gallery"
DB_DIR = LAB_ROOT / "db"
WINNERS_JSON = DB_DIR / "winners.json"

WINNER_THRESHOLD_DEFAULT = 4  # ★4+
GRADUATION_THRESHOLD = 4  # re-render at high quality once a basic-quality prompt hits this


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------


def _load_renders() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for meta in sorted(GALLERY.rglob("render-*.json")):
        try:
            data = json.loads(meta.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        data["_meta_path"] = str(meta.relative_to(GALLERY.parent))
        rows.append(data)
    return rows


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------


@dataclass
class GroupStats:
    label: str
    count: int = 0
    rated_count: int = 0
    rating_sum: int = 0
    winners: int = 0  # rating >= WINNER_THRESHOLD
    cost_sum: float = 0.0
    winner_cost_sum: float = 0.0
    examples: list[str] = field(default_factory=list)  # render_ids of winners

    @property
    def avg_rating(self) -> float:
        return self.rating_sum / self.rated_count if self.rated_count else 0.0

    @property
    def win_rate(self) -> float:
        return self.winners / self.rated_count if self.rated_count else 0.0

    @property
    def cost_per_winner(self) -> float | None:
        return self.cost_sum / self.winners if self.winners else None


def _bucket(value: Any, *, fallback: str = "unknown") -> str:
    if value is None or value == "":
        return fallback
    return str(value)


def _hook_archetype(row: dict[str, Any]) -> str:
    """Heuristic classification of a hook archetype.

    Two taxonomies exist (see ``prompts/hooks/archetype-bank.md``):

    - **Psychological** (evidence-based 2026 set): ``pattern-interrupt``,
      ``curiosity-gap``, ``loss-aversion``, ``contrast``, ``social-proof``.
      These describe what the brain does. **Set explicitly via the
      ``hook_archetype`` field in render JSON during rating** — the heuristic
      cannot reliably infer these from a prompt.
    - **Visual** (cinematography set): ``visual-surprise``, ``pov-curiosity``,
      ``pattern-interrupt``, ``stakes``, ``reveal``. These describe what's on
      screen. The heuristic below maps to these as a fallback.

    Resolution order: explicit ``hook_archetype`` field > visual heuristic >
    "untagged". Once you start tagging psychological archetypes explicitly, the
    visual heuristic stops contaminating the bucket.
    """
    explicit = row.get("hook_archetype")
    if explicit:
        return str(explicit)
    hook = (row.get("hook") or row.get("prompt") or "").lower()
    if not hook:
        return "untagged"
    # Crude pattern matching — refine as you classify more renders by hand.
    # Ordering matters here: more specific archetypes win over general ones.
    # Keywords are deduped across buckets — a token can only label one archetype.
    if "pov" in hook or "first-person" in hook:
        return "pov-curiosity"
    if any(t in hook for t in ("falling", "about to", "mid-air", "cracking", "tense")):
        return "stakes"
    if any(t in hook for t in ("locked", "static", "negative space", "dead-center", "rule of thirds")):
        return "pattern-interrupt"
    if any(t in hook for t in ("silhouette", "back of", "back-of", "contour", "obscured")):
        return "reveal"
    if any(t in hook for t in ("impossible", "frozen", "perfectly stacked", "violently growing", "ember")):
        return "visual-surprise"
    return "untagged"


def _aggregate(rows: list[dict[str, Any]], dimension: str, bucket_fn=lambda r, d: _bucket(r.get(d))) -> dict[str, GroupStats]:
    groups: dict[str, GroupStats] = defaultdict(lambda: GroupStats(label=""))
    for row in rows:
        key = bucket_fn(row, dimension)
        g = groups[key]
        g.label = key
        g.count += 1
        cost = float(row.get("credits_charged") or 0)
        g.cost_sum += cost
        rating = row.get("rating")
        if isinstance(rating, (int, float)) and rating > 0:
            g.rated_count += 1
            g.rating_sum += int(rating)
            if rating >= WINNER_THRESHOLD_DEFAULT:
                g.winners += 1
                g.winner_cost_sum += cost
                g.examples.append(row.get("render_id", "?"))
    return groups


# ---------------------------------------------------------------------------
# Report rendering
# ---------------------------------------------------------------------------


def _fmt_table(rows: list[GroupStats], *, min_count: int = 1) -> str:
    rows = [r for r in rows if r.count >= min_count]
    if not rows:
        return "_(no data yet — rate some renders first)_"
    rows.sort(key=lambda g: (-g.win_rate, -g.avg_rating, -g.count))
    lines = [
        "| value | renders | rated | avg ★ | win % (★≥4) | cost/winner |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for g in rows:
        cpw = f"{g.cost_per_winner:.0f} cr" if g.cost_per_winner else "—"
        win_pct = f"{g.win_rate * 100:.0f}%" if g.rated_count else "—"
        avg = f"{g.avg_rating:.2f}" if g.rated_count else "—"
        lines.append(
            f"| {g.label} | {g.count} | {g.rated_count} | {avg} | {win_pct} | {cpw} |"
        )
    return "\n".join(lines)


def _graduation_candidates(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Renders that earned ★4+ at quality=basic — worth re-rendering at high."""
    out: list[dict[str, Any]] = []
    for r in rows:
        rating = r.get("rating")
        if not isinstance(rating, (int, float)):
            continue
        if rating < GRADUATION_THRESHOLD:
            continue
        if r.get("quality") != "basic":
            continue
        out.append(
            {
                "render_id": r.get("render_id"),
                "rating": int(rating),
                "model": r.get("model"),
                "prompt": r.get("prompt"),
                "duration": r.get("duration"),
                "credits_basic": r.get("credits_charged"),
                "compare_id": r.get("compare_id"),
                "batch_id": r.get("batch_id"),
                "story_id": r.get("story_id"),
                "notes": r.get("notes"),
                "meta_path": r.get("_meta_path"),
            }
        )
    out.sort(key=lambda d: -d["rating"])
    return out


def _winning_compares(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """For each ``compare_id`` group, pick the highest-rated member.

    Surfaces the empirical "which model wins for THIS prompt archetype" answer.
    """
    by_compare: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        cid = r.get("compare_id")
        if not cid:
            continue
        by_compare[cid].append(r)

    out: list[dict[str, Any]] = []
    for cid, members in by_compare.items():
        rated = [m for m in members if isinstance(m.get("rating"), (int, float))]
        if len(rated) < 2:
            continue  # need at least 2 members rated to call a winner
        winner = max(rated, key=lambda m: m["rating"])
        out.append(
            {
                "compare_id": cid,
                "winner_model": winner.get("model"),
                "winner_rating": int(winner["rating"]),
                "members": [
                    {
                        "model": m.get("model"),
                        "rating": int(m["rating"]) if isinstance(m.get("rating"), (int, float)) else None,
                    }
                    for m in members
                ],
                "prompt": winner.get("prompt", "")[:160],
            }
        )
    return out


def _model_head_to_head(compares: list[dict[str, Any]]) -> Counter:
    """Across all rated comparisons, how often does each model win?"""
    wins: Counter = Counter()
    for c in compares:
        wins[c["winner_model"]] += 1
    return wins


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def _thumbstop_quintile(value: Any) -> str:
    """Bucket self_thumbstop into target-aware quintiles. ≥0.30 is the algo target."""
    if not isinstance(value, (int, float)):
        return "unscored"
    v = float(value)
    if v >= 0.45:
        return "★★★★★ thumbstop ≥45% (well above target)"
    if v >= 0.30:
        return "★★★★ thumbstop 30-45% (at/above target)"
    if v >= 0.20:
        return "★★★ thumbstop 20-30% (below target)"
    if v >= 0.10:
        return "★★ thumbstop 10-20%"
    return "★ thumbstop <10%"


def _hold_quintile(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return "unscored"
    v = float(value)
    if v >= 0.85:
        return "★★★★★ hold ≥85% (aggressive push territory)"
    if v >= 0.70:
        return "★★★★ hold 70-85% (viral pickup target)"
    if v >= 0.60:
        return "★★★ hold 60-70% (at target)"
    if v >= 0.40:
        return "★★ hold 40-60%"
    return "★ hold <40%"


def _vbench_average(row: dict[str, Any]) -> float | None:
    """Mean of any populated VBench axes. Returns None if zero axes scored."""
    axes = row.get("vbench_axes")
    if not isinstance(axes, dict):
        return None
    scored = [float(v) for v in axes.values() if isinstance(v, (int, float))]
    return sum(scored) / len(scored) if scored else None


def render_report(rows: list[dict[str, Any]], *, min_rating: int) -> tuple[str, dict[str, Any]]:
    rated_rows = [r for r in rows if isinstance(r.get("rating"), (int, float)) and r["rating"] >= 1]
    total_rendered = len(rows)
    total_cost = sum(float(r.get("credits_charged") or 0) for r in rows)
    winners = [r for r in rated_rows if r["rating"] >= min_rating]

    by_model = _aggregate(rows, "model")
    by_quality = _aggregate(rows, "quality")
    by_duration = _aggregate(rows, "duration")
    by_aspect = _aggregate(rows, "aspect_ratio")
    by_hook = _aggregate(rows, "_hook_archetype", bucket_fn=lambda r, _d: _hook_archetype(r))
    by_visual = _aggregate(
        rows, "_visual_archetype",
        bucket_fn=lambda r, _d: _bucket(r.get("visual_archetype"), fallback="unscored"),
    )
    by_genre = _aggregate(rows, "_genre", bucket_fn=lambda r, _d: _bucket(r.get("framework") or r.get("genre") or "unspecified"))
    by_thumbstop = _aggregate(
        rows, "_thumbstop",
        bucket_fn=lambda r, _d: _thumbstop_quintile(r.get("self_thumbstop")),
    )
    by_hold = _aggregate(
        rows, "_hold",
        bucket_fn=lambda r, _d: _hold_quintile(r.get("predicted_hold_15s")),
    )
    # Ad-intent aggregations (added schema_version 3 per ad-readiness commit)
    by_intent = _aggregate(
        rows, "_intent",
        bucket_fn=lambda r, _d: _bucket(r.get("intended_use"), fallback="organic"),
    )
    by_persona = _aggregate(
        rows, "_persona",
        bucket_fn=lambda r, _d: _bucket(r.get("target_persona"), fallback="untargeted"),
    )
    by_pas_phase = _aggregate(
        rows, "_pas",
        bucket_fn=lambda r, _d: _bucket(r.get("pas_phase"), fallback="non-pas"),
    )
    by_microhook = _aggregate(
        rows, "_microhook",
        bucket_fn=lambda r, _d: (
            "0 micro-hooks (single-hook)"
            if r.get("micro_hook_count") in (0, None) else
            f"{r['micro_hook_count']} micro-hooks (stacked)"
            if isinstance(r.get("micro_hook_count"), int) and r["micro_hook_count"] >= 1
            else "unscored"
        ),
    )

    grads = _graduation_candidates(rows)
    compares = _winning_compares(rows)
    h2h = _model_head_to_head(compares)

    md = []
    md.append(f"# Viral Video Lab — Winners Report ({datetime.now().strftime('%Y-%m-%d %H:%M')})")
    md.append("")
    md.append(
        f"**{total_rendered} renders** · **{total_cost:g} credits spent** · "
        f"**{len(rated_rows)} rated** · **{len(winners)} winners** (★≥{min_rating})"
    )
    if rated_rows and total_rendered:
        rated_pct = len(rated_rows) / total_rendered * 100
        md.append(f"_Rating coverage: {rated_pct:.0f}%. Rate more renders to sharpen these signals._")
    md.append("")

    md.append("## By model")
    md.append(_fmt_table(list(by_model.values())))
    md.append("")

    md.append("## By quality")
    md.append(_fmt_table(list(by_quality.values())))
    md.append("")

    md.append("## By duration")
    md.append(_fmt_table(list(by_duration.values())))
    md.append("")

    md.append("## By aspect ratio")
    md.append(_fmt_table(list(by_aspect.values())))
    md.append("")

    md.append("## By hook archetype (psychological — explicit override > visual heuristic)")
    md.append(_fmt_table(list(by_hook.values()), min_count=1))
    md.append("")

    md.append("## By visual archetype (set `visual_archetype` field at rating time)")
    md.append(_fmt_table(list(by_visual.values()), min_count=1))
    md.append("")

    md.append("## By framework / genre")
    md.append(_fmt_table(list(by_genre.values())))
    md.append("")

    md.append("## By thumbstop bucket (target ≥30% — set `self_thumbstop` 0.0-1.0 at rating)")
    md.append(_fmt_table(list(by_thumbstop.values()), min_count=1))
    md.append("")

    md.append("## By 15s-hold bucket (target ≥60% — set `predicted_hold_15s` 0.0-1.0 at rating)")
    md.append(_fmt_table(list(by_hold.values()), min_count=1))
    md.append("")

    md.append("## By intended use (organic vs ad)")
    md.append(_fmt_table(list(by_intent.values()), min_count=1))
    md.append("")

    md.append("## By target persona (Andromeda persona-spread — see prompts/ad-hooks/persona-bank.md)")
    md.append(_fmt_table(list(by_persona.values()), min_count=1))
    md.append("")

    md.append("## By PAS phase (Problem→Agitate→Solution→Proof→CTA)")
    md.append(_fmt_table(list(by_pas_phase.values()), min_count=1))
    md.append("")

    md.append("## By micro-hook count (hook-stacking signal — 2026 hold-rate trick)")
    md.append(_fmt_table(list(by_microhook.values()), min_count=1))
    md.append("")

    # VBench correlation (axes vs rating) — only show if any rendered scored
    vbench_scored = [r for r in rated_rows if _vbench_average(r) is not None]
    if vbench_scored:
        md.append("## VBench-2.0 axes (per-axis avg across rated renders)")
        md.append("")
        axis_keys = ("subject_consistency", "motion_smoothness", "imaging_quality", "physics_plausibility", "creativity")
        md.append("| axis | scored | avg | avg-vs-rating corr |")
        md.append("| --- | ---: | ---: | ---: |")
        for axis in axis_keys:
            scored_pairs = [
                (float(r["vbench_axes"][axis]), float(r["rating"]))
                for r in vbench_scored
                if isinstance(r.get("vbench_axes", {}).get(axis), (int, float))
            ]
            if not scored_pairs:
                md.append(f"| {axis} | 0 | — | — |")
                continue
            n = len(scored_pairs)
            avg_axis = sum(a for a, _ in scored_pairs) / n
            # Pearson correlation between axis score and overall rating
            if n >= 3:
                xs = [a for a, _ in scored_pairs]
                ys = [r for _, r in scored_pairs]
                mean_x = sum(xs) / n
                mean_y = sum(ys) / n
                num = sum((x - mean_x) * (y - mean_y) for x, y in scored_pairs)
                den_x = (sum((x - mean_x) ** 2 for x in xs)) ** 0.5
                den_y = (sum((y - mean_y) ** 2 for y in ys)) ** 0.5
                corr = num / (den_x * den_y) if den_x and den_y else 0.0
                corr_str = f"{corr:+.2f}"
            else:
                corr_str = "(need ≥3)"
            md.append(f"| {axis} | {n} | {avg_axis:.2f} | {corr_str} |")
        md.append("")

    if compares:
        md.append("## Cross-model head-to-head (rated comparisons)")
        md.append(f"_{len(compares)} compare batches with ≥2 members rated_")
        md.append("")
        md.append("| model | wins |")
        md.append("| --- | ---: |")
        for model, n in h2h.most_common():
            md.append(f"| {model} | {n} |")
        md.append("")

    if grads:
        md.append("## Graduation candidates")
        md.append(f"_{len(grads)} prompts earned ★≥{GRADUATION_THRESHOLD} at quality=basic. Re-render at quality=high (~3–5x cost) to lock as gold-standard._")
        md.append("")
        for g in grads[:20]:
            prompt_preview = (g.get("prompt") or "")[:120].replace("\n", " ")
            md.append(f"- **{g['render_id']}** ★{g['rating']} · {g['model']} · {g['duration']}s · _{prompt_preview}…_")
        md.append("")

    if not rated_rows:
        md.append("## How to populate this report")
        md.append("")
        md.append("1. Run renders via `lab/render.py`, `lab/batch.py`, or `lab/compare.py`.")
        md.append("2. Watch each output, then edit the corresponding `gallery/YYYY-MM-DD/render-NNN.json` and set `\"rating\": 1-5`.")
        md.append("3. Re-run `lab/learn.py` — patterns surface once you have ≥10 rated renders.")
        md.append("")

    def _grp(d: dict[str, GroupStats]) -> dict[str, dict[str, Any]]:
        return {
            k: {
                "count": v.count,
                "rated": v.rated_count,
                "avg_rating": round(v.avg_rating, 3),
                "win_rate": round(v.win_rate, 3),
            }
            for k, v in d.items()
        }

    db = {
        "schema_version": 3,  # v3 adds ad-intent + persona + pas-phase + micro-hook aggregations
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_renders": total_rendered,
        "total_cost_credits": round(total_cost, 2),
        "rated_count": len(rated_rows),
        "winner_threshold": min_rating,
        "winners_count": len(winners),
        "by_model": {**_grp(by_model), **{k: {**_grp({k: v})[k], "cost_per_winner": v.cost_per_winner} for k, v in by_model.items()}},
        "by_quality": _grp(by_quality),
        "by_hook_archetype": _grp(by_hook),
        "by_visual_archetype": _grp(by_visual),
        "by_framework": _grp(by_genre),
        "by_thumbstop_bucket": _grp(by_thumbstop),
        "by_hold_bucket": _grp(by_hold),
        "by_intended_use": _grp(by_intent),
        "by_target_persona": _grp(by_persona),
        "by_pas_phase": _grp(by_pas_phase),
        "by_micro_hook_count": _grp(by_microhook),
        "model_head_to_head_wins": dict(h2h),
        "graduation_candidates": grads,
        "winning_compares": compares,
    }
    return "\n".join(md), db


def main() -> int:
    parser = argparse.ArgumentParser(description="Surface winning patterns from rated renders.")
    parser.add_argument(
        "--min-rating",
        type=int,
        default=WINNER_THRESHOLD_DEFAULT,
        choices=[1, 2, 3, 4, 5],
        help="Minimum rating to count as a winner (default 4).",
    )
    parser.add_argument(
        "--report-out",
        type=Path,
        help="Write the markdown report to this file. Default: stdout only.",
    )
    parser.add_argument(
        "--db-out",
        type=Path,
        default=WINNERS_JSON,
        help=f"Write the winners DB JSON here (default: {WINNERS_JSON.relative_to(LAB_ROOT)}).",
    )
    parser.add_argument("--quiet", action="store_true", help="Don't print the report to stdout.")
    args = parser.parse_args()

    rows = _load_renders()
    md, db = render_report(rows, min_rating=args.min_rating)

    DB_DIR.mkdir(parents=True, exist_ok=True)
    args.db_out.parent.mkdir(parents=True, exist_ok=True)
    args.db_out.write_text(json.dumps(db, indent=2))

    if args.report_out:
        args.report_out.parent.mkdir(parents=True, exist_ok=True)
        args.report_out.write_text(md)

    if not args.quiet:
        print(md)

    print(f"\n✓ db: {args.db_out.relative_to(LAB_ROOT)} ({len(rows)} renders, {db['rated_count']} rated)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
