# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | | prompt injection / privacy / out-of-scope / malformed input / unavailable service / wrong answer / UI | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| M1-1 | Retake credits written as a word (e.g. `"two retakes"`) are ignored by `parse_credits`, returning `8,100,000 VND` instead of `9,450,000 VND` (`BUG-7`). | wrong answer | truyen_lp | major | M1: Support English number words `"zero"` and `"one"`–`"ten"` for retakes in `tools.py` (`parse_credits`). | `tests/test_my_regressions.py::test_retake_number_as_word` |

At least **3 mitigations** must be implemented and tested.
