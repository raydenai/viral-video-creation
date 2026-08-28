from __future__ import annotations

import shutil
from pathlib import Path


def test_gallery_index_writes_html_from_render_json_fixtures(
    load_lab_module, invoke_main, monkeypatch, tmp_path, capsys
):
    gallery_index = load_lab_module("gallery_index")
    fixture_gallery = Path(__file__).parent / "fixtures" / "rated_gallery"
    gallery = tmp_path / "gallery"
    shutil.copytree(fixture_gallery, gallery)
    index_html = gallery / "index.html"

    monkeypatch.setattr(gallery_index, "GALLERY", gallery)
    monkeypatch.setattr(gallery_index, "INDEX_HTML", index_html)

    result = invoke_main(gallery_index, [])

    captured = capsys.readouterr()
    page = index_html.read_text()
    assert result == 0
    assert f"✓ {index_html} (3 renders, 37 cr, avg ★ 4.00)" in captured.out
    assert "3 renders · 37 credits spent · 3 rated · avg ★ 4.00" in page
    assert page.index("render-003") < page.index("render-002") < page.index("render-001")
    assert "★★★★★" in page
    assert "★★★☆☆" in page
    assert 'href="https://example.invalid/render-001.mp4"' in page
    assert "watch on higgsfield ↗" in page
    assert "thumbstop 42%" in page
    assert "hold@15s 73%" in page
    assert "vbench 4.4/5 (5/5 axes)" in page


def test_gallery_index_empty_gallery_shows_empty_state(load_lab_module, invoke_main, monkeypatch, tmp_path):
    gallery_index = load_lab_module("gallery_index")
    gallery = tmp_path / "gallery"
    gallery.mkdir()
    index_html = gallery / "index.html"
    monkeypatch.setattr(gallery_index, "GALLERY", gallery)
    monkeypatch.setattr(gallery_index, "INDEX_HTML", index_html)

    result = invoke_main(gallery_index, [])

    assert result == 0
    assert "No renders yet. Run <code>lab/render.py</code>." in index_html.read_text()
