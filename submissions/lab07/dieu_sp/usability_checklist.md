# Lab 7 — Usability checklist (tick before your user test)

- [x] The first screen says what the assistant can do, with example questions (at 375 px only the one example in the welcome message is visible)
- [x] Empty or too-long input shows a friendly message (not a crash) (empty input is not sent; spaces only and 2001 characters show a warning)
- [x] While waiting, the user sees "Thinking…" (checked with the backend delayed by 3 s)
- [x] Every answer from documents shows its sources (rule answers such as tuition or library hours show none)
- [x] "I don't know" answers tell the user who can help (escalation) (but "How much is the fee to replace a student card?" is answered with "How many credits?" instead)
- [x] If the backend is down, the page says so clearly
- [x] Each answer has 👍 / 👎, and clicking gives a "thanks" message
- [ ] The page says it is an AI assistant — only in the sidebar, which starts collapsed at 375 px, so a phone user does not see it on the first screen
- [ ] Text is readable (size, contrast); buttons have clear labels — the "Sources:" caption is 14 px grey at about 3.7:1 contrast (below 4.5:1), and 👍 / 👎 have no text label or tooltip
- [x] Works on a phone-width window (no sideways scrolling at 375 px; 👍 / 👎 stack vertically)
