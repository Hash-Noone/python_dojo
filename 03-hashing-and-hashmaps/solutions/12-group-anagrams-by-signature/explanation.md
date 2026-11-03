# Explanation: Drill 12 — Anagram Grouping

### Why Tuple Signature over Sorting?
Sorting each string of length $K$ takes $O(K \log K)$. Building a 26-integer count tuple takes strictly $O(K)$ linear time. Tuples in Python are hashable and can be used directly as dictionary keys.
