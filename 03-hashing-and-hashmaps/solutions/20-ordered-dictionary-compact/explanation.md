# Explanation: Drill 20 — Compact Dict

### The Genius of Raymond Hettinger's Design
Before Python 3.6, each hash table slot held 24 bytes (hash, key ptr, val ptr). In large tables, 66% of slots were empty, wasting gigabytes of RAM.
Hettinger separated the table into:
1. `indices`: A small array of integers (`int8`, `int16`, or `int32`).
2. `entries`: A 100% full array of records.
Because `entries` only appends when new keys arrive, `dict.keys()` naturally preserves insertion order with zero extra overhead!
