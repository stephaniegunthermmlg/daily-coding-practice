"""Day 28: Product of Array Except Self.

Given a list of numbers, return a list where each element is the
product of all the other elements, without using division.
Two passes: prefix products from the left, then suffix products
from the right multiplied in. Linear time, constant extra space
beyond the output.
"""


def product_except_self(nums):
    result = [1] * len(nums)
    prefix = 1
    for i, n in enumerate(nums):
        result[i] = prefix
        prefix *= n
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([5]) == [1]
    assert product_except_self([]) == []
    print("product_of_array_except_self: all tests passed")
