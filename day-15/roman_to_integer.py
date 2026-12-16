"""Convert a Roman numeral string to an integer.

Roman numerals use I=1, V=5, X=10, L=50, C=100, D=500, M=1000.
Usually symbols are added from largest to smallest, but a smaller
symbol before a larger one is subtracted (e.g. IV = 4, IX = 9).
"""

VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def roman_to_integer(numeral: str) -> int:
    """Return the integer value of a Roman numeral string."""
    if not numeral:
        raise ValueError("numeral must not be empty")

    total = 0
    previous = 0
    # Scan right to left: a symbol smaller than the one after it
    # is subtracted, otherwise it is added.
    for symbol in reversed(numeral.upper()):
        if symbol not in VALUES:
            raise ValueError(f"invalid Roman numeral symbol: {symbol!r}")
        value = VALUES[symbol]
        if value < previous:
            total -= value
        else:
            total += value
            previous = value
    return total


if __name__ == "__main__":
    for numeral in ["III", "IV", "IX", "LVIII", "MCMXCIV"]:
        print(f"{numeral} = {roman_to_integer(numeral)}")

    assert roman_to_integer("III") == 3
    assert roman_to_integer("IV") == 4
    assert roman_to_integer("IX") == 9
    assert roman_to_integer("LVIII") == 58
    assert roman_to_integer("MCMXCIV") == 1994
    assert roman_to_integer("MMXXVI") == 2026
