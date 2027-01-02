"""Day 29: Group Anagrams.

Given a list of strings, group the anagrams together. Two words are
anagrams when they use the same letters the same number of times, so
the sorted letters make a natural dictionary key. Linear in the total
input size apart from sorting each short word.
"""

from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups[tuple(sorted(word))].append(word)
    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in result) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]
    assert group_anagrams([]) == []
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a", "b", "a"]) == [["a", "a"], ["b"]]
    print("group_anagrams: all tests passed")
