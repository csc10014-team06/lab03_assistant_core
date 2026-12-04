"""Copy of mini_search from submissions/lab06/nhat_dm/mini_search.py for Lab 8 H1."""

import re

DOCS = {
    "D1": "Students may register a thesis with at least 120 credits and a GPA of 2.0.",
    "D2": "Retake credits are charged at 1.5 times the normal credit rate.",
    "D3": "A lost student card can be replaced at Student Affairs in room I.102.",
    "D4": "Students may borrow up to 5 books from the library for 14 days.",
}
STOP = {
    "a", "an", "the", "at", "of", "for", "to", "in", "can",
    "be", "is", "my", "i", "may", "with", "and", "up", "from",
}


def tokenize(text: str) -> list[str]:
    """'Lost my card!' -> ['lost', 'card'] (lower-case words, stop words removed)."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return [w for w in re.findall(r"\w+", text.lower()) if w not in STOP]


def build_index(docs: dict[str, str]) -> dict[str, set[str]]:
    """Inverted index: word -> set of document ids that contain it."""
    index: dict[str, set[str]] = {}
    for doc_id, text in docs.items():
        for word in tokenize(text):
            index.setdefault(word, set()).add(doc_id)
    return index


def search(index: dict[str, set[str]], query: str, k: int = 2) -> list[tuple[str, int]]:
    """Score = number of query words found in the document. Return the top k (doc_id, score),
    highest score first; ties broken by doc_id. Documents with score 0 are not returned."""
    if not isinstance(index, dict):
        raise TypeError("index must be a dict")
    if not isinstance(query, str):
        raise TypeError("query must be a str")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an int")
    if k <= 0:
        return []
    scores: dict[str, int] = {}
    for word in tokenize(query):
        for doc_id in index.get(word, set()):
            scores[doc_id] = scores.get(doc_id, 0) + 1
    return sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:k]
