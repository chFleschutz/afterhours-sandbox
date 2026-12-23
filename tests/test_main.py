import pytest

from textkit.__main__ import main


def test_prints_the_word_count(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("a b c", encoding="utf-8")
    assert main([str(path)]) == 0
    assert capsys.readouterr().out == "3\n"


def test_top_prints_the_most_common_words_after_the_count(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("b a b c a b", encoding="utf-8")
    assert main([str(path), "--top", "2"]) == 0
    assert capsys.readouterr().out == "6\nb 3\na 2\n"


def test_top_larger_than_distinct_words_prints_them_all(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("a b a", encoding="utf-8")
    assert main([str(path), "--top", "10"]) == 0
    assert capsys.readouterr().out == "3\na 2\nb 1\n"


def test_top_not_positive_prints_only_the_count(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("a b a", encoding="utf-8")
    for n in ("0", "-1"):
        assert main([str(path), "--top", n]) == 0
        assert capsys.readouterr().out == "3\n"


def test_missing_file_is_a_short_error(tmp_path, capsys):
    path = tmp_path / "nosuchfile.txt"
    with pytest.raises(SystemExit) as stop:
        main([str(path)])
    assert stop.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.endswith(
        f"textkit: error: can't read {path}: No such file or directory\n"
    )


def test_file_that_is_not_utf_8_is_a_short_error(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_bytes(b"\xff\xfea\x00")
    with pytest.raises(SystemExit) as stop:
        main([str(path)])
    assert stop.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.endswith(f"textkit: error: can't read {path}: not UTF-8 text\n")
