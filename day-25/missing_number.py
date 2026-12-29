"""Day 25: Missing Number.

Given a list containing n distinct numbers taken from 0..n, find the
one number that is missing. XOR-ing every index 0..n together with
every value cancels each present number (x ^ x = 0), leaving only
the missing one. One pass, constant extra space.
"""


def missing_number(nums):
    result = len(nums)
    for i, value in enumerate(nums):
        result ^= i ^ value
    return result


if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1
    assert missing_number([1]) == 0
    print("missing_number: all tests passed")
