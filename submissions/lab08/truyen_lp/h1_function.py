"""Copied from submissions/lab05/truyen_lp/school_repo.py (Lab 5, D2) for Lab 8 H1 testing."""

from __future__ import annotations

import sqlite3


def average_grade(con: sqlite3.Connection, code: str) -> float | None:
    """Return the rounded average grade for ``code``, or None if ungraded/absent."""
    if not isinstance(con, sqlite3.Connection):
        raise TypeError("con must be a sqlite3.Connection")
    if not isinstance(code, str):
        raise TypeError("code must be a str")
    row = con.execute("SELECT AVG(grade) FROM enrollments WHERE course_code = ?", (code,)).fetchone()
    if row is None or row[0] is None:
        return None
    return round(float(row[0]), 2)
