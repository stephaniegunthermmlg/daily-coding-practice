"""Day 3: Bubble sort.

Sort a list of numbers in ascending order by repeatedly stepping
through the list, comparing adjacent elements and swapping them
when they are in the wrong order.

Run:
    python3 day-03/bubble_sort.py
"""


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new list with the elements of `values` sorted ascending.

    The input list is not modified. After each pass the largest
    remaining element has "bubbled up" to its final position, so
    the inner loop can stop one element earlier. A pass with no
    swaps means the list is already sorted.
    """
    result = list(values)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Before:", sample)
    print("After: ", bubble_sort(sample))


if __name__ == "__main__":
    # Self-tests
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([5, -1, 5, 0]) == [-1, 0, 5, 5]
    original = [64, 34, 25, 12, 22, 11, 90]
    assert bubble_sort(original) == [11, 12, 22, 25, 34, 64, 90]
    assert original == [64, 34, 25, 12, 22, 11, 90]  # input untouched
    main()
    print("All bubble sort checks passed.")
