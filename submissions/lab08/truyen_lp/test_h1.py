"""Lab 8 H1 — prove it, or replace it (truyen_lp).

Function under test: average_grade
Where it lives: submissions/lab08/truyen_lp/h1_function.py (from submissions/lab05/truyen_lp/school_repo.py)
Written by AI: Antigravity (Gemini 4 Hydrogen), Lab 5 (docs/ai-use-log.md)
Result: fixed: original average_grade silently returned None for code=None and raised AttributeError for non-Connection
    con; added isinstance checks raising TypeError so all 6 edge-case tests pass.

Write at least five tests. Cover edge cases: empty input, zero, very large values, Vietnamese text, wrong types.
If a test fails, fix the function (or rewrite it yourself) and keep the test. Run from this folder with the Lab 8 venv:
    pytest -q test_h1.py
"""

from __future__ import annotations

import sqlite3

import pytest
from h1_function import average_grade


@pytest.fixture
def con():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE enrollments (course_code TEXT NOT NULL, grade REAL)")
    yield conn
    conn.close()


def test_average_grade_empty_input(con):
    assert average_grade(con, "") is None
    assert average_grade(con, "CSC10014") is None


def test_average_grade_zero(con):
    con.executemany("INSERT INTO enrollments VALUES (?, ?)", [("CSC10014", 0.0), ("CSC10014", 0.0)])
    result = average_grade(con, "CSC10014")
    assert result == 0.0 and result is not None


def test_average_grade_very_large_values(con):
    con.executemany("INSERT INTO enrollments VALUES (?, ?)", [("BIG101", 1e12), ("BIG101", 2e12)])
    assert average_grade(con, "BIG101") == 1_500_000_000_000.0


def test_average_grade_vietnamese_text(con):
    code = "NHẬP-MÔN-101 — Tiếng Việt"
    con.executemany("INSERT INTO enrollments VALUES (?, ?)", [(code, 8.5), (code, 9.0)])
    assert average_grade(con, code) == 8.75


def test_average_grade_wrong_course_code_type(con):
    with pytest.raises(TypeError):
        average_grade(con, None)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        average_grade(con, 123)  # type: ignore[arg-type]


def test_average_grade_wrong_connection_type():
    with pytest.raises(TypeError):
        average_grade("not_a_connection", "CSC10014")  # type: ignore[arg-type]
