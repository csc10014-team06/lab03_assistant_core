# Lab 6 — Path comparison (dieu_sp)

## T4 — base 20 cases

<!-- cd lab06/starter && python eval/compare_paths.py   — paste everything it prints between the fences. -->

```
path                correct  abstain ok  p50 ms  max ms
deterministic          7/20       5/5     0.0     0.4   fails: E01 E02 E05 E06 E07 E08 E09 E10 E11 E12 E13 E14 E15
retrieval             16/20       4/5     0.0     0.1   fails: E13 E14 E15 E19
llm (stub)            16/20       4/5     0.2     0.4   fails: E13 E14 E15 E19
```

### 3 sentences (exactly one per line, replace TODO)

(a) For handbook questions I would use: the retrieval path (or the llm path on top of it), not the deterministic one.
(b) Because: it answers 16/20 instead of 7/20, cites the chunk it used, and still says "I don't know" on 4 of the 5 abstain cases.
(c) The failure I would fix first (one of E13, E14, E15, E19): E13 — the router sees "tuition" and sends "when is tuition due" to the fee calculator, so retrieval never gets the chance to find F26#3.

## T5 — with my 5 H1 cases (E51–E55)

<!-- cd lab06/starter && python eval/compare_paths.py ../../submissions/lab06/dieu_sp/h1_cases.jsonl -->

```
cases: 25 from lab06\starter\eval\cases.jsonl, submissions\lab06\dieu_sp\h1_cases.jsonl
path                correct  abstain ok  p50 ms  max ms
deterministic          9/25       7/7     0.0     0.7   fails: E01 E02 E05 E06 E07 E08 E09 E10 E11 E12 E13 E14 E15 E51 E52 E53
retrieval             20/25       6/7     0.1     0.2   fails: E13 E14 E15 E19 E53
llm (stub)            20/25       6/7     0.1     0.7   fails: E13 E14 E15 E19 E53
```

Why a case fails: E53 "can I renew a library book online" fails like E15, because the router finds the office name "library" in the question and answers with the library's room and hours instead of searching S26#1.
