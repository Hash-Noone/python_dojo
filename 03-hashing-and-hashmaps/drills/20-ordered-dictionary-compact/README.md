# Drill 20: Compact Ordered Dictionary (Python 3.7+ Model) 🐍

## Purpose
Implement the modern Python compact dictionary architecture: a sparse indices array pointing into a dense entries array, achieving both 25% memory reduction and guaranteed insertion ordering.

---

## Architectural Breakdown
```text
Sparse Indices Array (hash % capacity):
[-1,  0,  -1,  1,  -1,  -1,  2,  -1]
      |        |             |
      v        v             v
Dense Entries Array (stores chronological additions):
0: [hash_a, "apple",  100]
1: [hash_b, "banana", 200]
2: [hash_c, "cherry", 300]
```
