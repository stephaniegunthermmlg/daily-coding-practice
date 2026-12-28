# Day 24: Majority Element

Find the value that appears more than `n // 2` times. Boyer-Moore
voting keeps one candidate and a counter: matching values increment
it, different values decrement it, and at zero the next value becomes
the candidate. A true majority can never be cancelled out, so it
survives to the end. One pass, constant extra space.

Run:

```bash
python3 day-24/majority_element.py
```
