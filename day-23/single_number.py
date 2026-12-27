"""Day 23: single number."""


def single_number(nums):
    """Return the value that appears once; every other value appears twice.

    XOR cancels paired values (x ^ x == 0) and keeps the unpaired one,
    so a single pass with constant extra space is enough.
    """
    result = 0
    for value in nums:
        result ^= value
    return result


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    assert single_number([-1, -1, -2]) == -2
    assert single_number([0, 3, 3]) == 0
    print("single_number: all tests passed")
