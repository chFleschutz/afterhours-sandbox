from textkit.lines import line_count


def test_a_last_line_counts_with_or_without_a_newline():
    assert line_count("a") == 1
    assert line_count("a\nb") == 2
    assert line_count("a\nb\n") == 2


def test_an_empty_text_has_no_lines():
    assert line_count("") == 0


def test_blank_lines_count():
    assert line_count("\n") == 1
    assert line_count("a\n\nb\n\n") == 4


def test_only_a_newline_ends_a_line():
    assert line_count("a\r\nb\r\n") == 2
    assert line_count("a\rb\x0cc\u2028d") == 1
