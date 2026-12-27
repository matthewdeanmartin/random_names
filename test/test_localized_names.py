"""Custom vocabularies for repeatable names."""

import pytest

from random_names.make_name import number_from_name, number_to_name


def test_localized_names_do_not_change_default_words() -> None:
    words = ("空", "海", "森", "月")
    assert number_to_name(100, "prefix", "q") == "prefix_q_activated"
    assert number_to_name(9, "記事", "a", words=words) == "記事_a_海_森"
    assert number_from_name("記事_a_海_森", words=words) == 9
    assert number_to_name(100, "prefix", "q") == "prefix_q_activated"


@pytest.mark.parametrize("marker", ["q", "a"])
def test_small_word_list_round_trip(marker: str) -> None:
    words = ["árbol", "café", "q", "a", "niño"]
    for value in (0, 4, 5, 25, 67, 1000, 1234567):
        name = number_to_name(value, "post", marker, words=words)
        assert number_from_name(name, words=words) == value


@pytest.mark.parametrize(
    "words", [[], ["空"], ["空", "空"], ["", "海"], ["青_空", "海"], "空海"]
)
def test_reject_ambiguous_word_lists(words: list[str] | str) -> None:
    with pytest.raises(ValueError):
        number_to_name(1, "post", "q", words=words)
    with pytest.raises(ValueError):
        number_from_name("post_q_海", words=words)


def test_invalid_number_and_unknown_word() -> None:
    with pytest.raises(ValueError):
        number_to_name(-1, "p", "a", words=["海", "空"])
    with pytest.raises(ValueError):
        number_from_name("p_a_森", words=["海", "空"])


def test_default_word_boundaries() -> None:
    for value, name in [
        (0, "p_a_aa"),
        (9999, "p_a_worldwide"),
        (10000, "p_a_aa_aaa"),
        (100000000, "p_a_aa_aa_aaa"),
    ]:
        assert number_to_name(value, "p", "a") == name
        assert number_from_name(name) == value
