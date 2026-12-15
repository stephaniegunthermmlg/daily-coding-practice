"""Day 14: Maximum subarray.

Find the largest sum of any contiguous subarray, using
Kadane's algorithm: scan once, keeping the best sum of a
subarray ending at the current position, and remember the
best seen so far.

Run:
    python3 day-14/max_subarray.py
"""


def max_subarray(values: list[int]) -> int:
    """Return the largest sum of any non-empty contiguous subarray.

    At each position the best subarray ending there either
    extends the previous one or starts fresh at this value,
    whichever is larger. An all-negative list returns its
    largest (least negative) element. Raises ValueError on an
    empty list. O(n) time and O(1) extra space.
    """
    if not values:
        raise ValueError("values must not be empty")
    best_ending_here = values[0]
    best_so_far = values[0]
    for value in values[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


def main() -> None:
    sample = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("List:", sample)
    print("Maximum subarray sum:", max_subarray(sample))


if __name__ == "__main__":
    # Self-tests
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1
    assert max_subarray([2, -1, 2]) == 3
    assert max_subarray([1, 2, 3]) == 6
    assert max_subarray([-1, 0]) == 0
    try:
        max_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty list should raise ValueError")
    main()
    print("All max subarray checks passed.")
