#!/usr/bin/env python3
"""Pre-flight protocol enforcer — block bad batches before credits are spent.

Reads a shotlist YAML, runs every auto-checkable rule from
``docs/pre-flight-protocol.md``, exits 0 (green) or 1 (block).

Rules implemented:

* **R1 — Single model per batch.** All beats must use same ``model`` field.
* **R2 — Fantasy-on-Veo block.** If any prompt contains a fantasy keyword
  (dragon, magic, wizard, fairy, mythical, unicorn, phoenix, troll,
  sorcerer, enchanted, mystical) AND the model is veo*, BLOCK with route
  recommendation to kling3_0.
* **R3 — Prompt lint.** Per-prompt checks: ≤1 tone adjective, has concrete
  framing, has motion verb if action depicted, no text-render references,
  no meta-intent words.
* **R4 — Master-ref wiring.** If shotlist declares recurring characters/
  objects, every beat that mentions them must have ``medias`` pointing to
  the master ref.
* **R5 — Cost x2 < balance.** Sum cost-quotes for all beats; verify
  ``higgsfield account status`` shows ≥2x available.
* **R6 — Spec consistency.** All beats target same aspect_ratio. Per-model
  duration validity (Veo {4,6,8}, Seedance 1.5 {4,8,12}, others arbitrary).
* **R7 — Audio plan present.** Narrative content (intended_use !=  uat)
  must declare audio (music_file or sound=on or sfx_layer).

Usage::

  ./venv/bin/python projects/viral-video-creation/lab/preflight.py \\
      stories/2026-05-09-dragon-story/shotlist.yaml

  # Skip cost check (R5) — useful for offline lint:
  ./venv/bin/python projects/viral-video-creation/lab/preflight.py \\
      shotlist.yaml --offline

  # Quiet mode — exit code only:
  ./venv/bin/python projects/viral-video-creation/lab/preflight.py \\
      shotlist.yaml --quiet

Exit codes:
  0 — all rules pass; batch is green-lit
  1 — one or more rules failed; batch should not run
  2 — usage error (missing file, bad YAML, etc.)
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from src.services import higgsfield_cli  # noqa: E402

# ---------------------------------------------------------------------------
# Rule constants
# ---------------------------------------------------------------------------

FANTASY_KEYWORDS = (
    "dragon", "magic", "magical", "wizard", "fairy", "mythical",
    "unicorn", "phoenix", "troll", "sorcerer", "sorcery", "enchanted",
    "mystical", "fantasy creature", "elf", "goblin", "ogre", "spell",
    "spellcast", "incantation",
)
VEO_FAMILY = ("veo3_1", "veo3_1_lite", "veo3")
TONE_ADJECTIVES = (
    "cinematic", "dramatic", "epic", "moody", "atmospheric", "noir",
    "vintage", "retro", "futuristic", "ethereal", "haunting",
)
META_INTENT_WORDS = (
    "viral", "scroll-stopping", "scroll stopping", "engaging", "captivating",
    "instagram-worthy", "tiktok-worthy", "trending",
)
MOTION_VERBS = (
    "moving", "sliding", "dragging", "running", "walking", "falling", "rising",
    "flying", "soaring", "spinning", "rotating", "approaching", "receding",
    "pushing", "pulling", "lifting", "dropping", "throwing", "catching",
    "jumping", "leaping", "stepping", "turning", "swinging", "swaying",
    "drifting", "swirling", "tumbling", "racing", "chasing", "fleeing",
    "shaking", "trembling", "vibrating", "hatching", "growing", "expanding",
    "shrinking", "morphing", "transforming", "rolling", "skidding",
    "in motion", "mid-action", "mid-air", "in mid-",
    # Time-lapse / process verbs
    "time-lapse", "compression", "evolving", "unfurling", "unfolding",
)
FRAMING_WORDS = (
    "macro", "close-up", "closeup", "wide shot", "wide", "hero shot", "hero",
    "3/4", "three-quarter", "profile", "low angle", "low-angle", "high angle",
    "high-angle", "locked-off", "push-in", "pull-back", "dolly", "tracking",
    "handheld", "steadicam", "crane", "aerial", "overhead", "top-down",
    "pov", "first-person", "over-the-shoulder", "ots", "extreme", "tight",
    "establishing shot",
)
TEXT_RENDER_PHRASES = (
    "sign saying", "sign that says", "text reading", "text that says",
    "label saying", "label reading", "logo", "brand name", "billboard saying",
    "with the words", "captioned",
)


# ---------------------------------------------------------------------------
# Rule result dataclass
# ---------------------------------------------------------------------------


@dataclass
class RuleResult:
    rule_id: str
    rule_name: str
    passed: bool
    issues: list[str] = field(default_factory=list)
    severity: str = "block"  # block | warn

    def __str__(self) -> str:
        marker = "✓" if self.passed else ("⚠" if self.severity == "warn" else "✗")
        out = f"  {marker} {self.rule_id} {self.rule_name}"
        if not self.passed:
            for issue in self.issues:
                out += f"\n      {issue}"
        return out


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def load_shotlist(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"✗ shotlist not found: {path}")
    try:
        return yaml.safe_load(path.read_text())
    except yaml.YAMLError as exc:
        raise SystemExit(f"✗ invalid YAML: {exc}") from exc


def get_beats(shotlist: dict) -> list[dict]:
    beats = shotlist.get("beats", [])
    if not isinstance(beats, list) or not beats:
        raise SystemExit("✗ shotlist has no beats")
    return beats


def get_global_model(shotlist: dict) -> str | None:
    return shotlist.get("model")


def beat_model(shotlist: dict, beat: dict) -> str:
    return beat.get("model") or shotlist.get("model") or "unknown"


def beat_prompt(beat: dict) -> str:
    p = beat.get("prompt") or beat.get("prompt_template") or ""
    return p.strip() if isinstance(p, str) else ""


def count_substrings(text: str, terms: tuple[str, ...]) -> list[str]:
    """Return which of ``terms`` are present in ``text`` (case-insensitive)."""
    text_lower = text.lower()
    return [t for t in terms if t in text_lower]


# ---------------------------------------------------------------------------
# Rules
# ---------------------------------------------------------------------------


def rule_R1_single_model(shotlist: dict) -> RuleResult:
    beats = get_beats(shotlist)
    models = {beat_model(shotlist, b) for b in beats}
    if len(models) == 1:
        return RuleResult("R1", "single model per batch", True)
    return RuleResult(
        "R1", "single model per batch", False,
        issues=[
            f"shotlist mixes models: {sorted(models)}",
            "anti-pattern A3 (aesthetic drift). Pick ONE model unless story_bridge justification is given.",
        ],
    )


def rule_R2_fantasy_on_veo(shotlist: dict) -> RuleResult:
    beats = get_beats(shotlist)
    issues: list[str] = []
    for i, beat in enumerate(beats, start=1):
        model = beat_model(shotlist, beat)
        prompt = beat_prompt(beat)
        if model in VEO_FAMILY:
            hits = count_substrings(prompt, FANTASY_KEYWORDS)
            if hits:
                issues.append(
                    f"beat {i}: model={model} but prompt contains fantasy keywords {hits}. "
                    f"Veo silently substitutes fantasy content (anti-pattern D1). "
                    f"Re-route to kling3_0 mode=pro."
                )
    if not issues:
        return RuleResult("R2", "fantasy-on-Veo block", True)
    return RuleResult("R2", "fantasy-on-Veo block", False, issues=issues)


def rule_R3_prompt_lint(shotlist: dict) -> RuleResult:
    beats = get_beats(shotlist)
    issues: list[str] = []
    for i, beat in enumerate(beats, start=1):
        prompt = beat_prompt(beat)
        if not prompt:
            issues.append(f"beat {i}: empty prompt")
            continue
        # Tone adjectives — pick at most 1
        tones = count_substrings(prompt, TONE_ADJECTIVES)
        if len(tones) > 1:
            issues.append(
                f"beat {i}: tone-adjective stacking {tones} (anti-pattern H1). "
                f"Pick ONE tone."
            )
        # Concrete framing
        framings = count_substrings(prompt, FRAMING_WORDS)
        if not framings:
            issues.append(
                f"beat {i}: no concrete framing word (macro/wide/hero/3-quarter/etc.) "
                f"(anti-pattern H2). Generic 'cinematic shot' produces stock-photo output."
            )
        # Motion verbs (only fail if the beat seems to depict action)
        action_indicators = count_substrings(prompt, ("action", "motion", "movement", "running", "moving"))
        # Skip motion check on the prompt itself — if it CONTAINS an action_indicator, that IS a motion verb
        if not action_indicators:
            motion = count_substrings(prompt, MOTION_VERBS)
            # Soft warning rather than block — many prompts are descriptive without action
            if not motion and len(prompt) > 80:
                issues.append(
                    f"beat {i}: long prompt with no motion verb. If this beat depicts action "
                    f"(anti-pattern H4), add a motion verb (sliding/falling/growing/etc.). "
                    f"Otherwise ignore."
                )
        # Text rendering
        text_phrases = count_substrings(prompt, TEXT_RENDER_PHRASES)
        if text_phrases:
            issues.append(
                f"beat {i}: text-render phrases {text_phrases} (anti-pattern D2). "
                f"Strip from prompt; layer caption via ffmpeg drawtext."
            )
        # Meta-intent
        meta = count_substrings(prompt, META_INTENT_WORDS)
        if meta:
            issues.append(
                f"beat {i}: meta-intent words {meta} (anti-pattern H3). "
                f"Models can't render strategic intent — use concrete visual directives."
            )
    if not issues:
        return RuleResult("R3", "prompt lint", True)
    # Most are warnings unless severe
    severe = any("text-render" in i or "tone-adjective stacking" in i for i in issues)
    return RuleResult(
        "R3", "prompt lint", False, issues=issues,
        severity="block" if severe else "warn",
    )


def rule_R4_master_refs(shotlist: dict) -> RuleResult:
    """If shotlist declares recurring entities, every beat that names them
    in its prompt must declare a `medias` reference."""
    recurring = shotlist.get("recurring_entities", {})
    # Format: {"kid": "characters/dragonkid/master-kid.png", "egg": "refs/master-egg.png"}
    if not recurring:
        return RuleResult("R4", "master-ref wiring (no recurring entities declared)", True, severity="warn")
    beats = get_beats(shotlist)
    issues: list[str] = []
    for i, beat in enumerate(beats, start=1):
        prompt = beat_prompt(beat).lower()
        medias = beat.get("medias", []) or []
        for entity, ref_path in recurring.items():
            if entity.lower() in prompt:
                # Beat references this entity — must have the ref in medias
                if ref_path not in medias and not any(ref_path in str(m) for m in medias):
                    issues.append(
                        f"beat {i}: prompt mentions '{entity}' but medias does not include "
                        f"'{ref_path}' (anti-patterns A1+A2). Add to medias array."
                    )
    if not issues:
        return RuleResult("R4", "master-ref wiring", True)
    return RuleResult("R4", "master-ref wiring", False, issues=issues)


def rule_R5_cost_check(shotlist: dict) -> RuleResult:
    """Sum cost quotes; verify balance ≥ 2× total."""
    beats = get_beats(shotlist)
    aspect = shotlist.get("aspect", "9:16")
    total_quoted = 0
    quote_failures: list[str] = []
    for i, beat in enumerate(beats, start=1):
        model = beat_model(shotlist, beat)
        prompt = beat_prompt(beat)
        duration = int(beat.get("duration") or shotlist.get("default_duration") or 5)
        quality = beat.get("quality") or shotlist.get("quality") or "basic"
        try:
            cost = higgsfield_cli.cost_video(
                model=model, prompt=prompt, aspect_ratio=aspect,
                duration=duration, quality=quality,
            )
            total_quoted += cost
        except higgsfield_cli.HiggsfieldCliError as exc:
            quote_failures.append(f"beat {i} ({model}): {exc}")
    if quote_failures:
        return RuleResult(
            "R5", "cost x2 < balance", False,
            issues=[
                "Failed to cost-quote some beats:",
                *quote_failures,
                "Probe each model's params via `higgsfield model get <model>` and adjust shotlist.",
            ],
        )
    # Get balance
    try:
        status = higgsfield_cli.account_status()
        balance = None
        for key in ("credits", "balance", "credit_balance"):
            if isinstance(status.get(key), (int, float)):
                balance = int(status[key])
                break
    except higgsfield_cli.HiggsfieldCliError as exc:
        return RuleResult(
            "R5", "cost x2 < balance", False,
            issues=[f"could not fetch balance: {exc}"],
            severity="warn",
        )
    if balance is None:
        return RuleResult(
            "R5", "cost x2 < balance", False,
            issues=["balance field not in account status response"], severity="warn",
        )
    headroom = balance / max(total_quoted, 1)
    if headroom >= 2.0:
        return RuleResult(
            "R5", f"cost x2 < balance (quoted {total_quoted} cr, balance {balance} cr, headroom {headroom:.1f}x)",
            True,
        )
    return RuleResult(
        "R5", "cost x2 < balance", False,
        issues=[
            f"quoted {total_quoted} cr; balance {balance} cr; headroom {headroom:.1f}x (need ≥2.0x).",
            "Top up credits or trim batch. Cost endpoint can be off by up to 2x (anti-pattern E1).",
        ],
    )


def rule_R6_spec_consistency(shotlist: dict) -> RuleResult:
    beats = get_beats(shotlist)
    aspects = {beat.get("aspect_ratio") or shotlist.get("aspect") or "9:16" for beat in beats}
    issues: list[str] = []
    if len(aspects) > 1:
        issues.append(f"mixed aspect_ratios across beats: {sorted(aspects)} (anti-pattern B-class concat issues)")
    # Per-model duration validity
    for i, beat in enumerate(beats, start=1):
        model = beat_model(shotlist, beat)
        duration = int(beat.get("duration") or shotlist.get("default_duration") or 5)
        if model.startswith("veo") and duration not in (4, 6, 8):
            issues.append(f"beat {i}: model={model} requires duration in (4,6,8); got {duration}")
        if model == "seedance1_5" and duration not in (4, 8, 12):
            issues.append(f"beat {i}: model=seedance1_5 requires duration in (4,8,12); got {duration} (anti-pattern D3)")
    if not issues:
        return RuleResult("R6", "spec consistency", True)
    return RuleResult("R6", "spec consistency", False, issues=issues)


def rule_R7_audio_plan(shotlist: dict) -> RuleResult:
    intended_use = shotlist.get("intended_use", "organic")
    if intended_use == "uat":
        return RuleResult("R7", "audio plan present (skipped — uat)", True, severity="warn")
    audio = shotlist.get("audio", {})
    music_file = audio.get("music_file") if isinstance(audio, dict) else None
    sfx_layer = audio.get("sfx_layer") if isinstance(audio, dict) else None
    sound_on = any((b.get("sound") == "on") for b in get_beats(shotlist))
    if music_file or sfx_layer or sound_on:
        return RuleResult("R7", "audio plan present", True)
    return RuleResult(
        "R7", "audio plan present", False,
        issues=[
            f"intended_use={intended_use!r} but no audio plan (no music_file, no sfx_layer, no sound=on per beat).",
            "anti-pattern C1 (silent narrative). Add an audio.music_file or sound=on to beats, or set intended_use=uat.",
        ],
        severity="warn",
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def run_preflight(shotlist_path: Path, *, offline: bool, quiet: bool) -> int:
    shotlist = load_shotlist(shotlist_path)
    rules = [
        rule_R1_single_model(shotlist),
        rule_R2_fantasy_on_veo(shotlist),
        rule_R3_prompt_lint(shotlist),
        rule_R4_master_refs(shotlist),
        rule_R6_spec_consistency(shotlist),
        rule_R7_audio_plan(shotlist),
    ]
    if not offline:
        rules.append(rule_R5_cost_check(shotlist))

    # Print results
    blocked = [r for r in rules if not r.passed and r.severity == "block"]
    warned = [r for r in rules if not r.passed and r.severity == "warn"]
    passed = [r for r in rules if r.passed]

    if not quiet:
        print(f"\n▶ pre-flight on {shotlist_path}")
        print(f"  {len(passed)} passed, {len(warned)} warned, {len(blocked)} blocked\n")
        for r in rules:
            print(r)
        if blocked:
            print("\n  ✗ BLOCKED — fix the above before rendering.")
        elif warned:
            print("\n  ⚠ warnings only — review then proceed.")
        else:
            print("\n  ✓ green-lit — render away.")

    return 1 if blocked else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-flight protocol enforcer for shotlist YAMLs.")
    parser.add_argument("shotlist", type=Path, help="Path to shotlist YAML.")
    parser.add_argument("--offline", action="store_true", help="Skip cost-quote rule (R5).")
    parser.add_argument("--quiet", action="store_true", help="Exit code only.")
    args = parser.parse_args()
    return run_preflight(args.shotlist, offline=args.offline, quiet=args.quiet)


if __name__ == "__main__":
    sys.exit(main())
