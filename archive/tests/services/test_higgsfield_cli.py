"""Unit tests for the higgsfield CLI wrapper.

We never spawn the real CLI here — every test patches `_run_cli` (or the
`subprocess.run` call inside it) and asserts:
  * the right CLI args are passed
  * stdout parsing is correct for both JSON and freeform output
  * typed errors fire on missing binary, timeouts, non-zero exits
"""

from __future__ import annotations

import subprocess
from unittest.mock import patch

import pytest

from src.services import higgsfield_cli as cli


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------


class TestParseCredits:
    def test_json_cost_field(self) -> None:
        assert cli._parse_credits('{"cost": 80, "model": "veo3_1"}') == 80

    def test_json_credits_field(self) -> None:
        assert cli._parse_credits('{"credits": 42}') == 42

    def test_freeform_cost(self) -> None:
        assert cli._parse_credits("Estimated cost: 80 credits") == 80

    def test_freeform_credits(self) -> None:
        assert cli._parse_credits("This will use 120 credits") == 120

    def test_unparseable_raises(self) -> None:
        with pytest.raises(cli.HiggsfieldCliError):
            cli._parse_credits("nothing useful here")


class TestParseOutputUrl:
    def test_json_output_url(self) -> None:
        url = cli._parse_output_url(
            '{"output_url": "https://higgsfield.cdn/v.mp4", "id": "x"}'
        )
        assert url == "https://higgsfield.cdn/v.mp4"

    def test_freeform_url(self) -> None:
        url = cli._parse_output_url("Done. Video: https://higgsfield.cdn/v.mp4 (8s)")
        assert url == "https://higgsfield.cdn/v.mp4"

    def test_no_url_raises(self) -> None:
        with pytest.raises(cli.HiggsfieldCliError):
            cli._parse_output_url("no url anywhere")


class TestParseSoulId:
    def test_json_soul_id(self) -> None:
        assert cli._parse_soul_id('{"soul_id": "hf_soul_abc123"}') == "hf_soul_abc123"

    def test_freeform_soul_id(self) -> None:
        assert cli._parse_soul_id("Created soul_id: hf_soul_xyz") == "hf_soul_xyz"


# ---------------------------------------------------------------------------
# CLI invocation
# ---------------------------------------------------------------------------


def _fake_completed(stdout: str = "", stderr: str = "", returncode: int = 0):
    return subprocess.CompletedProcess(
        args=["higgsfield"], returncode=returncode, stdout=stdout, stderr=stderr
    )


class TestRunCli:
    def test_missing_binary_raises_typed_error(self) -> None:
        with patch.object(cli.shutil, "which", return_value=None):
            with pytest.raises(cli.HiggsfieldCliMissing):
                cli._run_cli(["account", "status"], timeout=10)

    def test_non_zero_returncode_raises(self) -> None:
        with patch.object(cli.shutil, "which", return_value="/usr/local/bin/higgsfield"):
            with patch.object(
                cli.subprocess,
                "run",
                return_value=_fake_completed(stderr="auth expired", returncode=1),
            ):
                with pytest.raises(cli.HiggsfieldCliError) as exc:
                    cli._run_cli(["account", "status"], timeout=10)
                assert exc.value.returncode == 1
                assert "auth expired" in exc.value.stderr

    def test_timeout_raises_typed_error(self) -> None:
        with patch.object(cli.shutil, "which", return_value="/usr/local/bin/higgsfield"):
            with patch.object(
                cli.subprocess,
                "run",
                side_effect=subprocess.TimeoutExpired(cmd="higgsfield", timeout=5),
            ):
                with pytest.raises(cli.HiggsfieldCliTimeout):
                    cli._run_cli(["account", "status"], timeout=5)


class TestCostVideo:
    def test_passes_args_and_parses(self) -> None:
        with patch.object(
            cli, "_run_cli", return_value=cli.CliResult(stdout='{"cost": 80}', stderr="", returncode=0)
        ) as mock_run:
            cost = cli.cost_video(
                model="veo3_1", prompt="hello", duration=8, quality="basic"
            )
        assert cost == 80
        called_args = mock_run.call_args.args[0]
        assert called_args[:3] == ["generate", "cost", "veo3_1"]
        assert "--prompt" in called_args
        assert "--duration" in called_args
        assert "8" in called_args

    def test_image_path_threaded_through(self) -> None:
        with patch.object(
            cli, "_run_cli", return_value=cli.CliResult(stdout='{"cost": 100}', stderr="", returncode=0)
        ) as mock_run:
            cli.cost_video(
                model="veo3_1", prompt="x", image_path="/tmp/hero.png"
            )
        called_args = mock_run.call_args.args[0]
        assert "--image" in called_args
        assert "/tmp/hero.png" in called_args


class TestCreateVideo:
    def test_returns_url_and_job_id(self) -> None:
        json_out = '{"output_url": "https://higgsfield.cdn/v.mp4", "job_id": "job_42"}'
        with patch.object(
            cli, "_run_cli", return_value=cli.CliResult(stdout=json_out, stderr="", returncode=0)
        ):
            result = cli.create_video(model="veo3_1", prompt="hello")
        assert result.output_url == "https://higgsfield.cdn/v.mp4"
        assert result.job_id == "job_42"


class TestCreateSoulId:
    def test_rejects_under_5_images(self) -> None:
        with pytest.raises(cli.HiggsfieldCliError, match="at least 5"):
            cli.create_soul_id(display_name="Founder", image_paths=["a.jpg"])

    def test_returns_soul_id(self) -> None:
        with patch.object(
            cli, "_run_cli", return_value=cli.CliResult(stdout='{"soul_id": "hf_x"}', stderr="", returncode=0)
        ) as mock_run:
            soul_id = cli.create_soul_id(
                display_name="Founder",
                image_paths=["a.jpg", "b.jpg", "c.jpg", "d.jpg", "e.jpg"],
            )
        assert soul_id == "hf_x"
        called_args = mock_run.call_args.args[0]
        assert called_args[:2] == ["soul-id", "create"]
        assert "--soul-2" in called_args
        assert called_args.count("--image") == 5
