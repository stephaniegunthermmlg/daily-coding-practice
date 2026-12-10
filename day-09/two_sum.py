"""Day 9: Two sum.

Find two numbers in a list that add up to a target and return
their indices. A hash map remembers each value already seen,
so the partner of the current value can be looked up in one
step instead of scanning the rest of the list.

Run:
    python3 day-09/two_sum.py
"""


def two_sum(values: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j), i < j, with values[i] + values[j] == target.

    Walk the list once, storing each value's index in a dict.
    For the current value, its partner is target - value; if
    that partner was seen before, the pair is complete. Each
    element is used at most once. Returns None when no pair
    exists. O(n) time and O(n) extra space.
    """
    seen: dict[int, int] = {}
    for j, value in enumerate(values):
        partner = target - value
        if partner in seen:
            return (seen[partner], j)
        seen[value] = j
    return None


def main() -> None:
    sample = [2, 7, 11, 15]
    print("List:  ", sample)
    print("Target 9 -> indices", two_sum(sample, 9))
    print("Target 100 ->", two_sum(sample, 100))


if __name__ == "__main__":
    # Self-tests
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 100) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 10) is None
    assert two_sum([-1, -2, -3, -4, -5], -8) == (2, 4)
    assert two_sum([0, 4, 3, 0], 0) == (0, 3)
    pair = two_sum([8, 2, 6, 4], 10)
    assert pair is not None and pair[0] < pair[1]
    main()
    print("All two sum checks passed.")
