"""Counting the lines of a text."""


def line_count(text: str) -> int:
    """How many lines `text` has.

    Lines end at "\\n" (so "\\r\\n" counts once). A last line without a
    newline counts; an empty text has 0 lines.
    """
    count = text.count("\n")
    if text and not text.endswith("\n"):
        count += 1
    return count
