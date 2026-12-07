"""Splitting text into words and counting them."""

import re

_WORD = re.compile(r"[a-z0-9']+")


def tokens(text: str) -> list[tuple[str, int]]:
    """The words of `text`, lower-cased, in order, each with its offset."""
    return [(m.group(), m.start()) for m in _WORD.finditer(text.lower())]


def word_count(text: str) -> int:
    """How many words `text` has."""
    return len(tokens(text))


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """The `n` most common words of `text` with their counts, most common
    first; ties keep the order in which the words first appear."""
    if n <= 0:
        return []
    counts: dict[str, int] = {}
    for word, _ in tokens(text):
        counts[word] = counts.get(word, 0) + 1
    # dict keeps first-appearance order and sorted() is stable, so ties keep it.
    return sorted(counts.items(), key=lambda item: -item[1])[:n]
