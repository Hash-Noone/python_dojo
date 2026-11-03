# Drill 19: Bloom Filter (Probabilistic Hashing) 🌸

## Purpose
Build a space-efficient probabilistic data structure that tests set membership with **zero false negatives** and a controlled false-positive probability.

---

## Mental Model
A Bloom filter uses an array of $M$ bits and $K$ independent hash functions:
1. `add(item)`: Hash `item` with all $K$ functions. Set bits at those indices to `1`.
2. `contains(item)`: Check all $K$ bit positions. If **any** bit is `0`, the item is **guaranteed NOT in the set**. If all are `1`, the item **might be in the set**.
