"""MASTER SOLUTION: Quest 3 — Hashing & Hash Maps: Build the Mechanism (25 Marks)"""

# ==============================================================================
# PART A: Calculate (5 Marks)
# ==============================================================================
PART_A_CALCULATION = """
Formula: sum(ord(char) for char in key) % 7

1. 'cat':
   ord('c') = 99
   ord('a') = 97
   ord('t') = 116
   Sum = 99 + 97 + 116 = 312
   312 % 7 = 4   (312 = 44 * 7 + 4)
   Slot Index: 4

2. 'act':
   ord('a') = 97
   ord('c') = 99
   ord('t') = 116
   Sum = 97 + 99 + 116 = 312
   312 % 7 = 4
   Slot Index: 4

3. 'dog':
   ord('d') = 100
   ord('o') = 111
   ord('g') = 103
   Sum = 100 + 111 + 103 = 314
   314 % 7 = 6   (314 = 44 * 7 + 6)
   Slot Index: 6

4. 'god':
   ord('g') = 103
   ord('o') = 111
   ord('d') = 100
   Sum = 103 + 111 + 100 = 314
   314 % 7 = 6
   Slot Index: 6
"""

# ==============================================================================
# PART B: Reason About Collisions (5 Marks)
# ==============================================================================
PART_B_REASONING = """
1. Collisions Identified:
   - 'cat' and 'act' collide at slot index 4.
   - 'dog' and 'god' collide at slot index 6.

2. Why Collisions Occur (Pigeonhole Principle):
   - The key space (all possible string sequences) is infinite.
   - The table slot capacity is finite (7 slots).
   - By the Pigeonhole Principle, if you place n items into k buckets where n > k, at least one bucket must hold >= 2 items.
   - Furthermore, addition is commutative: any anagram pair (like 'cat'/'act') produces the exact same sum, guaranteeing a collision in this naive hash function.

3. Why Matching Index != Matching Key:
   - A hash function is a many-to-one projection. Different keys frequently yield the same integer remainder.
   - Therefore, knowing which bucket an item lives in only narrows search space to that bucket; we MUST compare actual keys (`key == stored_key`) to confirm identity.
"""

# ==============================================================================
# PART C: Implement SeparateChainingHashMap (10 Marks)
# ==============================================================================
class SeparateChainingHashMap:
    """A 7-slot hash map using separate chaining (list of lists) without dict/set."""

    def __init__(self, capacity: int = 7) -> None:
        self.capacity = capacity
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key: str) -> int:
        return sum(ord(char) for char in key) % self.capacity

    def put(self, key: str, value: any) -> None:
        """Inserts or updates the value associated with key."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value  # Update in-place
                return
        bucket.append([key, value])

    def get(self, key: str) -> any:
        """Retrieves value associated with key, or None if not found."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key: str) -> bool:
        """Deletes key. Returns True if deleted, False if not found."""
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                return True
        return False

# ==============================================================================
# PART D: Analyze (5 Marks)
# ==============================================================================
PART_D_ANALYSIS = """
1. Expected Time Complexity:
   - Under Simple Uniform Hashing Assumption (SUHA), keys are distributed evenly across buckets.
   - Average bucket length is the load factor alpha = n / k.
   - If alpha is kept bounded by resizing, bucket scans take O(1 + alpha) = expected O(1) time.

2. Worst-Case Time Complexity:
   - If all n keys hash to the same bucket index (due to poor hash distribution or deliberate collision attack),
     that bucket becomes a linear linked list / array of length n.
   - Searching or deleting from that bucket requires scanning all n items: worst-case O(n) time.

3. Table Capacity vs O(1) Guarantees:
   - Increasing capacity reduces the average load factor alpha = n / k, drastically decreasing the probability of collisions.
   - However, table size alone CANNOT prevent worst-case O(n) if the hash function maps all inputs to a single slot. Worst-case guarantees require high-entropy cryptographic/universal hashing or self-balancing bucket trees (like Java 8's TreeMap red-black bucket conversion).
"""
