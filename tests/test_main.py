from textkit.__main__ import main


def test_prints_the_word_count(tmp_path, capsys):
    path = tmp_path / "text.txt"
    path.write_text("a b c", encoding="utf-8")
    assert main([str(path)]) == 0
    assert capsys.readouterr().out == "3\n"
