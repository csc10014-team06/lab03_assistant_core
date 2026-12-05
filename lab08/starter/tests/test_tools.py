import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits, tuition


def test_parse_with_retake():
    assert parse_credits("tuition for 18 credits and 2 retake") == (18, 2)


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("zero", 0),
        ("one", 1),
        ("two", 2),
        ("three", 3),
        ("four", 4),
        ("five", 5),
        ("six", 6),
        ("seven", 7),
        ("eight", 8),
        ("nine", 9),
        ("ten", 10),
    ],
)
def test_parse_retake_word_numbers(word, expected):
    assert parse_credits(f"tuition for 18 credits and {word} retakes") == (18, expected)


def test_parse_retake_word_case_and_same_credit_value():
    assert parse_credits("tuition for 2 credits and TWO retake") == (2, 2)


def test_parse_retake_word_ignores_substring_match():
    assert parse_credits("tuition for 18 credits when someone retakes") == (18, 0)


def test_parse_retake_word_without_main_credits_raises():
    with pytest.raises(InvalidRequest):
        parse_credits("tuition for two retakes")


def test_parse_same_numbers():
    assert parse_credits("fee 2 credits 2 retake") == (2, 2)


def test_parse_missing():
    with pytest.raises(InvalidRequest):
        parse_credits("how much is the fee?")


def test_tuition_value():
    assert tuition(18, 2, 450_000, 1.5, 30) == 9_450_000


@pytest.mark.parametrize("credits", [0, 31])
def test_tuition_out_of_range(credits):
    with pytest.raises(InvalidRequest):
        tuition(credits, 0, 450_000, 1.5, 30)
