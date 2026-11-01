# Drill 11: Two Sum (One-Pass Complement Hash) 🎯

## Purpose
Convert an $O(n^2)$ nested-loop search problem into an optimal $O(n)$ single-pass solution using a hash map.

---

## Instructions
In `exercise.py`, implement `two_sum(nums: list[int], target: int) -> tuple[int, int] | None`:
- For each number `num` at index `i`, its required pair is `complement = target - num`.
- Check if `complement` is already in your lookup map.
- If found, return `(seen[complement], i)`.
- If not, record `seen[num] = i`.
- If no pair exists, return `None`.
