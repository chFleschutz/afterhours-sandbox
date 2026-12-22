from textkit.lines import line_count


def test_last_line_without_newline_counts():
    assert line_count("a\nb") == 2


def test_trailing_newline_ends_the_last_line():
    assert line_count("a\nb\n") == 2


def test_empty_text_has_no_lines():
    assert line_count("") == 0


def test_single_line():
    assert line_count("a") == 1
    assert line_count("a\n") == 1


def test_empty_lines_count():
    assert line_count("\n") == 1
    assert line_count("a\n\nb") == 3


def test_windows_line_endings_count_once():
    assert line_count("a\r\nb\r\n") == 2


def test_only_newline_ends_a_line():
    assert line_count("a\rb") == 1
    assert line_count("a\u2028b") == 1
