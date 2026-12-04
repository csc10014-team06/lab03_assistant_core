# Lab 8 — long_th

Individual submission. Change **only this folder** (and your own row in `docs/ai-use-log.md`) in your PR.
Rules: `docs/team-plan-lab08.md` · issue #92 · branch `lab8/long_th` · PR title `Lab 8 – long_th – tests + homework`.
Your team part is a separate `lab8/team-*` PR (see the issue).

## Tasks (`python submissions/lab08/check.py long_th` checks them)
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
7 passed in 0.01s
```

Which fix I undid, and what the test said: on the original code all three bug tests fail (`ZeroDivisionError` for BUG-1, wrong length for BUG-2, shared book for BUG-3); `check.py` runs this automatically.

`python submissions/lab08/check.py long_th`:

```
[PASS] Warm-up BUG-1..3       7 passed; every bug test fails on the original code
[PASS] H1 prove or replace    parse_credits(text): 6 passed
[PASS] H2 reading
[PASS] hygiene
```

## AI use
Logged in `docs/ai-use-log.md`: yes

**Reviewer:** truyen_lp
