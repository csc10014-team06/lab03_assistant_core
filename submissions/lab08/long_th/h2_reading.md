# H2: reading

An attack I had not thought of is indirect prompt injection (OWASP LLM01): instructions hidden in a document the assistant retrieves, such as a handbook page, rather than typed by the user.
Our layers would only partly stop it: the guard in `guard.py` checks the user's message, not retrieved text, but the grounding/abstain check and the fact that tools (`calc_fee`) validate arguments with a schema limit what injected text could do.
