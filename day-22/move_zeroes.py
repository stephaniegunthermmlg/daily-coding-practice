"""Day 22: move zeroes."""


def move_zeroes(nums):
    """Move all zeroes to the end in place, keeping other values in order."""
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    while write < len(nums):
        nums[write] = 0
        write += 1
    return nums


if __name__ == "__main__":
    assert move_zeroes([]) == []
    assert move_zeroes([0]) == [0]
    assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert move_zeroes([1, 2, 3]) == [1, 2, 3]
    assert move_zeroes([0, 0, 0]) == [0, 0, 0]
    print("move_zeroes: all tests passed")
