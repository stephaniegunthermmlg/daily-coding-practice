"""Day 7: Word frequency.

Count how often each word appears in a piece of text, then
list the words from most to least frequent. Words are compared
in lower case and punctuation is ignored, so "Cat," and "cat"
count as the same word.

Run:
    python3 day-07/word_frequency.py
"""

import re


def count_words(text: str) -> dict[str, int]:
    """Return a dict mapping each word in `text` to its count.

    A word is a run of letters and digits; the text is lowered
    first, so counting is case-insensitive. An empty text gives
    an empty dict. Counting takes O(n) time in the length of
    the text.
    """
    counts: dict[str, int] = {}
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts: dict[str, int], limit: int) -> list[tuple[str, int]]:
    """Return up to `limit` (word, count) pairs, most frequent first.

    Ties are broken alphabetically so the result is stable.
    """
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ordered[:limit]


def main() -> None:
    sample = "the cat sat on the mat, and the cat slept"
    counts = count_words(sample)
    print("Text: ", sample)
    print("Top 3:", top_words(counts, 3))


if __name__ == "__main__":
    # Self-tests
    assert count_words("") == {}
    assert count_words("hello") == {"hello": 1}
    assert count_words("the cat and the dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}
    assert count_words("Cat, cat! CAT?") == {"cat": 3}
    assert count_words("a1 a1 b2") == {"a1": 2, "b2": 1}
    sample_counts = count_words("the cat sat on the mat, and the cat slept")
    assert sample_counts["the"] == 3
    assert sample_counts["cat"] == 2
    assert top_words(sample_counts, 3) == [("the", 3), ("cat", 2), ("and", 1)]
    assert top_words({"b": 1, "a": 1}, 2) == [("a", 1), ("b", 1)]
    assert top_words(sample_counts, 0) == []
    main()
    print("All word frequency checks passed.")
