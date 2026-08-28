from __future__ import annotations

import pytest


def test_render_requires_prompt(load_lab_module, invoke_main, monkeypatch):
    render = load_lab_module("render")
    monkeypatch.setattr(render.higgsfield_cli, "cost_video", lambda **_kwargs: 0)

    with pytest.raises(SystemExit) as exc_info:
        invoke_main(render, [])

    assert exc_info.value.code == 2


def test_render_dry_run_quotes_without_generating(load_lab_module, invoke_main, monkeypatch, tmp_path, capsys):
    render = load_lab_module("render")
    monkeypatch.setattr(render, "GALLERY", tmp_path / "gallery")
    quoted_calls: list[dict[str, object]] = []

    def quote(**kwargs: object) -> int:
        quoted_calls.append(kwargs)
        return 17

    def generation_is_forbidden(**_kwargs: object) -> object:
        raise AssertionError("dry-run must not create a video")

    monkeypatch.setattr(render.higgsfield_cli, "cost_video", quote)
    monkeypatch.setattr(render.higgsfield_cli, "account_status", lambda: {"credits": 100})
    monkeypatch.setattr(render.higgsfield_cli, "create_video", generation_is_forbidden)

    result = invoke_main(
        render,
        [
            "--prompt",
            "offline quotation",
            "--model",
            "veo3_1",
            "--aspect",
            "16:9",
            "--duration",
            "6",
            "--quality",
            "high",
            "--dry-run",
            "--max-cost",
            "20",
        ],
    )

    captured = capsys.readouterr()
    assert result == 0
    assert quoted_calls == [
        {
            "model": "veo3_1",
            "prompt": "offline quotation",
            "aspect_ratio": "16:9",
            "duration": 6,
            "quality": "high",
            "image_path": None,
            "soul_id": None,
        }
    ]
    assert "cost quote: 17 credits" in captured.out
    assert "dry-run — not generating" in captured.out
    assert not (tmp_path / "gallery").exists()


def test_render_stops_when_quote_exceeds_cost_cap(load_lab_module, invoke_main, monkeypatch, tmp_path, capsys):
    render = load_lab_module("render")
    monkeypatch.setattr(render, "GALLERY", tmp_path / "gallery")
    monkeypatch.setattr(render.higgsfield_cli, "cost_video", lambda **_kwargs: 21)
    monkeypatch.setattr(render.higgsfield_cli, "account_status", lambda: {"credits": 100})
    monkeypatch.setattr(
        render.higgsfield_cli,
        "create_video",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("generation must not run")),
    )

    result = invoke_main(
        render,
        ["--prompt", "cap test", "--dry-run", "--max-cost", "20"],
    )

    captured = capsys.readouterr()
    assert result == 1
    assert "cost 21 > --max-cost 20; aborting" in captured.out
