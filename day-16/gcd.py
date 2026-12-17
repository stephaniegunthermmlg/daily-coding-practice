"""Day 16: Greatest common divisor.

Compute the greatest common divisor of two integers with
the Euclidean algorithm, and build the least common multiple
on top of it.

Run:
    python3 day-16/gcd.py
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b.

    The Euclidean algorithm replaces (a, b) with (b, a % b)
    until the remainder is zero; the last non-zero value is
    the answer. Signs are ignored, gcd(0, n) is abs(n), and
    gcd(0, 0) is 0 by convention. O(log min(a, b)) steps.
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of a and b.

    Uses lcm(a, b) = abs(a * b) // gcd(a, b); if either
    number is zero the result is zero.
    """
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def main() -> None:
    print("gcd(48, 36) =", gcd(48, 36))
    print("lcm(4, 6) =", lcm(4, 6))


if __name__ == "__main__":
    # Self-tests
    assert gcd(48, 36) == 12
    assert gcd(17, 5) == 1
    assert gcd(0, 9) == 9
    assert gcd(9, 0) == 9
    assert gcd(0, 0) == 0
    assert gcd(-24, 18) == 6
    assert gcd(270, 192) == 6
    assert lcm(4, 6) == 12
    assert lcm(21, 6) == 42
    assert lcm(0, 5) == 0
    assert lcm(-4, 6) == 12
    main()
    print("All gcd checks passed.")
