"""Lab 8 H1 — prove it, or replace it (vy_th).

Function under test: load_handbook()
Where it lives: assistant_core/data_loader.py (Lab 3). Copied unchanged into h1_function.py for isolated testing.
Written by AI: ChatGPT, Lab 3, 2026-10-26.
Reference: docs/ai-use-log.md, vy_th, Session 1.
Result: All five tests passed as written (5 passed in 0.03s). No implementation changes were needed.

Edge cases covered: empty input, zero ID, 10,000 records, Vietnamese text, and invalid field types.
"""

import json

import pytest

from h1_function import DataLoadError, Rule, load_handbook


def test_empty_input(tmp_path):
    path = tmp_path / "handbook.json"
    path.write_text("[]", encoding="utf-8")

    assert load_handbook(path) == []


def test_zero_id(tmp_path):
    path = tmp_path / "handbook.json"
    data = [{"id": 0, "title": "Rule", "text": "Example"}]
    path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(DataLoadError, match="invalid or empty id"):
        load_handbook(path)


def test_very_large_values(tmp_path):
    path = tmp_path / "handbook.json"
    data = [{"id": str(i), "title": "Rule", "text": "Example"}
            for i in range(10_000)
            ]
    path.write_text(json.dumps(data), encoding="utf-8")

    rules = load_handbook(path)

    assert len(rules) == 10_000
    assert rules[0] == Rule("0", "Rule", "Example")
    assert rules[-1] == Rule("9999", "Rule", "Example")


def test_vietnamese_text(tmp_path):
    path = tmp_path / "handbook.json"
    data = [{
        "id": "R1",
        "title": "Đăng ký khóa luận",
        "text": "Sinh viên cần tích lũy đủ 120 tín chỉ.",
    }]
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8",)

    assert load_handbook(path) == [Rule("R1", "Đăng ký khóa luận", "Sinh viên cần tích lũy đủ 120 tín chỉ.",)]


def test_wrong_types(tmp_path):
    path = tmp_path / "handbook.json"
    data = [{"id": "R1", "title": "Rule", "text": ["Example"]}]
    path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(DataLoadError, match="invalid or empty text"):
        load_handbook(path)
