from textkit.words import tokens, top_words, word_count


def test_tokens_are_lower_case_words_in_order():
    assert [word for word, _ in tokens("The cat, the HAT.")] == ["the", "cat", "the", "hat"]


def test_word_count_counts_tokens():
    assert word_count("one two  three\nfour") == 4
    assert word_count("") == 0


def test_top_words_most_common_first():
    assert top_words("b a b c a b", 2) == [("b", 3), ("a", 2)]


def test_top_words_ties_in_order_of_first_appearance():
    assert top_words("c a b a c b", 3) == [("c", 2), ("a", 2), ("b", 2)]
    assert top_words("x y z", 2) == [("x", 1), ("y", 1)]


def test_top_words_uses_tokens():
    assert top_words("The cat, the HAT.", 1) == [("the", 2)]


def test_top_words_n_larger_than_distinct_words_returns_all():
    assert top_words("a b a", 10) == [("a", 2), ("b", 1)]


def test_top_words_n_not_positive_returns_empty():
    assert top_words("a b a", 0) == []
    assert top_words("a b a", -1) == []


def test_top_words_empty_text():
    assert top_words("", 3) == []
