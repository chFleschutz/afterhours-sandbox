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


def test_top_may_come_before_the_file(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("x y x", encoding="utf-8")
    assert main(["--top", "1", str(path)]) == 0
    assert capsys.readouterr().out == "3\nx 2\n"


def test_top_larger_than_the_vocabulary_prints_every_word(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("x y x", encoding="utf-8")
    assert main([str(path), "--top", "5"]) == 0
    assert capsys.readouterr().out == "3\nx 2\ny 1\n"


def test_top_zero_prints_only_the_count(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("x y x", encoding="utf-8")
    assert main([str(path), "--top", "0"]) == 0
    assert capsys.readouterr().out == "3\n"


def test_negative_top_is_rejected(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("x y x", encoding="utf-8")
    with pytest.raises(SystemExit) as excinfo:
        main([str(path), "--top", "-1"])
    assert excinfo.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "--top: N must not be negative" in captured.err
