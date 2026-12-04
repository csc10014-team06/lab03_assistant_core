# Lab 8 H2 — long_th

Reading (20 minutes): pytest *Get started* (docs.pytest.org) and the prompt-injection entry (LLM01) of the
OWASP Top 10 for LLM Applications (genai.owasp.org). One sentence for each question, after the bold text.

**1. An attack I had not thought of:** Indirect prompt injection, where instructions are hidden in a document the assistant retrieves (for example a handbook page) instead of being typed by the user.

**2. Which of our layers would stop it, and how:** The guard in `guard.py` only checks the user's message, so it would not catch it, but the grounding/abstain check and the schema validation of tool arguments (`calc_fee`) limit what injected text could make the assistant do.
