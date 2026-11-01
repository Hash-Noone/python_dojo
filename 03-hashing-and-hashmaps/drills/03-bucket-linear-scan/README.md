# Drill 03: Bucket Linear Scan 🔍

## Purpose
Master the low-level logic of scanning a collision bucket without using Python's built-in `dict` or `set`.

---

## Mental Model
In separate chaining, each table slot stores a **bucket** (a list of key-value pairs):
```text
bucket = [("cat", 42), ("act", 99)]
```
When retrieving or updating a key, the hash table calculates the bucket index, then performs a linear scan through that bucket:
1. Compare each stored key with the target key using `stored_key == target_key`.
2. If found, return its value (or update its value in-place).
3. If the loop ends without a match, the key does not exist.

---

## Instructions
In `exercise.py`, implement three standalone bucket functions operating on a bucket list `list[tuple[str, any]]`:
1. `bucket_get(bucket: list, key: str) -> tuple[bool, any]`: Returns `(True, value)` if found, else `(False, None)`.
2. `bucket_put(bucket: list, key: str, value: any) -> bool`: Updates value in-place if key exists and returns `False` (no insertion). If key does not exist, appends `(key, value)` and returns `True` (new insertion).
3. `bucket_delete(bucket: list, key: str) -> bool`: Removes the pair if key exists and returns `True`. Returns `False` if not found.

**Constraint**: You are strictly forbidden from converting the bucket to a `dict` or `set`.
