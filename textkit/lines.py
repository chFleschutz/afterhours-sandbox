"""Counting the lines of a text."""


def line_count(text: str) -> int:
    """How many lines `text` has.

    A line ends at a newline (`\\n`, so `\\r\\n` counts once); a last line
    without one still counts. An empty text has 0 lines.
    """
    if not text:
        return 0
    return text.count("\n") + (not text.endswith("\n"))
