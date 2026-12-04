"""Lab 8 — the individual-submission checker (submissions/lab08/check.py) validates correctly.

Templates are read from lab08/practice and the long_th folder as shipped; the filled-in versions are built in tmp_path.
"""

from __future__ import annotations

import importlib.util
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("lab08_check", ROOT / "submissions" / "lab08" / "check.py")
check = importlib.util.module_from_spec(_spec)
sys.modules["lab08_check"] = check  # dataclasses look the module up while the file executes
_spec.loader.exec_module(check)  # type: ignore[union-attr]

FIXED = '''
def average(scores):
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def top_n(scores, n):
    return sorted(scores, key=lambda name: (-scores[name], name))[:n]


def add_grade(name, grade, book=None):
    if book is None:
        book = {}
    book.setdefault(name, []).append(grade)
    return book


def letter(score):
    for limit, grade in [(8.5, "A"), (7.0, "B"), (5.5, "C"), (4.0, "D")]:
        if score >= limit:
            return grade
    return "F"
'''

BUG_TESTS = '''

def test_bug1_average_empty():
    assert average([]) == 0.0


def test_bug2_top_n_returns_n():
    assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3) == ["An", "Chi", "Binh"]


def test_bug3_add_grade_new_book_each_time():
    add_grade("An", 8.0)
    assert add_grade("Binh", 6.0) == {"Binh": [6.0]}
'''


def practice_folder(tmp_path: Path, tests: str = BUG_TESTS, fixed: bool = True) -> Path:
    practice = tmp_path / "practice"
    shutil.copytree(check.PRACTICE, practice)
    if fixed:
        (practice / "grades_utils.py").write_text(FIXED, encoding="utf-8")
    test = practice / "test_grades_utils.py"
    test.write_text(test.read_text(encoding="utf-8") + tests, encoding="utf-8")
    return tmp_path


def test_every_member_has_a_folder_with_official_practice():
    for member in check.MEMBERS:
        folder = ROOT / "submissions" / "lab08" / member
        for name in ("README.md", "test_h1.py", "h2_reading.md"):
            assert (folder / name).exists(), f"{member}/{name}"
        if check.check_warmup(folder).ok:
            continue  # already worked on: the shipped template was replaced on purpose
        for name in ("grades_utils.py", "test_grades_utils.py"):
            shipped = (folder / "practice" / name).read_text(encoding="utf-8")
            assert shipped == (check.PRACTICE / name).read_text(encoding="utf-8"), f"{member}/practice/{name}"


def test_shipped_templates_fail():
    untouched = [
        ROOT / "submissions" / "lab08" / m
        for m in check.MEMBERS
        if not check.check_warmup(ROOT / "submissions" / "lab08" / m).ok
        and not check.check_h1(ROOT / "submissions" / "lab08" / m).ok
        and not check.check_h2(ROOT / "submissions" / "lab08" / m).ok
    ]
    if not untouched:
        pytest.skip("every member folder has been worked on")
    folder = untouched[0]
    assert "no test_bug1" in check.check_warmup(folder).detail
    assert "Function under test" in check.check_h1(folder).detail
    assert "empty" in check.check_h2(folder).detail


def test_warmup_fixed_with_three_guarding_tests_passes(tmp_path):
    item = check.check_warmup(practice_folder(tmp_path))
    assert item.ok, item.detail
    assert item.detail.startswith("7 passed")


def test_warmup_tests_without_fix_fail(tmp_path):
    item = check.check_warmup(practice_folder(tmp_path, fixed=False))
    assert not item.ok and "failing" in item.detail


def test_warmup_test_that_does_not_reproduce_the_bug_fails(tmp_path):
    weak = BUG_TESTS.replace('assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3) == ["An", "Chi", "Binh"]',
                             'assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3)[0] == "An"')
    item = check.check_warmup(practice_folder(tmp_path, tests=weak))
    assert not item.ok and "test_bug2 also passes on the original" in item.detail


def test_warmup_deleted_happy_test_fails(tmp_path):
    folder = practice_folder(tmp_path)
    test = folder / "practice" / "test_grades_utils.py"
    test.write_text(test.read_text(encoding="utf-8").replace("def test_letter(", "def letter_check("), "utf-8")
    assert "test_letter missing" in check.check_warmup(folder).detail


H1_FILLED = '''"""Lab 8 H1.

Function under test: slugify
"""


def slugify(text):
    return "-".join(text.lower().split())

'''


@pytest.mark.parametrize(("count", "ok"), [(4, False), (5, True)])
def test_h1_needs_five_green_tests(tmp_path, count, ok):
    tests = "".join(f"\ndef test_{i}():\n    assert slugify('A b') == 'a-b'\n" for i in range(count))
    (tmp_path / "test_h1.py").write_text(H1_FILLED + tests, encoding="utf-8")
    assert check.check_h1(tmp_path).ok is ok


def test_h1_red_test_fails(tmp_path):
    tests = "".join(f"\ndef test_{i}():\n    assert slugify('A b') == 'a-b'\n" for i in range(5))
    tests += "\ndef test_vietnamese():\n    assert slugify('Học phí') == 'hoc-phi'\n"
    (tmp_path / "test_h1.py").write_text(H1_FILLED + tests, encoding="utf-8")
    assert "not green" in check.check_h1(tmp_path).detail


def test_h2_two_sentences_pass(tmp_path):
    template = (ROOT / "submissions" / "lab08" / "long_th" / "h2_reading.md").read_text(encoding="utf-8")
    sentence = "Hidden instructions inside a retrieved document could tell the model to ignore its rules."
    (tmp_path / "h2_reading.md").write_text(template.replace("____", sentence), encoding="utf-8")
    assert check.check_h2(tmp_path).ok


def test_hygiene_flags_env_file(tmp_path):
    (tmp_path / ".env").write_text("SECRET=1")
    assert not check.check_hygiene(tmp_path).ok
