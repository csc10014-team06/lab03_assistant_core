"""Lab 8 H1 — prove it, or replace it (nhat_npm).

Function under test: add_student
Where it lives: h1_utils.py, function add_student
Written by AI: OpenAI Codex assisted with this function in Lab 5 (see docs/ai-use-log.md)
Result: rewritten with input validation after six edge cases failed against the original.

These tests cover empty input, zero and very large values, Vietnamese text, and wrong types.
"""

import sqlite3

import pytest

from h1_utils import add_student


@pytest.fixture
def con():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT NOT NULL, year INTEGER NOT NULL, program TEXT NOT NULL)"
    )
    yield connection
    connection.close()


def test_empty_name_is_rejected(con):
    with pytest.raises(ValueError, match="name"):
        add_student(con, "", 1, "CS")


def test_zero_year_is_rejected(con):
    with pytest.raises(ValueError, match="year"):
        add_student(con, "An", 0, "CS")


def test_very_large_year_is_rejected(con):
    with pytest.raises(ValueError, match="year"):
        add_student(con, "An", 10**100, "CS")


def test_vietnamese_name_is_preserved(con):
    add_student(con, "Nguyễn Thị Ánh", 1, "CS")
    row = con.execute("SELECT name FROM students").fetchone()
    assert row == ("Nguyễn Thị Ánh",)


@pytest.mark.parametrize(
    ("name", "year", "program"),
    [(123, 1, "CS"), ("An", "1", "CS"), ("An", 1, 5)],
)
def test_wrong_input_types_are_rejected(con, name, year, program):
    with pytest.raises(TypeError):
        add_student(con, name, year, program)
