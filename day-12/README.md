# Day 12: Linked List Reverse

Reverse a singly linked list iteratively: walk the list once with
`previous` / `current` pointers, flipping each node's `next` to point
at the previous node. Runs in O(n) time and O(1) extra space.

Helper functions build a list from a Python list and convert it back,
which makes the assert-based self-tests easy to read.

## Run

```bash
python3 day-12/linked_list_reverse.py
```
