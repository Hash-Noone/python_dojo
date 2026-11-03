# Drill 02: Collision Detection & The Pigeonhole Principle 🕊️

## Purpose
Understand why hash collisions are inevitable and write a diagnostic tool that analyzes how a hash function distributes a list of keys across buckets.

---

## Mental Model
Because the universe of possible string keys is infinite, but the number of bucket slots $C$ is finite, multiple keys will inevitably produce the exact same bucket index:
$$\text{hash}(k_1) \pmod C = \text{hash}(k_2) \pmod C$$

This is a **collision**. A hash function alone cannot distinguish between colliding keys; the hash table must retain the original keys and verify equality using `==`.

---

## Instructions
1. Implement `analyze_collisions(keys: list[str], capacity: int = 7) -> dict` in `exercise.py`.
2. Map each key into its slot using the ASCII-sum modulo function: `sum(ord(c) for c in key) % capacity`.
3. Return a dict with the following format (without using `collections.Counter`):
   ```python
   {
       "slots": {slot_idx: [list of keys in this slot]},
       "collision_count": int,  # total keys that arrived at already-occupied slots
       "max_bucket_depth": int, # largest number of keys in any single slot
   }
   ```
4. Verify tests pass.
