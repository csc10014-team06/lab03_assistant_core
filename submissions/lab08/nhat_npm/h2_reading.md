# Lab 8 H2 — nhat_npm

**1. An attack I had not thought of:** I had not considered an attacker hiding “ignore previous instructions” after a normal tuition question; OWASP classifies user input that changes model behavior as direct prompt injection ([LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).

**2. Which of our layers would stop it, and how:** The pre-retrieval `looks_like_injection` pattern guard should reject this recognized override before routing, while pytest’s [Get Started](https://docs.pytest.org/en/stable/getting-started.html) test-first workflow lets us keep that protection covered by a regression test.
