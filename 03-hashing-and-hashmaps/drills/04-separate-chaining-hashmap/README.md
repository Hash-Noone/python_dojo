# Drill 04: Separate Chaining Hash Map 🏗️

## Purpose
Build a complete, fully functioning 7-slot Hash Map from scratch using separate chaining.

---

## Mental Model
```text
Table (capacity = 7):
Index 0: []
Index 1: []
Index 2: []
Index 3: []
Index 4: [("cat", 10), ("act", 20)]   <-- Collision handled via chaining!
Index 5: []
Index 6: [("dog", 99)]
```

---

## Instructions
In `exercise.py`, implement the class `ChainingHashMap`:
- `__init__(self, capacity: int = 7)`: Initializes a fixed-size list of empty buckets.
- `put(self, key: str, value: any) -> None`: Inserts or updates the key-value pair.
- `get(self, key: str) -> any`: Returns the value for key, or `None` if missing.
- `delete(self, key: str) -> bool`: Removes key if present (returning `True`), else returns `False`.
- `__len__(self) -> int`: Returns the total number of key-value pairs stored.
- `__contains__(self, key: str) -> bool`: Enables `key in my_map` syntax.

**Constraints**:
- You may NOT use `dict` or `set`.
- Use the ASCII modulo hash function: `sum(ord(c) for c in key) % self.capacity`.
