"""QUEST 3 — Hashing & Hash Maps: Build the Mechanism (25 Marks)

Learning Target:
    Understand keys, hash indexes, collisions, buckets, and why a hash map
    still needs to compare keys.

Rules & Constraints:
    You may use lists, tuples, loops, and conditionals.
    You may NOT use `dict` or `set` anywhere in this quest!

The Hash Function provided:
"""

def hash_key(key: str) -> int:
    """Computes a bucket index from 0 to 6 using ASCII summation modulo 7."""
    return sum(ord(char) for char in key) % 7


# ==============================================================================
# PART A: Calculate (5 Marks)
# ==============================================================================
"""
Manually calculate the slot index for 'cat', 'act', 'dog', and 'god'.
Show the ASCII character-code sum and the modulo 7 remainder for each.

ASCII Reference:
  'a' = 97, 'c' = 99, 't' = 116
  'd' = 100, 'o' = 111, 'g' = 103

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_A_CALCULATION = """
# TODO: Show your manual math:
# 'cat':
# 'act':
# 'dog':
# 'god':
"""


# ==============================================================================
# PART B: Reason About Collisions (5 Marks)
# ==============================================================================
"""
1. Identify any collisions from Part A.
2. Explain why different strings can map to the same index (Pigeonhole Principle).
3. Why does a matching hash index NOT prove that two keys are equal?

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_B_REASONING = """
# TODO: Write your answers here:
# 1. Collisions identified:
# 2. Why collisions happen:
# 3. Why matching index != matching key:
"""


# ==============================================================================
# PART C: Implement SeparateChainingHashMap (10 Marks)
# ==============================================================================
"""
Build a 7-slot hash map using separate chaining.
Implement:
- put(key, value): Inserts key-value pair. If key already exists, updates value in-place without duplicating!
- get(key): Returns value for key, or None if key is missing.
- delete(key): Removes key-value pair. Returns True if deleted, False if key was not found.

Remember:
- NO `dict` or `set` allowed! Use a list of lists holding [key, value] pairs or tuples.
"""

class SeparateChainingHashMap:
    """A 7-slot hash map using separate chaining to resolve collisions."""

    def __init__(self, capacity: int = 7) -> None:
        self.capacity = capacity
        # TODO: Initialize self.buckets as a list of empty lists
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key: str) -> int:
        return sum(ord(char) for char in key) % self.capacity

    def put(self, key: str, value: any) -> None:
        """Inserts or updates the value associated with key."""
        # TODO: Implement put without dict/set
        pass

    def get(self, key: str) -> any:
        """Retrieves value associated with key, or None if not found."""
        # TODO: Implement get without dict/set
        pass

    def delete(self, key: str) -> bool:
        """Deletes key. Returns True if deleted, False if not found."""
        # TODO: Implement delete without dict/set
        pass


# ==============================================================================
# PART D: Analyze (5 Marks)
# ==============================================================================
"""
1. Explain the expected time complexity of get/put under reasonable uniform hashing.
2. What is the worst-case time complexity if all keys land in one bucket, and why?
3. How does increasing table capacity help, and why does it NOT guarantee O(1) in the worst case?

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_D_ANALYSIS = """
# TODO: Write your analysis here:
# 1. Expected time complexity:
# 2. Worst-case time complexity:
# 3. Table capacity vs O(1) guarantees:
"""
