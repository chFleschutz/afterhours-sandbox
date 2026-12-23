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
