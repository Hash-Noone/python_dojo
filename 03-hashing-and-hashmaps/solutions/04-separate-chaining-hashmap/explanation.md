# Explanation: Drill 04 — Separate Chaining Hash Map

### Design Principles
1. **List of Buckets**: `self._buckets = [[] for _ in range(capacity)]` initializes `capacity` distinct list instances. (Warning: `[[]] * capacity` would create references to the same list!).
2. **Separation of Hash and Equality**: The hash function determines *which bucket* to inspect. Then, Python's `==` equality checks each key inside that bucket.
3. **Explicit Size Tracking**: By updating `self._size` on insertion and deletion, `len(hm)` executes in $O(1)$ constant time instead of summing bucket lengths.
