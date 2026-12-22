"""Splitting text into words and counting them."""

import re

_WORD = re.compile(r"[a-z0-9']+")


def tokens(text: str) -> list[str]:
    """The words of `text`, lower-cased, in order."""
    return _WORD.findall(text.lower())


def word_count(text: str) -> int:
    """How many words `text` has."""
    return len(tokens(text))
