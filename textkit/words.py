"""Splitting text into words and counting them."""

import re
from collections import Counter

_WORD = re.compile(r"[a-z0-9']+")


def tokens(text: str) -> list[str]:
    """The words of `text`, lower-cased, in order."""
    return _WORD.findall(text.lower())


def word_count(text: str) -> int:
    """How many words `text` has."""
    return len(tokens(text))


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """The `n` most common words of `text` with their counts.

    Most common first; ties keep the order in which the words first appear.
    """
    if n <= 0:
        return []
    counts = Counter(tokens(text))  # keys in order of first appearance
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:n]
