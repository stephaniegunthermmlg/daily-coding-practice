"""Day 6: Quick sort.

Sort a list by divide and conquer: pick a pivot, split the
remaining items into those smaller than the pivot and those
greater than or equal to it, sort each side the same way, then
join them back together around the pivot.

Run:
    python3 day-06/quick_sort.py
"""


def quick_sort(values: list[int]) -> list[int]:
    """Return a new list with `values` sorted ascending.

    The input list is not modified. Picking the middle element
    as the pivot keeps the split balanced on typical inputs,
    so sorting takes O(n log n) time on average (O(n^2) in the
    worst case, when the pivot is always the smallest or
    largest element); the recursion uses O(log n) extra space.
    """
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    larger = [v for v in values if v > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def main() -> None:
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Before:", sample)
    print("After: ", quick_sort(sample))


if __name__ == "__main__":
    # Self-tests
    assert quick_sort([]) == []
    assert quick_sort([7]) == [7]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert quick_sort([2, 3, 2, 1, 3]) == [1, 2, 2, 3, 3]
    assert quick_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert quick_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]
    original = [64, 34, 25, 12, 22, 11, 90]
    quick_sort(original)
    assert original == [64, 34, 25, 12, 22, 11, 90]
    main()
    print("All quick sort checks passed.")
