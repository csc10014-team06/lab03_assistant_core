"""Lab 8 H1 — prove it, or replace it (han_htg).

Function under test: search_chunks
Where it lives: submissions/lab08/han_htg/h1_function.py (copied from Lab 6 mini_search.py)
Written by AI: Gemini, Week 6 (Session 5 in docs/ai-use-log.md)
Result: fixed: added explicit isinstance type guards for query/top_k and top_k <= 0 handling; all 6 tests pass

Write at least five tests. Cover edge cases: empty input, zero, very large values, Vietnamese text, wrong types.
If a test fails, fix the function (or rewrite it yourself) and keep the test. Run from this folder with the Lab 8 venv:
    pytest -q test_h1.py
"""
import pytest
from h1_function import search_chunks

SAMPLE_CHUNKS = {
    "H26#1": "Đăng ký học phần và học phí tín chỉ học kỳ 1",
    "S26#3": "Cấp lại thẻ sinh viên bị mất tại phòng công tác sinh viên",
}


def test_search_chunks_empty_input():
    assert search_chunks("", SAMPLE_CHUNKS) == []
    assert search_chunks("học phí", {}) == []


def test_search_chunks_zero_top_k():
    assert search_chunks("học phí", SAMPLE_CHUNKS, top_k=0) == []


def test_search_chunks_very_large_values():
    huge_query = "học phí " * 100_000
    res = search_chunks(huge_query, SAMPLE_CHUNKS, top_k=10**9)
    assert res == [("H26#1", 2)]


def test_search_chunks_vietnamese_text():
    res = search_chunks("thẻ sinh viên bị mất", SAMPLE_CHUNKS, top_k=2)
    assert res[0][0] == "S26#3"
    assert res[0][1] == 5


def test_search_chunks_wrong_types():
    with pytest.raises(TypeError):
        search_chunks(None, SAMPLE_CHUNKS)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        search_chunks("học phí", SAMPLE_CHUNKS, top_k="3")  # type: ignore[arg-type]


def test_search_chunks_negative_top_k():
    assert search_chunks("học phí", SAMPLE_CHUNKS, top_k=-5) == []