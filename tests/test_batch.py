from __future__ import annotations

import pytest


def test_batch_requires_body(load_lab_module, invoke_main):
    batch = load_lab_module("batch")

    with pytest.raises(SystemExit) as exc_info:
        invoke_main(batch, ["--hook", "A hook"])

    assert exc_info.value.code == 2


def test_batch_reads_inline_and_file_hooks(load_lab_module, monkeypatch, tmp_path):
    batch = load_lab_module("batch")
    hooks_file = tmp_path / "hooks.txt"
    hooks_file.write_text("# Comment\nFile hook\n\nSecond file hook\n")

    args = type("Args", (), {"hook": ["Inline hook"], "hooks_file": str(hooks_file)})()

    assert batch._read_hooks(args) == ["Inline hook", "File hook", "Second file hook"]


def test_batch_quotes_all_variants_and_stops_above_cap(load_lab_module, invoke_main, monkeypatch, tmp_path, capsys):
    batch = load_lab_module("batch")
    monkeypatch.setattr(batch, "GALLERY", tmp_path / "gallery")
    quote_prompts: list[str] = []

    def quote(**kwargs: object) -> int:
        quote_prompts.append(str(kwargs["prompt"]))
        return 12

    def generation_is_forbidden(**_kwargs: object) -> object:
        raise AssertionError("over-cap batch must not create videos")

    monkeypatch.setattr(batch.higgsfield_cli, "cost_video", quote)
    monkeypatch.setattr(batch.higgsfield_cli, "create_video", generation_is_forbidden)

    result = invoke_main(
        batch,
        [
            "--body",
            "same body",
            "--hook",
            "First hook",
            "--hook",
            "Second hook",
            "--max-batch-cost",
            "20",
            "--yes",
        ],
    )

    captured = capsys.readouterr()
    assert result == 1
    assert quote_prompts == ["First hook. same body", "Second hook. same body"]
    assert "total: 24 credits across 2 renders" in captured.out
    assert "24 > --max-batch-cost 20" in captured.out
    assert not (tmp_path / "gallery").exists()
