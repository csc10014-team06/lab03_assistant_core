# Lab 8 H2 — han_htg

Reading (20 minutes): pytest *Get started* (docs.pytest.org) and the prompt-injection entry (LLM01) of the
OWASP Top 10 for LLM Applications (genai.owasp.org). One sentence for each question, after the bold text.

**1. An attack I had not thought of:** Indirect prompt injection hidden inside external documents or retrieved knowledge-base chunks can hijack the model's instructions even when the user's own query is completely benign.

**2. Which of our layers would stop it, and how:** Our deterministic grounding check in `parse_draft` (`llm.py`) and tool-isolation layer block it by forcing answers to cite only retrieved `source_ids` and preventing retrieved text from invoking privileged commands.