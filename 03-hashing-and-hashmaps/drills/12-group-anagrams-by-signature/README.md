# Drill 12: Group Anagrams by Hash Signature 🔠

## Purpose
Use immutable tuples as canonical hash map keys to group words that share identical character frequencies in $O(N \cdot K)$ time.

---

## Instructions
In `exercise.py`, implement `group_anagrams(words: list[str]) -> list[list[str]]`:
- For each word, generate a 26-element tuple representing counts of `'a'` through `'z'`.
- Group words sharing the same count tuple into lists.
- Return the list of groups (order does not matter).
