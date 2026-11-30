# Lab 7 homework — 10-minute usability test

Tester (not in your team, first name only): anonymous (same faculty, different class)  Date: 2026-11-30
Task you gave them: "Find out if you can register your thesis with 118 credits, and where to replace a lost student card."

Rule: do not help or explain. Watch and write down what happens.

| # | What the tester did or said | What they expected | Why the system/UI caused it | Fix idea |
|---|---|---|---|---|
| 1 | Asked where to replace a lost student card and whether 118 credits is enough to start a thesis; got good answers, and the UI was fast | To find the office and the credit requirement | Both rules are in the documents, so the app can answer from them and show the source | Keep this behaviour |
| 2 | Asked about fee sponsorship ("fees sponsor") and got no real answer | Information about sponsorship, or who to ask | Any message containing "fee" goes to the tuition calculator, which only asks "How many credits?"; the documents also have nothing about sponsorship | Use the calculator only when credits are given; otherwise search the documents or point to the Training Office |
| 3 | Asked a general question about fees ("ask about fee") and got no real answer | An overview of fees, or what can be asked | The same routing rule; the reply "How many credits?" gives no example or next step | Reply with what can be asked, e.g. "Tuition for 18 credits and 2 retake" |

The one change we made (commit link):
Before / after screenshot:
