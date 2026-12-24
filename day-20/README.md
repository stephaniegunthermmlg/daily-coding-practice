# Day 20: Longest Common Prefix

Start with the first word as the candidate prefix, then shrink it from the
right until every other word starts with it. An empty list, or a prefix that
shrinks to nothing, gives an empty string.

Run:

```bash
python3 day-20/longest_common_prefix.py
```
