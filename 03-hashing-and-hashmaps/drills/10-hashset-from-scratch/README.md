# Drill 10: Hash Set From Scratch 🧺

## Purpose
Build a pure `HashSet` without using Python's `set` or `dict`, implementing core collection operations in $O(1)$ time.

---

## Instructions
In `exercise.py`, implement `CustomHashSet`:
- `add(self, item: str) -> bool`: Adds item. Returns `True` if newly added, `False` if already existed.
- `contains(self, item: str) -> bool`
- `remove(self, item: str) -> bool`: Returns `True` if removed, `False` if not present.
- `union(self, other: 'CustomHashSet') -> 'CustomHashSet'`
- `intersection(self, other: 'CustomHashSet') -> 'CustomHashSet'`
