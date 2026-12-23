"""Counting the lines of a text."""


def line_count(text: str) -> int:
    """How many lines `text` has; a last line without a newline counts."""
    return text.count("\n") + (text != "" and not text.endswith("\n"))
