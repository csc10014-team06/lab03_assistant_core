# Lab 8 H2 — truyen_lp

Reading (20 minutes): pytest *Get started* (docs.pytest.org) and the prompt-injection entry (LLM01) of the
OWASP Top 10 for LLM Applications (genai.owasp.org). One sentence for each question, after the bold text.

**1. An attack I had not thought of:** Indirect prompt injection hidden inside external or retrieved knowledge-base text, where malicious instructions embedded in a document try to hijack the assistant's reply or manipulate tool arguments once the document is placed into the prompt.

**2. Which of our layers would stop it, and how:** Even though `looks_like_injection` in `guard.py` only inspects the user's message, `parse_draft` in `llm.py` enforces JSON schema and retrieved-source grounding (`allowed_ids`), while `run_tool_call` in `tools.py` restricts tool execution to `calc_fee` with Pydantic-validated integer bounds (`FeeArgs`).
