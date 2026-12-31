"""Day 27: Intersection of Two Arrays.

Given two lists, return the values that appear in both, each once.
Build a set from the shorter list, then keep values from the other
list that are in the set, deduplicating with a second set. Linear time.
"""


def intersection(nums1, nums2):
    seen = set(nums1)
    result = []
    added = set()
    for n in nums2:
        if n in seen and n not in added:
            added.add(n)
            result.append(n)
    return result


if __name__ == "__main__":
    assert sorted(intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert sorted(intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert intersection([1, 2], [3, 4]) == []
    assert intersection([], [1]) == []
    print("intersection_of_two_arrays: all tests passed")
