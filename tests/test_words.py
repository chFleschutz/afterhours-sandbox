from textkit.words import tokens, word_count


def test_tokens_are_lower_case_words_in_order():
    assert [word for word, _ in tokens("The cat, the HAT.")] == ["the", "cat", "the", "hat"]


def test_word_count_counts_tokens():
    assert word_count("one two  three\nfour") == 4
    assert word_count("") == 0
