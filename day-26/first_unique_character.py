"""Day 26: First Unique Character in a String.

Given a string, return the index of the first character that appears
exactly once, or -1 if there is none. Two passes: count occurrences
with a dict, then scan again for the first count of one. Linear time.
"""


def first_unique_character(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert first_unique_character("leetcode") == 0
    assert first_unique_character("loveleetcode") == 2
    assert first_unique_character("aabb") == -1
    assert first_unique_character("") == -1
    assert first_unique_character("z") == 0
    print("first_unique_character: all tests passed")
