"""Day 11: Anagram check.

Decide whether two strings are anagrams: the same letters,
each used the same number of times, in a different order.
Counting letters with a dict is faster than sorting both
strings, and makes the comparison explicit.

Run:
    python3 day-11/anagram_check.py
"""


def letter_counts(text: str) -> dict[str, int]:
    """Count the letters in `text`, ignoring case and non-letters."""
    counts: dict[str, int] = {}
    for char in text.lower():
        if char.isalpha():
            counts[char] = counts.get(char, 0) + 1
    return counts


def is_anagram(first: str, second: str) -> bool:
    """Return True when `first` and `second` are anagrams.

    Case, spaces and punctuation are ignored, so "Dormitory"
    and "dirty room" match. Two empty strings count as
    anagrams of each other. O(n) time in the total length.
    """
    return letter_counts(first) == letter_counts(second)


def main() -> None:
    pairs = [("listen", "silent"), ("Dormitory", "dirty room"),
             ("hello", "world"), ("aab", "abb")]
    for first, second in pairs:
        print(f"{first!r} vs {second!r} -> {is_anagram(first, second)}")


if __name__ == "__main__":
    # Self-tests
    assert is_anagram("listen", "silent")
    assert is_anagram("triangle", "integral")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("", "")
    assert is_anagram("a", "A")
    assert not is_anagram("hello", "world")
    assert not is_anagram("aab", "abb")
    assert not is_anagram("abc", "abcd")
    assert not is_anagram("abc", "abd")
    assert letter_counts("aab!") == {"a": 2, "b": 1}
    main()
    print("All anagram checks passed.")
