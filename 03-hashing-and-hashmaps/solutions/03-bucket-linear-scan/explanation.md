# Explanation: Drill 03 — Bucket Linear Scan

### Key Invariants
1. **Tuples are Immutable**: Since tuples cannot be modified in-place, updating a bucket entry requires re-assigning that slot in the list: `bucket[i] = (key, value)`.
2. **Scan Cost**: Scanning a bucket of length $b$ takes $O(b)$ operations. When a hash table is properly sized and load factor is kept small, $b$ is bounded by a constant, ensuring $O(1)$ expected performance.
