"""Day 12: reverse a singly linked list.

Iteratively walk the list once, flipping each node's ``next`` pointer
to the previous node. O(n) time, O(1) extra space.
"""


class ListNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build_list(values):
    """Build a linked list from a Python list; return its head."""
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    """Collect node values into a Python list (for display/tests)."""
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def reverse_list(head):
    """Return the head of the reversed list."""
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


if __name__ == "__main__":
    assert to_list(reverse_list(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(build_list([1]))) == [1]
    assert to_list(reverse_list(build_list([]))) == []
    assert to_list(reverse_list(build_list(["a", "b", "c"]))) == ["c", "b", "a"]

    print("original: [1, 2, 3, 4, 5]")
    print("reversed:", to_list(reverse_list(build_list([1, 2, 3, 4, 5]))))
    print("all tests passed")
