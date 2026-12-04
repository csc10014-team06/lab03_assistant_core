# Lab 8 — individual submissions

One folder per member, already created with a copy of the warm-up (`practice/`), the H1 test file and the H2 template.
**Each individual PR may change only your own folder** (plus your row in `docs/ai-use-log.md`). Team work goes
through the `lab8/team-*` PRs. Rules: `docs/team-plan-lab08.md`.

| Folder | Member | Team part |
|---|---|---|
| `long_th/` | long_th (Tech Lead) | G1, CI, merge, tag `v0.8-tested` |
| `vy_th/` | vy_th | Part E regression tests |
| `truyen_lp/` | truyen_lp | M1 BUG-7 |
| `nhat_npm/` | nhat_npm | M2 injection variants |
| `nhat_dm/` | nhat_dm | Part F attack cases |
| `dieu_sp/` | dieu_sp | Part F report + debrief |
| `han_htg/` | han_htg | failure catalogue + M3 |

## Steps

```bash
git checkout main && git pull origin main
git checkout -b lab8/<member>
cd lab08/starter && python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e . && cp .env.example .env
```

1. **Warm-up:** `cd submissions/lab08/<member>/practice && pytest -q test_grades_utils.py` (4 passed at the start).
   Fix BUG-1..3 with the four-step routine until `7 passed`.
2. **H1:** fill in `test_h1.py` (≥ 5 tests), then `pytest -q test_h1.py` from your folder.
3. **H2:** two sentences in `h2_reading.md`.
4. From the repo root, with the Lab 8 venv active: `python submissions/lab08/check.py <member>`. Every line must say
   `[PASS]`. Paste the output into your README and the PR.
