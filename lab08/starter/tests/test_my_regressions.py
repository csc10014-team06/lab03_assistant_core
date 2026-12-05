"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from assistant_core.models import Message


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer


# def test_<your_bug_1>(...):
# def test_<your_bug_2>(...):
# def test_<your_bug_3>(...):


def test_retake_number_as_word(service):
    """BUG-7 (M1): retake counts written as English words must not be silently ignored."""
    resp = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "9,450,000" in resp.answer
    assert "8,100,000" not in resp.answer
