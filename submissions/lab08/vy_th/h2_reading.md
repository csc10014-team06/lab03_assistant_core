# Lab 8 H2 — vy_th

Reading (20 minutes): pytest *Get started* (docs.pytest.org) and the prompt-injection entry (LLM01) of the
OWASP Top 10 for LLM Applications (genai.owasp.org). One sentence for each question, after the bold text.

**1. An attack I had not thought of:**  I had not considered indirect prompt injection, where malicious instructions can be hidden inside a document retrieved by the assistant.

**2. Which of our layers would stop it, and how:** Our grounding check can mitigate this risk by rejecting answers that cite sources that were not retrieved, although it cannot prevent every indirect injection attack.
