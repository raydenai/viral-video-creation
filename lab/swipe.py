#!/usr/bin/env python3
"""Competitor swipe-file ingester — turn competitor video CSVs into pattern data.

Validated against the DreamHomeRenosYYC dataset (95 videos, 7 viral hits at
1M+ views). Drops a CSV in `db/swipe/<account>-YYYY-MM.csv`, runs this script,
and you get:

  1. Per-video engagement metrics (like-rate, comment-rate, viral-tier)
  2. Hook extraction (first sentence of transcription)
  3. Pattern classification (listicle-shock, cost-breakdown, transformation,
     localization, anti-DIY, brand-vanity, tip-explainer, untagged)
  4. A markdown report at `notes/swipe-<account>-<YYYY-MM>.md`
  5. A JSON dump at `db/swipe/<account>-<YYYY-MM>.json` for `learn.py` to
     cross-reference against winners.json

The whole thing is dependency-free Python stdlib — no pandas, no requests.
That keeps it portable and crash-resistant.

CSV schema expected (columns can be in any order):

  VIDEO NAME, DESCRIPTION, TRANSCRIPTION, COMMENTS, LIKES, VIDEO PLAYED, ...

Other columns are passed through unchanged. Missing columns degrade gracefully.

Usage::

  ./venv/bin/python projects/viral-video-creation/lab/swipe.py \\
    --csv db/swipe/dreamhomerenosyyc-2026-05.csv \\
    --account dreamhomerenosyyc \\
    --niche basement-kitchen \\
    --top-n 10

  # Skip JSON dump (markdown only):
  ./venv/bin/python projects/viral-video-creation/lab/swipe.py --csv X --no-json

After running, manually copy the top hooks into:

  prompts/ad-hooks/<niche>-bank.md
  frameworks/<pattern>.yaml (per-niche example_instantiations)
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_DIR = PROJECT_ROOT / "db" / "swipe"
NOTES_DIR = PROJECT_ROOT / "notes"


# ---------------------------------------------------------------------------
# Column resolution
# ---------------------------------------------------------------------------

# Multiple CSV exports use slightly different column names. Map them all to
# canonical names. Comparison is case-insensitive and normalized.
COLUMN_ALIASES = {
    "video_name": ["video name", "filename", "video", "name"],
    "description": ["description", "caption", "post description"],
    "transcription": ["transcription", "transcript", "captions", "voice over"],
    "comments": ["comments", "comment count", "num comments"],
    "likes": ["likes", "like count", "num likes"],
    "views": ["video played", "views", "view count", "plays"],
    "video_url": ["video url", "url", "media url"],
    "post_link": ["post link", "post url", "instagram link", "link"],
}


def _normalize(s: str) -> str:
    return s.strip().lower().replace("_", " ").replace("-", " ")


def _resolve_columns(headers: list[str]) -> dict[str, str]:
    """Map canonical names to actual CSV column names."""
    resolved: dict[str, str] = {}
    norm_headers = {_normalize(h): h for h in headers}
    for canonical, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            actual = norm_headers.get(_normalize(alias))
            if actual is not None:
                resolved[canonical] = actual
                break
    return resolved


def _to_int(v: str | None) -> int:
    if v is None:
        return 0
    s = str(v).strip().replace(",", "").replace(".", "")
    if not s:
        return 0
    try:
        return int(s)
    except ValueError:
        # try float for "1.5K" / "2M" — convert to int
        s = str(v).strip().replace(",", "")
        m = re.match(r"^([\d.]+)\s*([kKmMbB]?)$", s)
        if not m:
            return 0
        num = float(m.group(1))
        suffix = m.group(2).lower()
        if suffix == "k":
            num *= 1_000
        elif suffix == "m":
            num *= 1_000_000
        elif suffix == "b":
            num *= 1_000_000_000
        return int(num)


# ---------------------------------------------------------------------------
# Pattern classification
# ---------------------------------------------------------------------------

PATTERN_RULES: list[tuple[str, list[str]]] = [
    # (pattern_label, list of regex patterns to match against transcription)
    (
        "listicle-shock-reveal",
        [
            r"\bnumber\s+\d+\s+(actually|will|is)",
            r"\bavoid\s+(this|number\s+\d+|these)",
            r"\bunder\s+no\s+circumstances",
            r"\bnever\s+(do|hire|use|flush|plug)",
            r"\bclear\s+mistake",
            r"\bshould(\s+never)?\s+(do|consider|hire)",
        ],
    ),
    (
        "cost-breakdown",
        [
            r"\bhow\s+much\s+(does|do|did|would|will)\s+(it|this|a)\s+cost",
            r"\bhere'?s\s+(the\s+)?breakdown",
            r"\bcost\s+\$",
            r"\$[\d,]+",
            r"\btotal\s+(cost|comes|is)\s+(of|to|\$)",
        ],
    ),
    (
        "anti-diy",
        [
            r"\bdiy\s+(style|fan|approach|project)",
            r"\bcontractor\s+(vs|or)\s+(diy|yourself)",
            r"\bdo\s+it\s+yourself",
            r"\bfeel\s+like\s+i'?m\s+saving\s+money",
        ],
    ),
    (
        "calgary-localization",
        [
            r"\bcalgary\b",
            r"\byyc\b",
            r"\balberta\b",
            r"\bcity\s+of\s+calgary",
        ],
    ),
    (
        "transformation-arc",
        [
            r"\bbefore\s+(and\s+)?after",
            r"\btransformation",
            r"\bfrom\s+(this|.*?)\s+to\s+(this|.*)",
            r"\bhow\s+it\s+(started|is)",
        ],
    ),
    (
        "tip-explainer",
        [
            r"\b(\d+)\s+(tips|ways|hacks|tricks|things)\s+to",
            r"\bhere\s+are\s+(\d+)\s+",
            r"\bhow\s+to\s+(make|design|install|fix)",
        ],
    ),
    (
        "scam-warning",
        [
            r"\bstole\s+\$",
            r"\bscam",
            r"\brip\s+off|ripping\s+off",
            r"\brogue\s+contractor",
        ],
    ),
    (
        "brand-vanity",
        [
            r"\bhandover",
            r"\bhappy\s+client",
            r"\bclient\s+is\s+more\s+than\s+happy",
            r"\bgoals?\b",
            r"^pov:\s+",
        ],
    ),
]


def classify_pattern(transcription: str, description: str) -> str:
    """Classify a video into one of the pattern buckets. Returns 'untagged' if no match."""
    haystack = (transcription + " " + description).lower()
    if not haystack.strip():
        return "untagged"

    # Score each pattern by how many rules match
    scores: dict[str, int] = {}
    for label, rules in PATTERN_RULES:
        for rule in rules:
            if re.search(rule, haystack, re.IGNORECASE):
                scores[label] = scores.get(label, 0) + 1
    if not scores:
        return "untagged"
    # Return the label with the highest score
    return max(scores.items(), key=lambda kv: kv[1])[0]


# ---------------------------------------------------------------------------
# Hook extraction
# ---------------------------------------------------------------------------


def extract_hook(transcription: str, max_chars: int = 220) -> str:
    """Pull the first sentence (or first ~220 chars) of the transcription as the hook."""
    if not transcription:
        return ""
    text = transcription.strip()
    # Cut at first sentence terminator
    m = re.search(r"[.!?]\s+", text)
    if m:
        first = text[: m.start() + 1].strip()
        if 10 < len(first) <= max_chars:
            return first
    # Fallback: first N chars
    return text[:max_chars].rstrip() + ("..." if len(text) > max_chars else "")


# ---------------------------------------------------------------------------
# Engagement metrics
# ---------------------------------------------------------------------------


def viral_tier(views: int) -> str:
    if views >= 1_000_000:
        return "viral"
    if views >= 100_000:
        return "high"
    if views >= 10_000:
        return "medium"
    if views >= 1_000:
        return "low"
    return "floor"


def safe_rate(numer: int, denom: int) -> float:
    return (numer / denom) if denom > 0 else 0.0


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass
class SwipeRow:
    video_name: str
    description: str
    transcription: str
    hook: str
    pattern: str
    likes: int
    comments: int
    views: int
    like_rate: float
    comment_rate: float
    viral_tier: str
    post_link: str
    extras: dict[str, str] = field(default_factory=dict)

    def to_json(self) -> dict:
        return {
            "video_name": self.video_name,
            "hook": self.hook,
            "pattern": self.pattern,
            "likes": self.likes,
            "comments": self.comments,
            "views": self.views,
            "like_rate": round(self.like_rate, 5),
            "comment_rate": round(self.comment_rate, 5),
            "viral_tier": self.viral_tier,
            "post_link": self.post_link,
        }


# ---------------------------------------------------------------------------
# Ingestion
# ---------------------------------------------------------------------------


def ingest_csv(csv_path: Path) -> list[SwipeRow]:
    if not csv_path.exists():
        print(f"✗ CSV not found: {csv_path}", file=sys.stderr)
        sys.exit(2)

    with csv_path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            print("✗ CSV has no header row.", file=sys.stderr)
            sys.exit(2)
        cols = _resolve_columns(reader.fieldnames)
        # Surface what we found, so the user can spot mis-mapping
        print(f"  ↪ resolved columns: {dict(cols)}")
        if "transcription" not in cols and "description" not in cols:
            print(
                "  ⚠ no transcription or description column found — pattern classification will be empty",
                file=sys.stderr,
            )

        rows: list[SwipeRow] = []
        for raw in reader:
            transcription = raw.get(cols.get("transcription", ""), "") or ""
            description = raw.get(cols.get("description", ""), "") or ""
            hook = extract_hook(transcription)
            if not hook and description:
                hook = extract_hook(description)
            pattern = classify_pattern(transcription, description)
            likes = _to_int(raw.get(cols.get("likes", "")))
            comments = _to_int(raw.get(cols.get("comments", "")))
            views = _to_int(raw.get(cols.get("views", "")))
            row = SwipeRow(
                video_name=raw.get(cols.get("video_name", ""), "") or "",
                description=description,
                transcription=transcription,
                hook=hook,
                pattern=pattern,
                likes=likes,
                comments=comments,
                views=views,
                like_rate=safe_rate(likes, views),
                comment_rate=safe_rate(comments, views),
                viral_tier=viral_tier(views),
                post_link=raw.get(cols.get("post_link", ""), "") or "",
                extras={k: v for k, v in raw.items() if k not in cols.values()},
            )
            rows.append(row)
        return rows


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------


def aggregate_by_pattern(rows: list[SwipeRow]) -> list[dict]:
    by_pattern: dict[str, list[SwipeRow]] = {}
    for r in rows:
        by_pattern.setdefault(r.pattern, []).append(r)

    out = []
    for pattern, items in by_pattern.items():
        views = sorted(r.views for r in items)
        median_views = views[len(views) // 2] if views else 0
        avg_views = sum(views) / len(views) if views else 0
        viral_count = sum(1 for r in items if r.viral_tier == "viral")
        out.append(
            {
                "pattern": pattern,
                "count": len(items),
                "avg_views": int(avg_views),
                "median_views": median_views,
                "viral_count": viral_count,
                "max_views": max(views) if views else 0,
            }
        )
    out.sort(key=lambda d: d["avg_views"], reverse=True)
    return out


def top_n_by_views(rows: list[SwipeRow], n: int = 10) -> list[SwipeRow]:
    return sorted(rows, key=lambda r: r.views, reverse=True)[:n]


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------


def write_markdown_report(
    rows: list[SwipeRow],
    *,
    account: str,
    niche: str,
    csv_path: Path,
    top_n: int,
    out_path: Path,
) -> None:
    by_pattern = aggregate_by_pattern(rows)
    top = top_n_by_views(rows, n=top_n)
    total_views = sum(r.views for r in rows)
    viral_count = sum(1 for r in rows if r.viral_tier == "viral")

    lines: list[str] = []
    lines.append(f"# Swipe report: {account} ({niche})")
    lines.append("")
    lines.append(f"**Source CSV**: `{csv_path.relative_to(PROJECT_ROOT.parent.parent)}`")
    lines.append(f"**Generated**: {datetime.now(timezone.utc).isoformat()}")
    lines.append(f"**Videos**: {len(rows)} | **Total views**: {total_views:,} | **Viral hits (1M+)**: {viral_count}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## Top {top_n} by views")
    lines.append("")
    lines.append("| # | Views | Likes | Comments | Pattern | Hook |")
    lines.append("|---|---|---|---|---|---|")
    for i, r in enumerate(top, start=1):
        hook = r.hook.replace("|", r"\|")
        lines.append(
            f"| {i} | {r.views:,} | {r.likes:,} | {r.comments:,} | "
            f"{r.pattern} | {hook[:160]} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Pattern frequency")
    lines.append("")
    lines.append("| Pattern | Count | Avg views | Median views | Viral hits | Max views |")
    lines.append("|---|---|---|---|---|---|")
    for p in by_pattern:
        lines.append(
            f"| {p['pattern']} | {p['count']} | {p['avg_views']:,} | "
            f"{p['median_views']:,} | {p['viral_count']} | {p['max_views']:,} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"## Top hooks by pattern (extract for `prompts/ad-hooks/{niche}-bank.md`)")
    lines.append("")
    for p_summary in by_pattern:
        pattern_label = p_summary["pattern"]
        if pattern_label == "untagged":
            continue
        pattern_rows = sorted(
            (r for r in rows if r.pattern == pattern_label),
            key=lambda r: r.views,
            reverse=True,
        )[:5]
        if not pattern_rows:
            continue
        lines.append(f"### {pattern_label}")
        lines.append("")
        for r in pattern_rows:
            lines.append(f"- **[{r.views:,} views]** _{r.hook[:200]}_")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Recommended next moves")
    lines.append("")
    lines.append(
        f"1. Copy the top hooks above into `prompts/ad-hooks/{niche}-bank.md` "
        "as the persona-segmented hook bank for this niche."
    )
    lines.append(
        "2. For each high-performing pattern, instantiate it as a render in "
        f"`frameworks/<pattern>.yaml` `example_instantiations.{niche}` field."
    )
    lines.append(
        "3. Run a 5-render comparison batch via `lab/batch.py` using the top 5 "
        "hooks from the dominant pattern."
    )
    lines.append(
        "4. After rating, cross-reference results against `db/winners.json` to "
        "validate or invalidate the swipe-extracted patterns."
    )
    lines.append("")

    out_path.write_text("\n".join(lines))
    print(f"✓ {out_path.relative_to(PROJECT_ROOT.parent.parent)}")


def write_json_dump(rows: list[SwipeRow], *, account: str, niche: str, out_path: Path) -> None:
    payload = {
        "schema_version": 1,
        "account": account,
        "niche": niche,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "video_count": len(rows),
        "viral_count": sum(1 for r in rows if r.viral_tier == "viral"),
        "total_views": sum(r.views for r in rows),
        "by_pattern": aggregate_by_pattern(rows),
        "videos": [r.to_json() for r in rows],
    }
    out_path.write_text(json.dumps(payload, indent=2))
    print(f"✓ {out_path.relative_to(PROJECT_ROOT.parent.parent)}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ingest competitor video CSVs → pattern reports + db/swipe JSON.",
    )
    parser.add_argument("--csv", required=True, help="Path to the competitor CSV file.")
    parser.add_argument(
        "--account",
        required=True,
        help="Short slug for the account (e.g. 'dreamhomerenosyyc'). Used in output filenames.",
    )
    parser.add_argument(
        "--niche",
        required=True,
        help="Niche slug (e.g. 'kitchen-remodeling', 'hvac', 'plumbing', 'electrical', 'roofing').",
    )
    parser.add_argument("--top-n", type=int, default=10, help="Top N by views to surface (default 10).")
    parser.add_argument(
        "--no-json",
        action="store_true",
        help="Skip writing the JSON dump (markdown report only).",
    )
    args = parser.parse_args()

    csv_path = Path(args.csv).expanduser().resolve()
    rows = ingest_csv(csv_path)

    today = datetime.now().strftime("%Y-%m")
    DB_DIR.mkdir(parents=True, exist_ok=True)
    NOTES_DIR.mkdir(parents=True, exist_ok=True)

    md_path = NOTES_DIR / f"swipe-{args.account}-{today}.md"
    json_path = DB_DIR / f"{args.account}-{today}.json"

    write_markdown_report(
        rows,
        account=args.account,
        niche=args.niche,
        csv_path=csv_path,
        top_n=args.top_n,
        out_path=md_path,
    )
    if not args.no_json:
        write_json_dump(rows, account=args.account, niche=args.niche, out_path=json_path)

    print(f"\n  done. {len(rows)} videos analyzed. Open: {md_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
