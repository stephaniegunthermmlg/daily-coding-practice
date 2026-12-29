# Day 25: Missing Number

Given `n` distinct numbers taken from `0..n`, find the one that is
missing. XOR-ing every index `0..n` together with every value cancels
each present number (`x ^ x = 0`), leaving only the missing one.
One pass, constant extra space.

Run:

```bash
python3 day-25/missing_number.py
```
