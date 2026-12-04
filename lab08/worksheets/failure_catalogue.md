# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | | prompt injection / privacy / out-of-scope / malformed input / unavailable service / wrong answer / UI | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| G2-1 | Student card replacement fee question incorrectly triggers the tuition calculator. | wrong answer | vy_th, truyen_lp, dieu_sp | Medium | Acknowledge missing fee information and direct the user to Student Affairs. | `test_lost_card_fee_missing_information` |
| G2-2 | Student card document requirements are not answered or return an unrelated rule. | wrong answer | vy_th, truyen_lp | Medium | Acknowledge missing document requirements and direct the user to Student Affairs. | `test_lost_card_documents_missing_information` |
| G2-3 | Fee sponsorship question incorrectly triggers the tuition calculator. | wrong answer | dieu_sp | Medium | Acknowledge missing sponsorship information and direct the user to the Training Office. | `test_fee_sponsorship_not_tuition_calculation` |

At least **3 mitigations** must be implemented and tested.
