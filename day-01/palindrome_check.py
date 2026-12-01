"""Day 1: Palindrome check.

判断一个字符串是否为回文：忽略大小写、空格和标点后，
正读和反读相同即为回文。
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` reads the same forwards and backwards.

    Only alphanumeric characters are considered, and case is ignored.
    An empty (or punctuation-only) string counts as a palindrome.
    """
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    # Self-tests
    assert is_palindrome("racecar") is True
    assert is_palindrome("Racecar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("ab") is False
    assert is_palindrome("") is True
    assert is_palindrome("上海自来水来自海上") is True

    print("All palindrome checks passed.")
    for sample in ["racecar", "hello", "A man, a plan, a canal: Panama"]:
        print(f"{sample!r}: {is_palindrome(sample)}")
