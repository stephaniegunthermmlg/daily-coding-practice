"""Day 8: Fibonacci numbers.

Compute the n-th Fibonacci number two ways: plain recursion,
which follows the definition directly but repeats a lot of
work, and iteration, which builds up from the first two
numbers and is far faster.

The sequence starts 0, 1, 1, 2, 3, 5, 8, 13, ...

Run:
    python3 day-08/fibonacci.py
"""


def fib_recursive(n: int) -> int:
    """Return the n-th Fibonacci number by direct recursion.

    fib(0) = 0 and fib(1) = 1; every later number is the sum
    of the two before it. Simple, but the same values are
    recomputed over and over, so it takes O(2^n) time and is
    only practical for small n.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_iterative(n: int) -> int:
    """Return the n-th Fibonacci number by iteration.

    Keep only the last two values and step forward n times:
    O(n) time and O(1) extra space, so large n is fine.
    """
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main() -> None:
    print("First 11:", [fib_iterative(i) for i in range(11)])
    print("fib(20) =", fib_iterative(20))
    print("fib_recursive(15) =", fib_recursive(15))


if __name__ == "__main__":
    # Self-tests
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib_iterative(i) for i in range(11)] == expected
    assert [fib_recursive(i) for i in range(11)] == expected
    assert fib_iterative(20) == 6765
    assert fib_recursive(15) == 610
    assert fib_iterative(50) == 12586269025
    for func in (fib_recursive, fib_iterative):
        try:
            func(-1)
        except ValueError:
            pass
        else:
            raise AssertionError("negative n should raise ValueError")
    main()
    print("All fibonacci checks passed.")
