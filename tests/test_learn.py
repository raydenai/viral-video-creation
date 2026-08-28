from __future__ import annotations

import json
import shutil
from pathlib import Path


def test_learn_writes_winners_json_from_rated_render_fixtures(
    load_lab_module, invoke_main, monkeypatch, tmp_path, capsys
):
    learn = load_lab_module("learn")
    fixture_gallery = Path(__file__).parent / "fixtures" / "rated_gallery"
    gallery = tmp_path / "gallery"
    shutil.copytree(fixture_gallery, gallery)
    db_dir = tmp_path / "db"
    db_out = db_dir / "winners.json"
    report_out = tmp_path / "reports" / "winners.md"

    monkeypatch.setattr(learn, "LAB_ROOT", tmp_path)
    monkeypatch.setattr(learn, "GALLERY", gallery)
    monkeypatch.setattr(learn, "DB_DIR", db_dir)
    monkeypatch.setattr(learn, "WINNERS_JSON", db_out)

    result = invoke_main(
        learn,
        ["--min-rating", "4", "--report-out", str(report_out), "--db-out", str(db_out), "--quiet"],
    )

    captured = capsys.readouterr()
    db = json.loads(db_out.read_text())
    report = report_out.read_text()
    assert result == 0
    assert captured.out == ""
    assert "db: db/winners.json (3 renders, 3 rated)" in captured.err
    assert db["schema_version"] == 3
    assert db["total_renders"] == 3
    assert db["total_cost_credits"] == 37.0
    assert db["rated_count"] == 3
    assert db["winner_threshold"] == 4
    assert db["winners_count"] == 2
    assert db["by_model"]["veo3_1"] == {
        "count": 1,
        "rated": 1,
        "avg_rating": 5.0,
        "win_rate": 1.0,
        "cost_per_winner": 12.0,
    }
    assert db["graduation_candidates"] == [
        {
            "render_id": "render-001",
            "rating": 5,
            "model": "veo3_1",
            "prompt": "POV: the cabinet reveal changes everything",
            "duration": 4,
            "credits_basic": 12,
            "compare_id": "cmp-alpha",
            "batch_id": None,
            "story_id": None,
            "notes": "Strong opening",
            "meta_path": "gallery/2026-05-01/render-001.json",
        }
    ]
    assert db["winning_compares"] == [
        {
            "compare_id": "cmp-alpha",
            "winner_model": "veo3_1",
            "winner_rating": 5,
            "members": [
                {"model": "veo3_1", "rating": 5},
                {"model": "kling3_0", "rating": 3},
            ],
            "prompt": "POV: the cabinet reveal changes everything",
        }
    ]
    assert "## Graduation candidates" in report
    assert "## Cross-model head-to-head" in report


def test_learn_rejects_invalid_minimum_rating(load_lab_module, invoke_main):
    learn = load_lab_module("learn")

    try:
        invoke_main(learn, ["--min-rating", "6", "--quiet"])
    except SystemExit as exc:
        assert exc.code == 2
    else:
        raise AssertionError("invalid --min-rating must be rejected by argparse")
