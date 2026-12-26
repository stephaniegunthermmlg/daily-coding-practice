# Day 22: Move Zeroes

Use a write pointer for the next position that should hold a non-zero value.
Scan the list once, copying each non-zero value to that position, then fill
the remaining positions with zeroes. This keeps the non-zero values in their
original order and uses constant extra space.

Run:

```bash
python3 day-22/move_zeroes.py
```
