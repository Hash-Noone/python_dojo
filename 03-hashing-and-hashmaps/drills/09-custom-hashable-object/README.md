# Drill 09: Custom Hashable Object (`__hash__` and `__eq__`) 🏷️

## Purpose
Understand Python's object hashing contract and implement custom classes usable as dictionary keys or in sets.

---

## Mental Model
In Python, for an object to be hashable:
1. **The Equality Rule**: If `obj1 == obj2`, then `hash(obj1) == hash(obj2)` **MUST ALWAYS** be True. (The converse is not required due to collisions).
2. **Immutability Requirement**: An object's hash value must never change during its lifetime. If an object is mutable, its hash could change while it sits in a hash map bucket, making it impossible to ever find again!

---

## Instructions
In `exercise.py`, implement an immutable 2D grid point `Point`:
- `__init__(self, x: int, y: int)`: Raises `TypeError` if non-integers.
- `__eq__(self, other)`: Returns `True` if `other` is a `Point` with identical `x` and `y`.
- `__hash__(self)`: Combines coordinates into a deterministic hash.
- Make attributes immutable (`x` and `y` cannot be reassigned).
