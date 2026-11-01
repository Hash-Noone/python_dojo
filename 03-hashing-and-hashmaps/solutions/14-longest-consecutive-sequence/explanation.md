# Explanation: Drill 14 — Longest Consecutive Sequence
Checking `num - 1 not in num_set` ensures the inner `while` loop runs only from genuine streak roots. Elements inside a streak are never re-checked, maintaining total $O(n)$ time.
