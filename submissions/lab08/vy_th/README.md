# Lab 8 — vy_th

Individual submission. Change **only this folder** (and your own row in `docs/ai-use-log.md`) in your PR.

Rules: `docs/team-plan-lab08.md` · issue #93 · branch `lab8/vy_th` · PR title `Lab 8 – vy_th – tests + homework`.

Your team part is a separate `lab8/team-*` PR (see the issue).

## Tasks (`python submissions/lab08/check.py vy_th` checks them)

- [x] **Warm-up** `practice/`: reproduced and fixed BUG-1, BUG-2, and BUG-3, added three regression tests, and retained the four happy-path tests.
- [x] Temporarily undid one fix and confirmed that its regression test failed.
- [x] **H1** `test_h1.py`: five edge-case tests for the AI-assisted `load_handbook()` function, completed the docstring, and recorded the result in `docs/ai-use-log.md`.
- [x] **H2** `h2_reading.md`: two sentences on indirect prompt injection and grounding checks.
- [x] No `.env`, `.venv/` or `*.db` committed.

## Results (paste the real output)

`pytest -q test_grades_utils.py` (in `practice/`):

```
7 passed in 0.01s
```

### Which fix I undid, and what the test said

I temporarily reverted the BUG-2 fix from `ranked[:n]` to `ranked[:n - 1]`. The regression test `test_bug2_top_n_returns_n` failed because only two students were returned instead of three (1 failed, 6 passed). After restoring the fix, all seven tests passed again.

### Debugger

I used Python's `pdb` debugger instead of VS Code to inspect `scores`, `n`, and `ranked`. Inspecting `ranked[:n - 1]` confirmed that the slicing error excluded the third student.

### H1 result

```
5 passed in 0.03s
```

All five edge-case tests passed without modifying the original `load_handbook()` implementation.

`python submissions/lab08/check.py vy_th`:

```
Lab 8 — vy_th

  [PASS] Warm-up BUG-1..3       7 passed; every bug test fails on the original code
  [PASS] H1 prove or replace    load_handbook(): 5 passed
  [PASS] H2 reading             2 sentences
  [PASS] hygiene                no .env / .venv / *.db
```

## AI use

Logged in `docs/ai-use-log.md`: yes (Session 7).

**Reviewer:** nhat_npm
