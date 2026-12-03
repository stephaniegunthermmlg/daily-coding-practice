"""Day 2: prime numbers.

Check whether a number is prime and list all primes up to a limit
using the Sieve of Eratosthenes.

Run:
    python3 day-02/prime_numbers.py
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit.

    Sieve of Eratosthenes: mark every multiple of each prime as
    composite, then collect the numbers that stay unmarked.
    """
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
        p += 1
    return [n for n, prime in enumerate(sieve) if prime]


def main() -> None:
    print("Primes up to 30:", primes_up_to(30))
    print("Is 97 prime?", is_prime(97))


if __name__ == "__main__":
    # Self-tests
    assert not is_prime(0)
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(3)
    assert not is_prime(4)
    assert is_prime(17)
    assert not is_prime(100)
    assert is_prime(97)
    assert primes_up_to(1) == []
    assert primes_up_to(2) == [2]
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    main()
