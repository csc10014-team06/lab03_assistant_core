"""Function copied from Lab 6 (mini_search.py, Session 5 in docs/ai-use-log.md) for H1 testing."""
import re


def tokenize(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return re.findall(r"\w+", text.lower())


def search_chunks(query: str, chunks: dict[str, str], top_k: int = 3) -> list[tuple[str, int]]:
    """Return top_k (chunk_id, overlap_score) pairs matching query."""
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    if not isinstance(top_k, int) or isinstance(top_k, bool):
        raise TypeError("top_k must be an integer")
    if top_k <= 0 or not query.strip() or not chunks:
        return []

    q_tokens = set(tokenize(query))
    scored: list[tuple[str, int]] = []
    for cid, body in chunks.items():
        score = len(q_tokens & set(tokenize(body)))
        if score > 0:
            scored.append((cid, score))
    scored.sort(key=lambda item: (-item[1], item[0]))
    return scored[:top_k]