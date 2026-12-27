"""
Convert a post ID to a repeatable name using English or a custom vocabulary.
"""

# word list ultimately from wictionary
# https://www.wordexample.com/list/most-common-nouns-english
import re
from collections.abc import Sequence
from typing import Any

from random_names.utils.files_utils import find_file

NAMES: list[str] = []

FILE = "clean_ten_k.txt"


def initialize() -> None:
    """Read name file lazily"""
    if NAMES:
        return

    # words_path = find_file("most-common-nouns-english.csv",__file__)
    # source: https://www.mit.edu/~ecprice/wordlist.10000
    # See ETL for what it took to get a clean file.
    words_path = find_file(FILE, __file__)
    with open(words_path, encoding="utf-8") as name_file:
        NAMES.extend(name.strip() for name in name_file)

    if len(NAMES) != 10000:
        raise TypeError(f"Init failed, didn't find 10,000 words, got {len(NAMES)}")


# TODO: replace with a SO sourced post.
# https://www.geeksforgeeks.org/break-list-chunks-size-n-python/
def divide_chunks(value: list[Any], number: int) -> Any:
    """looping till length l"""
    for index in range(0, len(value), number):
        yield value[index : index + number]


def _vocabulary(words: Sequence[str] | None) -> Sequence[str]:
    if words is None:
        initialize()
        return NAMES

    if isinstance(words, str) or len(words) < 2:
        raise ValueError("Supply a sequence of at least two words")
    if any(
        not isinstance(word, str) or not word.strip() or "_" in word for word in words
    ):
        raise ValueError("Words must be nonempty strings without underscores")
    if len(set(words)) != len(words):
        raise ValueError("Words must be unique")
    return words


def number_from_name(name: str, *, words: Sequence[str] | None = None) -> int:
    """Recover the number using the same ordered words as number_to_name."""
    vocabulary = _vocabulary(words)
    # A localized word may itself be "q" or "a". Split only at the first marker.
    fields = re.split(r"_[qa]_", name, maxsplit=1)
    if len(fields) != 2:
        raise TypeError("Needs _q_ or _a_ to split prefix from generated name")

    parts = fields[1].split("_")
    if words is None and len(parts) > 3:
        raise TypeError("Don't know how to deal with numbers this big.")
    result = 0
    for part in reversed(parts):
        result = result * len(vocabulary) + vocabulary.index(part)
    return result


def number_to_name(
    value: int, prefix: str, post_type: str, *, words: Sequence[str] | None = None
) -> str:
    """Name a nonnegative integer using the supplied words or the English list."""
    vocabulary = _vocabulary(words)
    if value < 0:
        raise ValueError("Expected a nonnegative integer")

    # Least significant word first, as in the original four-digit groups.
    parts = []
    while True:
        value, index = divmod(value, len(vocabulary))
        parts.append(vocabulary[index])
        if value == 0:
            break
    return "_".join([prefix, post_type] + parts)
