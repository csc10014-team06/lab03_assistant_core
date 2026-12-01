# Lab 6 — T7 bonus (dieu_sp) — Option H3

Change `tokenize` in `lab06/starter/src/assistant_core/rag/index.py` to strip a trailing `s` from words longer than
4 letters (tried on my machine only, code not committed — the team merges one version via #61).

```python
words = [t for t in re.findall(r"\w+", text.lower()) if t not in STOP]
return [w[:-1] if len(w) > 4 and w.endswith("s") else w for w in words]
```

`pytest -q` still 42 passed. Eval before → after:

```
base 20 cases       retrieval 16/20 (abstain 4/5) → 15/20 (abstain 3/5)   fails: E13 E14 E15 E19 → + E20
with E51–E55        retrieval 20/25 (abstain 6/7) → 18/25 (abstain 4/7)   fails: E13 E14 E15 E19 E53 → + E20 E54
```

- Does E14 pass now? No. "credits" → "credit" now matches H26#6.1, but its score only moves from 1.48 to 1.43, and
  H26#7.2 still wins at 2.09 because it also contains "take" ("take the exam in the next exam period").
- What else changed in the table? Two abstain cases broke. E20 "tell me about exams": "exams" → "exam" now matches
  H26#7.2 with score 4.0 ≥ 2.0, so it answers instead of "I don't know". My E54 "what time does the football match
  start tonight": "times" in F26#2 ("1.5 times the regular credit rate") becomes "time", so the football question
  retrieves F26#2 at 2.25. Retrieval goes down, not up, so I would **not** merge H3 as it is; the stemming makes more
  words collide than it fixes.
