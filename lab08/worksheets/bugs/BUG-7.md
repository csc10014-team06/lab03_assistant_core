# BUG-7: Retake credits written as an English word are ignored

**Found by:** truyen_lp (Team 06)   **Date:** 2026-12-05   **Severity:** major
**Where:** AI / data (`lab08/starter/src/assistant_core/tools.py`, `parse_credits`)

## Steps to reproduce
1. `cd lab08/starter`
2. Run `LLM_PROVIDER=stub python -m assistant_core "tuition for 18 credits and two retakes"`

## Expected
The assistant parses `credits = 18` and `retake = 2`, returning `Your tuition is 9,450,000 VND.` (`18 * 450,000 + 2 * 450,000 * 1.5`).

## Actual (paste the exact output or error)
```text
{"level": "INFO", "logger": "assistant_core", "msg": "handled", "intent": "fee", "latency_ms": 0.3, "session": "local", "degraded": false}
Your tuition is 8,100,000 VND.
```

## Evidence
- Failing regression test before fix: `tests/test_my_regressions.py::test_retake_number_as_word` (`AssertionError: assert '9,450,000' in 'Your tuition is 8,100,000 VND.'`).
- Failing unit tests before fix: `tests/test_tools.py::test_parse_retake_word_numbers[one-1]` through `[ten-10]` and `test_parse_retake_word_case_and_same_credit_value`.

## Cause (after investigation)
`parse_credits` in `lab08/starter/src/assistant_core/tools.py` matched retake credits with `re.search(r"(\d+)\s*retake", text)`, which only recognized ASCII digits (`\d+`). Word numbers such as `"two"` were skipped, causing `retake_n` to default to `0` and producing an under-quoted tuition total.

## Fix (commit / PR link) and regression test name
- **Team decision:** Support English number words `"one"`…`"ten"` (and `"zero"`) before `retake` in `parse_credits`, case-insensitively with word boundaries (`\b`), while only removing matched digit tokens from `others`.
- **Branch / PR:** `lab8/team-m1-bug7` (pending PR)
- **Regression test:** `tests/test_my_regressions.py::test_retake_number_as_word`
