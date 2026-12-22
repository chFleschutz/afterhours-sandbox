"""Splitting text into words and counting them."""

import re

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
    `n` larger than the number of distinct words returns them all; `n <= 0`
    returns an empty list.
    """
    if n <= 0:
        return []
    counts: dict[str, int] = {}
    for word in tokens(text):
        counts[word] = counts.get(word, 0) + 1
    # sorted() is stable and dicts keep insertion (first-appearance) order.
    return sorted(counts.items(), key=lambda item: -item[1])[:n]


def unique_words(text: str) -> int:
    """How many different words `text` has, ignoring case."""
    return len(set(tokens(text)))


def longest_word(text: str) -> str:
    """The longest word of `text`; the first one among equals.

    A text without words returns an empty string.
    """
    # max() returns the first maximal item.
    return max(tokens(text), key=len, default="")
