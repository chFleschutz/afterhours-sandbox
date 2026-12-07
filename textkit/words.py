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
    """The `n` most common words of `text` with their counts, most common first.

    Ties keep the order in which the words first appear. Fewer than `n` distinct
    words returns them all; `n <= 0` returns an empty list.
    """
    if n <= 0:
        return []
    # Counter keeps first-seen order and most_common sorts stably by count.
    return Counter(tokens(text)).most_common(n)
