from textkit.lines import line_count


def test_line_count_last_line_without_newline_counts():
    assert line_count("a\nb") == 2


def test_line_count_trailing_newline_ends_last_line():
    assert line_count("a\nb\n") == 2


def test_line_count_empty_text_has_no_lines():
    assert line_count("") == 0


def test_line_count_single_line():
    assert line_count("a") == 1
    assert line_count("a\n") == 1


def test_line_count_empty_lines_count():
    assert line_count("\n") == 1
    assert line_count("a\n\nb") == 3


def test_line_count_crlf_counts_once():
    assert line_count("a\r\nb\r\n") == 2


def test_line_count_lone_carriage_return_is_not_a_line_break():
    assert line_count("a\rb") == 1
