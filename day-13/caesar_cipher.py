"""Day 13: Caesar cipher.

Encrypt text by shifting each letter a fixed number of places
along the alphabet, wrapping from z back to a. Decryption is
the same shift in the opposite direction. Letter case is
kept, and anything that is not a letter is left unchanged.

Run:
    python3 day-13/caesar_cipher.py
"""


def caesar(text: str, shift: int) -> str:
    """Return `text` with each letter shifted by `shift` places.

    The shift is taken modulo 26, so any integer works,
    including negative shifts for decryption. O(n) time in
    the length of the text.
    """
    shift %= 26
    result = []
    for char in text:
        if "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(char)
    return "".join(result)


def encrypt(text: str, shift: int) -> str:
    """Encrypt `text` with a Caesar shift of `shift`."""
    return caesar(text, shift)


def decrypt(text: str, shift: int) -> str:
    """Undo `encrypt(text, shift)`."""
    return caesar(text, -shift)


def main() -> None:
    message = "Hello, World!"
    coded = encrypt(message, 3)
    print("Original: ", message)
    print("Encrypted:", coded)
    print("Decrypted:", decrypt(coded, 3))


if __name__ == "__main__":
    # Self-tests
    assert encrypt("abc", 1) == "bcd"
    assert encrypt("xyz", 3) == "abc"
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"
    assert decrypt("Khoor, Zruog!", 3) == "Hello, World!"
    assert encrypt("abc", 0) == "abc"
    assert encrypt("abc", 26) == "abc"
    assert encrypt("abc", 29) == "def"
    assert encrypt("bcd", -1) == "abc"
    assert encrypt("123 !?", 5) == "123 !?"
    assert decrypt(encrypt("Attack at dawn", 7), 7) == "Attack at dawn"
    main()
    print("All caesar cipher checks passed.")
