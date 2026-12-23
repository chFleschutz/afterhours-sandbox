from textkit.words import longest_word, tokens, unique_words, word_count


def test_tokens_are_lower_case_words_in_order():
    assert [word for word, _ in tokens("The cat, the HAT.")] == ["the", "cat", "the", "hat"]


def test_word_count_counts_tokens():
    assert word_count("one two  three\nfour") == 4
    assert word_count("") == 0


def test_longest_word_is_the_first_among_equals():
    assert longest_word("a bcd efg") == "bcd"
    assert longest_word("One, THREE two") == "three"


def test_longest_word_of_a_text_without_words_is_empty():
    assert longest_word("") == ""
    assert longest_word(" ... ") == ""


def test_unique_words_counts_each_word_once():
    assert unique_words("a b A") == 2
    assert unique_words("") == 0
