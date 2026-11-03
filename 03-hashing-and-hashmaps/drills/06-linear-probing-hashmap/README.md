# Drill 06: Linear Probing Hash Map (Open Addressing) ➡️

## Purpose
Implement open addressing with linear probing and understand the critical necessity of **Tombstone markers** for deletions.

---

## Mental Model
Unlike separate chaining, open addressing stores entries directly in a single flat array:
```text
Table = [None, ("cat", 10), None, ("act", 20)]
```
If bucket $h(k) \pmod C$ is occupied:
1. Probe index $(h(k) + 1) \pmod C$.
2. Continue stepping $+1$ until an empty slot is found.

### The Deletion Bug & Tombstones
If you simply set an element back to `None` upon deletion, you break the probe chain! Future searches for keys that probed past that slot will prematurely terminate thinking the key doesn't exist.
**Solution**: Replace deleted slots with a special sentinel object (`TOMBSTONE`). Probing continues past tombstones, but new insertions can overwrite them.

---

## Instructions
In `exercise.py`, implement `LinearProbingHashMap`:
- `__init__(self, capacity: int = 11)`
- `put(self, key: str, value: any) -> None`: Raises `OverflowError` if table is full.
- `get(self, key: str) -> any`: Returns `None` if not found.
- `delete(self, key: str) -> bool`: Replaces deleted slot with sentinel `_TOMBSTONE`.
