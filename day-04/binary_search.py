"""Day 4: Binary search.

Find a target value in a sorted list by repeatedly halving the
search range: compare the target with the middle element, then
keep only the half that can still contain it.

Run:
    python3 day-04/binary_search.py
"""


def binary_search(values: list[int], target: int) -> int:
    """Return the index of `target` in sorted `values`, or -1 if absent.

    The input list must already be sorted ascending and is not
    modified. Each step halves the remaining range, so the search
    takes O(log n) time and O(1) extra space.
    """
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    sample = [11, 12, 22, 25, 34, 64, 90]
    print("List:  ", sample)
    print("Find 25 -> index", binary_search(sample, 25))
    print("Find 100 -> index", binary_search(sample, 100))


if __name__ == "__main__":
    # Self-tests
    assert binary_search([], 1) == -1
    assert binary_search([7], 7) == 0
    assert binary_search([7], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search([11, 12, 22, 25, 34, 64, 90], 25) == 3
    assert binary_search([11, 12, 22, 25, 34, 64, 90], 11) == 0
    assert binary_search([11, 12, 22, 25, 34, 64, 90], 90) == 6
    main()
    print("All binary search checks passed.")
