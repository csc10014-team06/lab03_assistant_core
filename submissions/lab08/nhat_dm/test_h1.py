"""Lab 8 H1 — prove it, or replace it (nhat_dm).

Function under test: search
Where it lives: submissions/lab06/nhat_dm/mini_search.py::search (copied to h1_function.py)
Written by AI: Antigravity (Lab 6, docs/ai-use-log.md)
Result: fixed: added validation for k <= 0 (negative k previously sliced [:-1]) and explicit TypeError checks for wrong input types

Write at least five tests. Cover edge cases: empty input, zero, very large values, Vietnamese text, wrong types.
If a test fails, fix the function (or rewrite it yourself) and keep the test. Run from this folder with the Lab 8 venv:
    pytest -q test_h1.py
"""

import pytest
from h1_function import DOCS, build_index, search

INDEX = build_index(DOCS)


def test_search_empty_input():
    assert search(INDEX, "") == []
    assert search({}, "thesis credits") == []


def test_search_zero_and_negative_k():
    assert search(INDEX, "thesis credits", k=0) == []
    assert search(INDEX, "thesis credits", k=-1) == []


def test_search_very_large_values():
    results = search(INDEX, "credits", k=10**9)
    assert results == [("D1", 1), ("D2", 1)]
    long_query = " ".join(["credits"] * 5000)
    assert search(INDEX, long_query, k=1) == [("D1", 5000)]


def test_search_vietnamese_text():
    vn_docs = {
        "V1": "Sinh viên đăng ký học phần tại phòng Đào tạo.",
        "V2": "Học phí tín chỉ học lại gấp 1.5 lần.",
    }
    vn_index = build_index(vn_docs)
    assert search(vn_index, "đăng ký học phần", k=2) == [("V1", 4), ("V2", 1)]
    assert search(INDEX, "đăng ký học phần", k=2) == []


def test_search_wrong_types():
    with pytest.raises(TypeError):
        search(INDEX, None)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        search(None, "credits")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        search(INDEX, "credits", k="2")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        search(INDEX, "credits", k=True)
