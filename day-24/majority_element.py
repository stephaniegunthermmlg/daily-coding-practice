"""Day 24: majority element."""


def majority_element(nums):
    """Return the value appearing more than n // 2 times.

    Boyer-Moore voting: pair each candidate vote against a different
    value and cancel both. The majority value can never be fully
    cancelled, so it is the last candidate standing. Assumes a
    majority element exists. One pass, constant extra space.
    """
    candidate = None
    count = 0
    for value in nums:
        if count == 0:
            candidate = value
            count = 1
        elif value == candidate:
            count += 1
        else:
            count -= 1
    return candidate


if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    assert majority_element([1]) == 1
    assert majority_element([6, 5, 5]) == 5
    assert majority_element([-1, -1, 0]) == -1
    print("majority_element: all tests passed")
