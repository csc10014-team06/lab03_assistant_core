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


def test_lost_card_fee_missing_information(service):
    """A card replacement fee is not a tuition calculation."""
    response = service.handle(
        Message(text="How much is the fee to replace a lost student card?")
    )
    answer = response.answer.lower()

    assert "how many credits" not in answer
    assert "fee" in answer
    assert "student affairs" in answer
    assert "i.102" in answer
    assert "cannot confirm" in answer


def test_lost_card_documents_missing_information(service):
    """Missing document requirements must be acknowledged."""
    response = service.handle(
        Message(
            text="What documents do I need to bring to replace a lost student card?"
        )
    )
    answer = response.answer.lower()

    assert "documents" in answer
    assert "cannot confirm" in answer
    assert "student affairs" in answer
    assert "i.102" in answer


def test_fee_sponsorship_not_tuition_calculation(service):
    """Sponsorship questions must not trigger tuition calculation."""
    response = service.handle(Message(text="fees sponsor"))
    answer = response.answer.lower()

    assert "how many credits" not in answer
    assert "sponsor" in answer
    assert "cannot confirm" in answer
    assert "training office" in answer
    assert "i.101" in answer
