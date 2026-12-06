"""Lab 5 AI-assisted add_student function under H1 edge-case tests."""

import sqlite3


def add_student(con: sqlite3.Connection, name: str, year: int, program: str) -> int:
    """Validate and insert a student, returning the new id."""
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not name.strip():
        raise ValueError("name must not be empty")
    if type(year) is not int:
        raise TypeError("year must be an integer")
    if not 1 <= year <= 4:
        raise ValueError("year must be between 1 and 4")
    if not isinstance(program, str):
        raise TypeError("program must be a string")
    if not program.strip():
        raise ValueError("program must not be empty")

    cur = con.execute(
        "INSERT INTO students (name, year, program) VALUES (?, ?, ?)",
        (name.strip(), year, program.strip()),
    )
    con.commit()
    return int(cur.lastrowid)
