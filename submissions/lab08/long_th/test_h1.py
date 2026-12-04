"""H1: tests for an AI-written function: assistant_core.tools.parse_credits.

Function under test: parse_credits(text) -> (credits, retake_credits)
Origin: team code in the Lab 8 starter (tests written with Claude Code, see docs/ai-use-log.md)
Result: 6 tests; the Vietnamese-text and wrong-type cases pass, the "retake credits
written as a word" input is a known gap (BUG-7, M1) so it is pinned as xfail.
"""
import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_happy_path():
    assert parse_credits("fee for 18 credits and 2 retake") == (18, 2)


def test_empty_input_asks_for_credits():
    with pytest.raises(InvalidRequest):
        parse_credits("")


def test_zero_credits_is_parsed_not_validated_here():
    assert parse_credits("0 credits") == (0, 0)


def test_very_large_value_does_not_overflow():
    credits, retake = parse_credits("99999999999999999999 credits")
    assert credits == 99999999999999999999 and retake == 0


def test_vietnamese_text():
    assert parse_credits("học phí 18 tín chỉ") == (18, 0)


def test_wrong_type_raises():
    with pytest.raises((TypeError, AttributeError)):
        parse_credits(None)  # type: ignore[arg-type]


@pytest.mark.xfail(reason="BUG-7: retakes written as a word are ignored (M1)", strict=True)
def test_retake_number_as_word():
    assert parse_credits("18 credits and two retakes") == (18, 2)
