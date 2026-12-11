"""Day 10: Valid parentheses.

Check whether a string of brackets ()[]{} is balanced: every
opening bracket is closed by the same kind, in the right
order. A stack remembers the openings still waiting for
their closing bracket.

Run:
    python3 day-10/valid_parentheses.py
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENING = set(PAIRS.values())


def is_valid(text: str) -> bool:
    """Return True when the brackets in `text` are balanced.

    Scan left to right: push each opening bracket onto the
    stack; on a closing bracket, the top of the stack must be
    its matching opening, which is then popped. Characters
    that are not brackets are ignored. The string is valid
    only if the stack is empty at the end. O(n) time and
    O(n) extra space in the worst case.
    """
    stack: list[str] = []
    for char in text:
        if char in OPENING:
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack


def main() -> None:
    for sample in ["()[]{}", "([{}])", "(]", "([)]", "a(b[c]d)e"]:
        print(f"{sample!r:12} -> {is_valid(sample)}")


if __name__ == "__main__":
    # Self-tests
    assert is_valid("")
    assert is_valid("()")
    assert is_valid("()[]{}")
    assert is_valid("([{}])")
    assert is_valid("((()))")
    assert not is_valid("(")
    assert not is_valid(")")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("((()")
    assert is_valid("a(b[c]d)e")
    assert not is_valid("a(b]c")
    main()
    print("All valid parentheses checks passed.")
