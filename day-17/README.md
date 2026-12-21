# Day 17: Merge Intervals

Merge all overlapping (or touching) `[start, end]` intervals into a
sorted list of disjoint intervals.

## Approach

1. Sort the intervals by their start value.
2. Walk through them once, keeping the last merged interval.
3. If the current interval starts before (or at) the last merged
   interval's end, extend that end; otherwise start a new interval.

Sorting dominates the cost, so the running time is O(n log n) and the
extra space is O(n) for the result.

## Run

```bash
python3 day-17/merge_intervals.py
```

The script runs a few `assert` self-tests (empty input, a single
interval, unsorted input, a contained interval, and touching
intervals) and prints an example result.
