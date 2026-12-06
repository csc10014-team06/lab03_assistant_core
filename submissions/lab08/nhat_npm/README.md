# Lab 8 — nhat_npm

Individual submission. Change **only this folder** (and your own row in `docs/ai-use-log.md`) in your PR.
Rules: `docs/team-plan-lab08.md` · issue #95 · branch `lab8/nhat_npm` · PR title `Lab 8 – nhat_npm – tests + homework`.
Your team part is a separate `lab8/team-*` PR (see the issue).

## Tasks (`python submissions/lab08/check.py nhat_npm` checks them)
- [x] **Warm-up** `practice/`: for BUG-1, BUG-2, BUG-3 (`practice/bug_reports/`) reproduce → failing test → fix
      `grades_utils.py` → keep the test. Name the tests `test_bug1_...`, `test_bug2_...`, `test_bug3_...`, keep the four
      happy-path tests. `pytest -q test_grades_utils.py` → `7 passed`
- [x] Undo one fix for a moment and check that its test fails (the checker also runs your tests on the original code)
- [x] **H1** `test_h1.py`: ≥ 5 tests for one function an AI tool wrote for you; fill in the docstring; result in
      `docs/ai-use-log.md`
- [x] **H2** `h2_reading.md`: two sentences (one attack you had not thought of, which of our layers would stop it)
- [x] No `.env`, `.venv/` or `*.db` committed

## Results (paste the real output)

`pytest -q test_grades_utils.py` (in `practice/`):

```
.......                                                                  [100%]
7 passed
```

Which fix I undid, and what the test said: BUG-2: temporarily changed `return ranked[:n]` back to `return ranked[: n - 1]`; `test_bug2_top_n_returns_n_students` failed (`1 failed, 6 deselected`). I restored the fix afterward.

`python submissions/lab08/check.py nhat_npm`:

```
Lab 8 — nhat_npm
  [PASS] Warm-up BUG-1..3       7 passed; every bug test fails on the original code
  [PASS] H1 prove or replace    add_student: 7 passed
  [PASS] H2 reading             2 sentences
  [PASS] hygiene                no .env / .venv / *.db
```

## AI use
Logged in `docs/ai-use-log.md`: yes

**Reviewer:** dieu_sp
