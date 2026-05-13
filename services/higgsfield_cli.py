"""Thin, testable wrapper around the `higgsfield` CLI.

All subprocess invocations route through `_run_cli()` so:
  * tests mock one function instead of every call site
  * stdout/stderr capture, timeouts, and JSON parsing live in one place
  * we never pass URLs as `--image` (CLI only accepts local paths or upload UUIDs)

This module performs *no* DB writes and *no* quota checks. The agent / service
layer composes those concerns around the raw CLI calls.

CLI contract (per `~/.claude/skills/higgsfield/SKILL.md`):
  higgsfield generate cost <model> --prompt "..." [--image PATH] [--duration N] ...
  higgsfield generate create <model> --prompt "..." --wait --wait-timeout 20m ...
  higgsfield soul-id create --name N --soul-2 --image x5+ → returns soul_id
  higgsfield soul-id wait <soul_id> --timeout 30m
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from typing import Any, Optional, Sequence

import structlog

logger = structlog.get_logger(__name__)

# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class HiggsfieldCliError(Exception):
    """Base for CLI errors. `stderr` holds the captured output for diagnosis."""

    def __init__(self, message: str, *, stderr: str = "", returncode: int = 0) -> None:
        super().__init__(message)
        self.stderr = stderr
        self.returncode = returncode


class HiggsfieldCliMissing(HiggsfieldCliError):
    """The `higgsfield` binary is not installed or not on PATH."""


class HiggsfieldCliTimeout(HiggsfieldCliError):
    """The CLI invocation exceeded our wall-clock timeout."""


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

_BINARY_ENV = "HIGGSFIELD_CLI_BIN"  # override for tests / non-PATH installs
_DEFAULT_CMD_TIMEOUT_SECONDS = 60 * 30  # 30 min — covers `--wait` blocking calls
_COST_TIMEOUT_SECONDS = 30

# Models that do NOT accept the `--quality` parameter.
# Verified via `higgsfield model get <name>`. Extend as new models surface.
_MODELS_WITHOUT_QUALITY: frozenset[str] = frozenset(
    {
        "veo3_1_lite",
    }
)


def _quality_args(model: str, quality: str) -> list[str]:
    """Return `["--quality", quality]` unless the model rejects it."""
    if model in _MODELS_WITHOUT_QUALITY:
        return []
    return ["--quality", quality]


# Empirically observed multipliers: actual_charge / quoted_cost from
# `gallery/cost-calibration.jsonl`. Higgsfield's `generate cost` endpoint
# under-quotes some models (notably veo3_1 by ~3.2x at duration=6 quality=basic).
# Multipliers apply to `cost_video()` output so safety caps (`--max-cost`) and
# quota services see the true expected charge. Default is 1.0 (no adjustment).
#
# Recalibrate by running `lab/calibrate_costs.py` against the ledger.
_QUOTE_CALIBRATION_MULTIPLIERS: dict[str, float] = {
    "veo3_1": 3.2,  # observed 16-17 cr actual vs 5 cr quoted (2026-05-10 session)
    # veo3_1_lite: 1.0 (verified accurate)
    # Other models: TBD — leave as 1.0 default until empirical data accrues
}


def _calibrated_credits(model: str, raw_quote: int) -> int:
    """Apply known calibration multiplier to a raw cost quote."""
    multiplier = _QUOTE_CALIBRATION_MULTIPLIERS.get(model, 1.0)
    if multiplier == 1.0:
        return raw_quote
    return int(round(raw_quote * multiplier))


def _binary() -> str:
    bin_path = os.environ.get(_BINARY_ENV) or "higgsfield"
    if shutil.which(bin_path) is None:
        raise HiggsfieldCliMissing(f"higgsfield CLI not found on PATH (looked for: {bin_path!r})")
    return bin_path


# ---------------------------------------------------------------------------
# Core runner
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CliResult:
    stdout: str
    stderr: str
    returncode: int


def _run_cli(args: Sequence[str], *, timeout: int) -> CliResult:
    """Invoke `higgsfield <args>`. Raises typed errors on failure.

    Tests should patch this function (or `subprocess.run` inside it) to avoid
    spawning real processes.
    """
    binary = _binary()
    cmd = [binary, *args]
    logger.debug("higgsfield_cli_invoke", cmd=cmd, timeout=timeout)
    try:
        completed = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise HiggsfieldCliTimeout(
            f"higgsfield CLI timed out after {timeout}s: {' '.join(shlex.quote(a) for a in cmd)}",
            stderr=str(exc.stderr or ""),
        ) from exc
    except FileNotFoundError as exc:
        raise HiggsfieldCliMissing(str(exc)) from exc

    if completed.returncode != 0:
        raise HiggsfieldCliError(
            f"higgsfield CLI exited with code {completed.returncode}",
            stderr=completed.stderr or "",
            returncode=completed.returncode,
        )
    return CliResult(stdout=completed.stdout or "", stderr=completed.stderr or "", returncode=0)


# ---------------------------------------------------------------------------
# Parsing helpers
# ---------------------------------------------------------------------------

_CREDIT_RE = re.compile(
    # Match either "cost: 80" / "credits: 80" (keyword then number) OR
    # "80 credits" (number then keyword).
    r"(?:\b(?:cost|credits?)[^\d\n]{0,40}?(\d+)\b)|(?:\b(\d+)\s*credits?\b)",
    re.IGNORECASE,
)
_URL_RE = re.compile(r"https?://[^\s\"'<>]+", re.IGNORECASE)
_JOB_ID_RE = re.compile(r"\b(?:job[_ -]?id|job)[\s:=]+([A-Za-z0-9_-]{4,})", re.IGNORECASE)
_SOUL_ID_RE = re.compile(r"\b(?:soul[_ -]?id|id)[\s:=]+([A-Za-z0-9_-]{4,})", re.IGNORECASE)


def _try_parse_json(stdout: str) -> Optional[dict[str, Any]]:
    """Best-effort JSON parse. Returns None if stdout isn't JSON."""
    stdout = stdout.strip()
    if not stdout:
        return None
    if not (stdout.startswith("{") or stdout.startswith("[")):
        return None
    try:
        parsed = json.loads(stdout)
    except json.JSONDecodeError:
        return None
    return parsed if isinstance(parsed, dict) else None


def _parse_credits(stdout: str) -> int:
    """Extract integer credit count from `generate cost` output.

    Prefers JSON parse if available (`{"cost": 80, ...}` or `{"credits": 80}`).
    Falls back to regex.
    """
    js = _try_parse_json(stdout)
    if js:
        for key in ("cost", "credits", "credit_cost", "total"):
            v = js.get(key)
            if isinstance(v, (int, float)):
                return int(v)
    m = _CREDIT_RE.search(stdout)
    if m:
        # Group 1 = "cost: N" form, group 2 = "N credits" form. Exactly one matches.
        return int(m.group(1) or m.group(2))
    raise HiggsfieldCliError(f"could not parse credit cost from CLI output: {stdout[:500]!r}")


def _parse_output_url(stdout: str) -> str:
    """Extract the rendered video / image URL from `generate create --wait` output."""
    js = _try_parse_json(stdout)
    if js:
        for key in ("output_url", "url", "video_url", "image_url"):
            v = js.get(key)
            if isinstance(v, str) and v.startswith(("http://", "https://")):
                return v
    m = _URL_RE.search(stdout)
    if not m:
        raise HiggsfieldCliError(f"could not parse output URL from CLI output: {stdout[:500]!r}")
    return m.group(0)


def _parse_job_id(stdout: str) -> Optional[str]:
    js = _try_parse_json(stdout)
    if js:
        for key in ("job_id", "id", "task_id"):
            v = js.get(key)
            if isinstance(v, str) and v:
                return v
    m = _JOB_ID_RE.search(stdout)
    return m.group(1) if m else None


def _parse_soul_id(stdout: str) -> str:
    js = _try_parse_json(stdout)
    if js:
        for key in ("soul_id", "id"):
            v = js.get(key)
            if isinstance(v, str) and v:
                return v
    m = _SOUL_ID_RE.search(stdout)
    if not m:
        raise HiggsfieldCliError(f"could not parse soul_id from CLI output: {stdout[:500]!r}")
    return m.group(1)


# ---------------------------------------------------------------------------
# High-level operations (used by the agent / tools / worker)
# ---------------------------------------------------------------------------


def cost_video(
    *,
    model: str,
    prompt: str,
    aspect_ratio: str = "9:16",
    duration: int = 8,
    quality: str = "basic",
    image_path: Optional[str] = None,
    soul_id: Optional[str] = None,
) -> int:
    """Return the credit cost for a `generate create` invocation. Never spends credits."""
    args = [
        "generate",
        "cost",
        model,
        "--prompt",
        prompt,
        "--aspect_ratio",
        aspect_ratio,
        "--duration",
        str(duration),
        *_quality_args(model, quality),
    ]
    if image_path:
        args.extend(["--image", image_path])
    if soul_id:
        args.extend(["--soul-id", soul_id])
    result = _run_cli(args, timeout=_COST_TIMEOUT_SECONDS)
    return _calibrated_credits(model, _parse_credits(result.stdout))


@dataclass(frozen=True)
class VideoRenderResult:
    output_url: str
    job_id: Optional[str]
    raw_stdout: str


def create_video(
    *,
    model: str,
    prompt: str,
    aspect_ratio: str = "9:16",
    duration: int = 8,
    quality: str = "basic",
    image_path: Optional[str] = None,
    soul_id: Optional[str] = None,
    wait_timeout_minutes: int = 20,
) -> VideoRenderResult:
    """Generate a video and block until completion. Spends real credits."""
    args = [
        "generate",
        "create",
        model,
        "--prompt",
        prompt,
        "--aspect_ratio",
        aspect_ratio,
        "--duration",
        str(duration),
        *_quality_args(model, quality),
        "--wait",
        "--wait-timeout",
        f"{wait_timeout_minutes}m",
    ]
    if image_path:
        args.extend(["--image", image_path])
    if soul_id:
        args.extend(["--soul-id", soul_id])
    result = _run_cli(args, timeout=_DEFAULT_CMD_TIMEOUT_SECONDS)
    return VideoRenderResult(
        output_url=_parse_output_url(result.stdout),
        job_id=_parse_job_id(result.stdout),
        raw_stdout=result.stdout,
    )


def create_soul_id(*, display_name: str, image_paths: Sequence[str]) -> str:
    """Train a Soul ID from local image paths. Returns the new `soul_id`.

    Note: this only KICKS OFF training. Use `wait_soul_id()` to block until ready.
    """
    if len(image_paths) < 5:
        raise HiggsfieldCliError("Soul ID training requires at least 5 image paths")
    args = ["soul-id", "create", "--name", display_name, "--soul-2"]
    for p in image_paths:
        args.extend(["--image", p])
    result = _run_cli(args, timeout=_DEFAULT_CMD_TIMEOUT_SECONDS)
    return _parse_soul_id(result.stdout)


def wait_soul_id(*, soul_id: str, timeout_minutes: int = 30) -> None:
    """Block until a Soul ID training job finishes. Raises on failure / timeout."""
    args = ["soul-id", "wait", soul_id, "--timeout", f"{timeout_minutes}m"]
    _run_cli(args, timeout=timeout_minutes * 60 + 60)


def list_models(*, kind: str = "video") -> str:
    """`higgsfield model list --video|--image`. Useful for diagnostics. Returns raw stdout."""
    if kind not in ("video", "image"):
        raise ValueError("kind must be 'video' or 'image'")
    result = _run_cli(["model", "list", f"--{kind}"], timeout=_COST_TIMEOUT_SECONDS)
    return result.stdout


def account_status() -> dict[str, Any]:
    """Return parsed account status (credit balance, plan, email)."""
    result = _run_cli(["account", "status", "--json"], timeout=_COST_TIMEOUT_SECONDS)
    js = _try_parse_json(result.stdout)
    if js is None:
        raise HiggsfieldCliError(f"account status returned non-JSON output: {result.stdout[:500]!r}")
    return js


# ---------------------------------------------------------------------------
# Image download (for image-to-video — CLI requires local paths)
# ---------------------------------------------------------------------------


def download_to_tempfile(url: str, *, suffix: str = ".png", timeout_seconds: int = 30) -> str:
    """Download a public URL to a temp file and return the local path.

    Used by both video tools (image-to-video) and Soul ID training (headshots).
    Caller is responsible for cleaning up via `cleanup_tempfile()` when done.
    """
    import urllib.request

    if not url.startswith(("http://", "https://")):
        raise HiggsfieldCliError(f"refusing to download non-http URL: {url!r}")

    fd, path = tempfile.mkstemp(prefix="hf_", suffix=suffix)
    os.close(fd)
    try:
        with urllib.request.urlopen(url, timeout=timeout_seconds) as resp:  # noqa: S310 (validated above)
            content_type = resp.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                logger.warning("higgsfield_image_download_unexpected_content_type", url=url, content_type=content_type)
            with open(path, "wb") as f:
                f.write(resp.read())
    except Exception as exc:
        os.unlink(path)
        raise HiggsfieldCliError(f"failed to download {url!r}: {exc}") from exc
    return path


def cleanup_tempfile(path: str) -> None:
    """Best-effort delete of a temp file. Never raises."""
    try:
        if path and os.path.exists(path):
            os.unlink(path)
    except OSError as exc:
        logger.warning("higgsfield_tempfile_cleanup_failed", path=path, error=str(exc))
