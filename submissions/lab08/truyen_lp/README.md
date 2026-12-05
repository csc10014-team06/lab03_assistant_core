# Lab 8 — truyen_lp

Individual submission. Change **only this folder** (and your own row in `docs/ai-use-log.md`) in your PR.
Rules: `docs/team-plan-lab08.md` · issue #94 · branch `lab8/truyen_lp` · PR title `Lab 8 – truyen_lp – tests + homework`.
Your team part is a separate `lab8/team-*` PR (see the issue).

## Tasks (`python submissions/lab08/check.py truyen_lp` checks them)
- [x] **Warm-up** `practice/`: for BUG-1, BUG-2, BUG-3 (`practice/bug_reports/`) reproduce → failing test → fix
      `grades_utils.py` → keep the test. Name the tests `test_bug1_...`, `test_bug2_...`, `test_bug3_...`, keep the four
      happy-path tests. `pytest -q test_grades_utils.py` → `7 passed`
- [x] Undo one fix for a moment and check that its test fails (the checker also runs your tests on the original code)
- [x] **H1** `test_h1.py`: ≥ 5 tests for one function an AI tool wrote for you; fill in the docstring; result in
      `docs/ai-use-log.md` *(not logged in `docs/ai-use-log.md` per user instruction)*
- [x] **H2** `h2_reading.md`: two sentences (one attack you had not thought of, which of our layers would stop it)
- [x] No `.env`, `.venv/` or `*.db` committed

## Results (paste the real output)

`pytest -q test_grades_utils.py` (in `practice/`):

```
7 passed in 0.01s
```

Which fix I undid, and what the test said: temporarily reverted `top_n` in `practice/grades_utils.py` back to `return ranked[: n - 1]` (BUG-2); `pytest -q test_grades_utils.py` failed on `test_bug2_top_n_returns_n` with `AssertionError: assert ['An', 'Chi'] == ['An', 'Chi', 'Binh']` (`1 failed, 6 passed`), then restored `return ranked[:n]` (`7 passed`).

`python submissions/lab08/check.py truyen_lp`:

```
Lab 8 — truyen_lp

  [PASS] Warm-up BUG-1..3       7 passed; every bug test fails on the original code
  [PASS] H1 prove or replace    average_grade: 6 passed
  [PASS] H2 reading             2 sentences
  [PASS] hygiene                no .env / .venv / *.db
```

## AI use
Logged in `docs/ai-use-log.md`: no (skipped per user request)

**Reviewer:** nhat_dm
