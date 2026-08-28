from __future__ import annotations


def test_compare_rejects_unknown_model_before_quoting(load_lab_module, invoke_main, monkeypatch, capsys):
    compare = load_lab_module("compare")
    monkeypatch.setattr(
        compare,
        "cost_for",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("unknown model must not be quoted")),
    )

    result = invoke_main(compare, ["--prompt", "offline", "--models", "not-a-model"])

    captured = capsys.readouterr()
    assert result == 2
    assert "unknown model: not-a-model" in captured.err


def test_compare_dry_run_quotes_profiles_and_never_renders(load_lab_module, invoke_main, monkeypatch, capsys):
    compare = load_lab_module("compare")
    quoted: list[tuple[str, str, str, int]] = []

    def quote(profile, *, prompt: str, aspect: str, duration: int) -> int:
        quoted.append((profile.model_id, prompt, aspect, duration))
        return {"veo3_1": 9, "kling3_0": 11}[profile.model_id]

    def render_is_forbidden(*_args: object, **_kwargs: object) -> object:
        raise AssertionError("dry-run must not render")

    monkeypatch.setattr(compare, "cost_for", quote)
    monkeypatch.setattr(compare, "render_for", render_is_forbidden)

    result = invoke_main(
        compare,
        [
            "--prompt",
            "cross-model offline quote",
            "--models",
            "veo3_1",
            "kling3_0",
            "--aspect",
            "1:1",
            "--duration",
            "5",
            "--dry-run",
        ],
    )

    captured = capsys.readouterr()
    assert result == 0
    assert quoted == [
        ("veo3_1", "cross-model offline quote", "1:1", 4),
        ("kling3_0", "cross-model offline quote", "1:1", 5),
    ]
    assert "snapped 5→4s" in captured.out
    assert "total: 20 credits across 2 models" in captured.out
    assert "dry-run — not generating" in captured.out


def test_compare_cost_for_builds_profile_specific_cli_arguments(load_lab_module, monkeypatch):
    compare = load_lab_module("compare")
    calls: list[tuple[list[str], int]] = []

    def offline_cli(args: list[str], *, timeout: int) -> str:
        calls.append((args, timeout))
        return '{"credits": 14}'

    monkeypatch.setattr(compare, "_cli", offline_cli)

    quoted = compare.cost_for(
        compare.MODEL_PROFILES["kling3_0"],
        prompt="offline only",
        aspect="9:16",
        duration=5,
    )

    assert quoted == 14
    assert calls == [
        (
            [
                "generate",
                "cost",
                "kling3_0",
                "--prompt",
                "offline only",
                "--aspect_ratio",
                "9:16",
                "--duration",
                "5",
                "--mode",
                "std",
                "--sound",
                "off",
            ],
            30,
        )
    ]
