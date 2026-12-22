"""Day 18: Climbing stairs.

Count the ways to climb a staircase of n steps when each
move climbs either 1 or 2 steps. The count satisfies
ways(n) = ways(n - 1) + ways(n - 2), computed iteratively
with two rolling variables.

Run:
    python3 day-18/climbing_stairs.py
"""


def climbing_stairs(n: int) -> int:
    """Return the number of ways to climb n steps.

    The last move is either a single step from step n - 1 or
    a double step from step n - 2, so the counts add. Zero
    steps have one way (stay put). Raises ValueError for
    negative n. O(n) time and O(1) extra space.
    """
    if n < 0:
        raise ValueError("n must not be negative")
    previous, current = 1, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def main() -> None:
    for n in range(1, 8):
        print(f"climbing_stairs({n}) = {climbing_stairs(n)}")


if __name__ == "__main__":
    # Self-tests
    assert climbing_stairs(0) == 1
    assert climbing_stairs(1) == 1
    assert climbing_stairs(2) == 2
    assert climbing_stairs(3) == 3
    assert climbing_stairs(4) == 5
    assert climbing_stairs(5) == 8
    assert climbing_stairs(10) == 89
    try:
        climbing_stairs(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    main()
    print("All climbing stairs checks passed.")
