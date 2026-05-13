#!/usr/bin/env python3
"""Regenerate gallery/index.html from every render-NNN.json in the gallery.

Usage:
  ./venv/bin/python projects/viral-video-creation/lab/gallery_index.py

Open the result:
  open projects/viral-video-creation/gallery/index.html

The page lists every render with its prompt, model, cost, rating, batch_id,
and an inline <video> player when the local mp4 is present (else a link to
the Higgsfield CDN URL).

The renderer is intentionally dependency-free — pure stdlib so you can run
it anywhere without installing anything.
"""

from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path

GALLERY = Path(__file__).resolve().parent.parent / "gallery"
INDEX_HTML = GALLERY / "index.html"


def _load_renders() -> list[dict]:
    """Load all render-*.json + story-*.json + scored sidecars.

    Stories are wrapped to look like renders for the unified row renderer:
    `kind` field distinguishes them ('render' vs 'story' vs 'scored'), and
    story-specific fields (shot_render_ids, framework, scored_path) get
    surfaced via badges in `_render_row`.
    """
    rows: list[dict] = []

    for meta in sorted(GALLERY.rglob("render-*.json")):
        try:
            data = json.loads(meta.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        data["_kind"] = "render"
        data["_meta_path"] = str(meta.relative_to(GALLERY))
        rows.append(data)

    for meta in sorted(GALLERY.rglob("story-*.json")):
        try:
            data = json.loads(meta.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        data["_kind"] = "story"
        data["_meta_path"] = str(meta.relative_to(GALLERY))
        # Map story fields onto the render-row schema
        data.setdefault("render_id", data.get("story_id", "story-?"))
        data.setdefault("duration", data.get("duration_seconds"))
        data.setdefault("credits_charged", data.get("credits_total"))
        data.setdefault("prompt", data.get("notes", ""))
        rows.append(data)

    # Scored variants — appear next to their source as a "+ scored" pill rather
    # than separate rows. Index them on source_target_id so the row renderer
    # can surface a "scored: <path>" link.
    scored_index: dict[str, str] = {}
    for sidecar in sorted(GALLERY.rglob("*-scored.json")):
        try:
            data = json.loads(sidecar.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        src = data.get("source_target_id")
        if src:
            local_mp4 = sidecar.with_suffix(".mp4")
            if local_mp4.exists():
                scored_index[src] = str(local_mp4.relative_to(GALLERY))
    for r in rows:
        if r.get("render_id") in scored_index:
            r["_scored_path"] = scored_index[r["render_id"]]

    rows.sort(key=lambda r: r.get("timestamp", ""), reverse=True)
    return rows


def _render_row(r: dict) -> str:
    rating = r.get("rating")
    rating_str = "★" * (rating or 0) + "☆" * (5 - (rating or 0)) if rating else "<em>unrated</em>"
    local = r.get("local_path")
    video = ""
    if local and Path(local).exists():
        local_abs = Path(local).resolve()
        try:
            rel = local_abs.relative_to(GALLERY.resolve())
            video = f'<video src="{html.escape(str(rel))}" controls preload="metadata" muted></video>'
        except ValueError:
            # local_path is outside GALLERY — fall back to absolute file:// link
            video = f'<a href="file://{html.escape(str(local_abs))}" target="_blank">open file ↗</a>'
    elif r.get("output_url"):
        video = f'<a href="{html.escape(r["output_url"])}" target="_blank">watch on higgsfield ↗</a>'

    batch_badge = ""
    if r.get("batch_id"):
        batch_badge = (
            f'<span class="badge">batch {html.escape(r["batch_id"])} '
            f'[{r.get("batch_index", "?")}/{r.get("batch_total", "?")}]</span>'
        )
    if r.get("compare_id"):
        batch_badge += (
            f' <span class="badge compare">compare {html.escape(r["compare_id"])}</span>'
        )
    if r.get("promotion_id"):
        batch_badge += (
            f' <span class="badge promo">L{r.get("promotion_layer", "?")} promotion '
            f'{html.escape(r["promotion_id"])} '
            f'[{r.get("promotion_index", "?")}/{r.get("promotion_total", "?")}]</span>'
        )
    if r.get("_kind") == "story":
        shot_count = r.get("shot_count") or len(r.get("shot_render_ids", []))
        framework = r.get("framework", "?")
        batch_badge += (
            f' <span class="badge story">story · {html.escape(str(framework))} · {shot_count} shots</span>'
        )
    if r.get("_scored_path"):
        scored_rel = html.escape(str(r["_scored_path"]))
        batch_badge += (
            f' <span class="badge scored">+ <a href="{scored_rel}">scored</a></span>'
        )
    hook = r.get("hook")
    prompt_block = (
        f'<div class="hook">{html.escape(hook)}</div><div class="body">{html.escape(r.get("body", ""))}</div>'
        if hook
        else f'<div class="prompt">{html.escape(r.get("prompt", ""))}</div>'
    )

    notes = html.escape(r.get("notes", "")) or "<em>—</em>"
    cost = r.get("credits_charged", "?")
    model = html.escape(r.get("model", "?"))
    duration = r.get("duration", "?")
    quality = html.escape(r.get("quality", "?"))
    aspect = html.escape(r.get("aspect_ratio", "?"))
    timestamp = html.escape(r.get("timestamp", "")[:19])

    # 2026 algo self-scores (only render badges if at least one is set)
    score_badges: list[str] = []
    hook_arch = r.get("hook_archetype")
    visual_arch = r.get("visual_archetype")
    if hook_arch:
        score_badges.append(f'<span class="badge arch">{html.escape(str(hook_arch))}</span>')
    if visual_arch:
        score_badges.append(f'<span class="badge arch-v">{html.escape(str(visual_arch))}</span>')
    thumbstop = r.get("self_thumbstop")
    if isinstance(thumbstop, (int, float)):
        cls = "score-good" if thumbstop >= 0.30 else "score-low"
        score_badges.append(f'<span class="badge {cls}">thumbstop {thumbstop:.0%}</span>')
    hold = r.get("predicted_hold_15s")
    if isinstance(hold, (int, float)):
        cls = "score-good" if hold >= 0.60 else "score-low"
        score_badges.append(f'<span class="badge {cls}">hold@15s {hold:.0%}</span>')
    vbench = r.get("vbench_axes") or {}
    vbench_scored = [float(v) for v in vbench.values() if isinstance(v, (int, float))]
    if vbench_scored:
        avg = sum(vbench_scored) / len(vbench_scored)
        score_badges.append(f'<span class="badge vbench">vbench {avg:.1f}/5 ({len(vbench_scored)}/5 axes)</span>')
    score_block = (
        f'<div class="scores">{"".join(score_badges)}</div>' if score_badges else ""
    )

    return f"""
    <article>
      <header>
        <h3>{html.escape(r.get("render_id", "?"))}</h3>
        <div class="meta">{timestamp} · {model} · {aspect} · {duration}s · {quality} · <strong>{cost} cr</strong> {batch_badge}</div>
      </header>
      <div class="video">{video}</div>
      {prompt_block}
      <div class="rating">{rating_str}</div>
      {score_block}
      <div class="notes">{notes}</div>
    </article>
    """


CSS = """
body { font-family: -apple-system, system-ui, sans-serif; max-width: 1200px; margin: 2rem auto; padding: 0 1rem; background: #0b0b0c; color: #e7e7e9; }
h1 { font-size: 1.6rem; }
.subhead { color: #888; margin-bottom: 2rem; }
article { background: #16161a; border: 1px solid #2a2a30; border-radius: 8px; padding: 1rem; margin-bottom: 1.5rem; display: grid; grid-template-columns: 360px 1fr; gap: 1rem; }
header { grid-column: 1 / -1; display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; flex-wrap: wrap; }
header h3 { margin: 0; font-family: ui-monospace, monospace; }
.meta { color: #999; font-size: 0.9rem; }
.badge { background: #2a2a30; color: #ccc; border-radius: 4px; padding: 2px 6px; font-size: 0.8rem; margin-left: 0.5rem; }
.badge.story { background: #2e3a4a; color: #9cf; }
.badge.compare { background: #3a2e4a; color: #c9f; }
.badge.promo { background: #4a3e2a; color: #fc9; }
.badge.scored { background: #2a4a3a; color: #9fc; }
.badge.scored a { color: #9fc; text-decoration: underline; }
.video video { width: 100%; max-width: 360px; border-radius: 4px; background: #000; }
.video a { color: #6ad; }
.hook { font-weight: 600; font-size: 1.05rem; margin-bottom: 0.3rem; }
.body, .prompt { color: #bbb; font-size: 0.95rem; line-height: 1.4; }
.rating { color: #f5b800; margin-top: 0.5rem; font-size: 1.1rem; }
.scores { margin-top: 0.4rem; display: flex; flex-wrap: wrap; gap: 0.3rem; }
.scores .badge { font-size: 0.75rem; padding: 2px 6px; border-radius: 4px; }
.scores .arch { background: #2a3a4a; color: #8cc; }
.scores .arch-v { background: #3a2a4a; color: #c8c; }
.scores .score-good { background: #1f3a1f; color: #8e8; }
.scores .score-low { background: #3a1f1f; color: #e88; }
.scores .vbench { background: #3a3a1f; color: #ee8; }
.notes { color: #aaa; font-style: italic; font-size: 0.9rem; margin-top: 0.3rem; }
"""


def main() -> int:
    rows = _load_renders()
    # Total cost: only count individual renders. Stories aggregate already-counted shots.
    total_cost = sum(
        float(r.get("credits_charged") or 0)
        for r in rows
        if r.get("_kind") != "story"
    )
    rated = [r for r in rows if r.get("rating")]
    avg_rating = sum(r["rating"] for r in rated) / len(rated) if rated else 0.0

    body_html = "\n".join(_render_row(r) for r in rows) or "<p>No renders yet. Run <code>lab/render.py</code>.</p>"

    page = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Viral Video Lab — Gallery</title>
<style>{CSS}</style></head>
<body>
<h1>Viral Video Lab</h1>
<div class="subhead">{len(rows)} renders · {total_cost:g} credits spent · {len(rated)} rated · avg ★ {avg_rating:.2f}</div>
{body_html}
<footer style="margin-top: 4rem; color: #666; font-size: 0.85rem;">
  generated {datetime.now().strftime("%Y-%m-%d %H:%M")}
</footer>
</body></html>"""
    INDEX_HTML.write_text(page)
    print(f"✓ {INDEX_HTML} ({len(rows)} renders, {total_cost:g} cr, avg ★ {avg_rating:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
