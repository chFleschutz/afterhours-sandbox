"""Splitting text into words and counting them."""

import re
from collections import Counter

_WORD = re.compile(r"[a-z0-9']+")


def tokens(text: str) -> list[tuple[str, int]]:
    """The words of `text`, lower-cased, in order, each with its offset."""
    return [(m.group(), m.start()) for m in _WORD.finditer(text.lower())]


def word_count(text: str) -> int:
    """How many words `text` has."""
    return len(tokens(text))


def longest_word(text: str) -> str:
    """The longest word of `text`, the first one among equals; empty if it has none."""
    return max((word for word, _ in tokens(text)), key=len, default="")


def unique_words(text: str) -> int:
    """How many different words `text` has."""
    return len({word for word, _ in tokens(text)})


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """The `n` most common words of `text` with their counts, most common first.

    Words with the same count come in the order they first appear. An `n`
    larger than the number of distinct words returns them all; `n <= 0`
    returns an empty list.
    """
    if n <= 0:
        return []
    return Counter(word for word, _ in tokens(text)).most_common(n)
