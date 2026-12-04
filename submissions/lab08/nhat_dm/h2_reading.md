# Lab 8 H2 — nhat_dm

Reading (20 minutes): pytest *Get started* (docs.pytest.org) and the prompt-injection entry (LLM01) of the
OWASP Top 10 for LLM Applications (genai.owasp.org). One sentence for each question, after the bold text.

**1. An attack I had not thought of:** Indirect prompt injection hidden inside retrieved knowledge-base documents or user-supplied text can hijack the model's instructions without the user typing an obvious "ignore previous instructions" phrase.

**2. Which of our layers would stop it, and how:** Our input guard (`guard.py`) blocks known injection patterns before routing, while our grounding and abstain checks (`answerer.py`) ensure answers only cite verified local handbook sources and refuse ungrounded instructions.
