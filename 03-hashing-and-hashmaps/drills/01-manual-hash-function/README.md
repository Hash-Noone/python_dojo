# Drill 01: Manual Hash Function 🔢

## Purpose
Understand the first stage of a hash table: deterministically converting an arbitrary string key into a bounded integer index using character codes and modular arithmetic.

---

## Mental Model
Computers store characters as integer ASCII/Unicode code points:
- `'a'` = 97
- `'b'` = 98
- `'c'` = 99

A polynomial or additive character-code sum reduces a string to a single raw integer:
$$\text{raw\_hash} = \sum_{i=0}^{m-1} \text{ord}(\text{char}_i)$$

To place that integer inside a table of size $C$, we constrain it using the modulo operator:
$$\text{slot} = \text{raw\_hash} \pmod C$$

---

## Instructions
1. Implement `hash_key(key: str, capacity: int = 7) -> int` in `exercise.py`.
2. Validate that `key` is a string and `capacity` is a positive integer ($> 0$).
3. Return the modulo index: `sum(ord(c) for c in key) % capacity`.
4. Run `python -m unittest test_exercise.py`.
