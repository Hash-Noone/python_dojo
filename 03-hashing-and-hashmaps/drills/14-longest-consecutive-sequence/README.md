# Drill 14: Longest Consecutive Sequence 📏

## Purpose
Find the length of the longest consecutive sequence in an unsorted array in $O(n)$ time without sorting.

---

## Mental Model
Sorting costs $O(n \log n)$. With a hash set:
1. Insert all numbers into a set ($O(n)$).
2. For each number $x$, check if it is the **start of a streak** (i.e. `x - 1 not in num_set`).
3. If it is the start, count forward: $x + 1, x + 2, ...$ until the streak breaks.
4. Each number is visited at most twice $\rightarrow$ strictly $O(n)$ time!
