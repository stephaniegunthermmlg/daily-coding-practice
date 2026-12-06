"""Day 5: Merge sort.

Sort a list by divide and conquer: split it in half, sort each
half the same way, then merge the two sorted halves back together
in order.

Run:
    python3 day-05/merge_sort.py
"""


def merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values: list[int]) -> list[int]:
    """Return a new list with `values` sorted ascending.

    The input list is not modified. Splitting keeps halving the
    problem, so sorting takes O(n log n) time; merging needs
    O(n) extra space.
    """
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


def main() -> None:
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Before:", sample)
    print("After: ", merge_sort(sample))


if __name__ == "__main__":
    # Self-tests
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert merge_sort([2, 3, 2, 1, 3]) == [1, 2, 2, 3, 3]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert merge_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]
    original = [64, 34, 25, 12, 22, 11, 90]
    merge_sort(original)
    assert original == [64, 34, 25, 12, 22, 11, 90]
    main()
    print("All merge sort checks passed.")
