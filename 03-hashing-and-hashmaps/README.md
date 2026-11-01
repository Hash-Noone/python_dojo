# Module 03: Hashing & Hash Maps 🗝️

> *"To find a needle in a haystack, don't search the hay. Build a machine that calculates the exact coordinate where needles must go."*

A **Hash Map** (or hash table) is the single most important and heavily used data structure in Python. It powers Python's `dict`, `set`, variable scopes (`locals()`, `globals()`), module imports, and object attribute lookup (`__dict__`).

At its core, a hash map answers one fundamental question:
**How can we retrieve, insert, and delete data in $O(1)$ constant time without allocating infinite contiguous memory?**

---

## 🧠 The First-Principles Mental Model: How Hashing Actually Works

### 1. The Array Dilemma vs. Key-Value Association
In computer memory, an **Array** (or Python list) gives instant $O(1)$ random access **only if you know the integer index**:
```text
memory_address = base_address + (index * element_size)
```
If your keys are arbitrary strings, tuples, or objects (e.g., `"alice"`, `"user_4810"`, `(10, 20)`), they are not integer indices. 

The naive solution—scanning a list of pairs `[("alice", 10), ("bob", 20)]`—requires $O(n)$ linear search. 
**Hashing bridges this gap**: it turns any arbitrary key into an integer array index in $O(1)$ time.

---

## ⚙️ The Three Pillars of a Hash Map

Every hash table relies on three sequential mechanisms:

```text
+--------------+       1. Hash Function        +-----------------+
|  Key (e.g.   |  ------------------------->   | Large Integer   |
|   "cat")     |                               | (e.g. 312, 109) |
+--------------+                               +-----------------+
                                                        |
                                                        | 2. Compression / Modulo (% capacity)
                                                        v
                                               +-----------------+
                                               | Bucket Index    |
                                               | (e.g. index 3)  |
                                               +-----------------+
                                                        |
                                                        | 3. Collision Handling
                                                        v
                                          +---------------------------+
                                          | Array of Buckets          |
                                          | [0]: ...                  |
                                          | [1]: ...                  |
                                          | [2]: ...                  |
                                          | [3]: [("cat", 42)]        |
                                          | [4]: ...                  |
                                          | [5]: ...                  |
                                          | [6]: ...                  |
                                          +---------------------------+
```

### 1. The Hash Function $h(k)$
A hash function takes a key and deterministically converts it into an integer:
- **Deterministic**: The same key *must always* produce the exact same integer during the program's run.
- **Uniform Distribution**: Keys should be scattered evenly across the entire integer range to minimize clumping.
- **Fast**: Computing the hash should take $O(1)$ time relative to table size (proportional only to the key's length).

A simple pedagogical hash function:
$$\text{hash}(key) = \sum_{i=0}^{m-1} \text{ord}(char_i)$$

### 2. The Compression (Bucket Indexing)
Because hash integers can be massive (or negative), we wrap them within the bounds of our table array using the modulo operator:
$$\text{bucket\_index} = \text{hash}(key) \pmod{\text{capacity}}$$

For example, with `capacity = 7`:
- `"cat"`: `ord('c') + ord('a') + ord('t') = 99 + 97 + 116 = 312`
- `312 % 7 = 4` $\rightarrow$ Bucket Index = `4`.

### 3. Collision Resolution: Dealing with the Pigeonhole Principle
**The Pigeonhole Principle states**: If you have more pigeons than pigeonholes, at least one pigeonhole must contain multiple pigeons.

Since there are infinitely many possible keys and only a finite number of buckets (e.g., 7), **collisions are mathematically guaranteed to happen**:
- `"cat"`: ASCII sum = 312 $\rightarrow$ `312 % 7 = 4`
- `"act"`: ASCII sum = 312 $\rightarrow$ `312 % 7 = 4`

Both `"cat"` and `"act"` map to bucket 4!

There are two primary ways to resolve collisions:
1. **Separate Chaining (Open Hashing)**: Each slot in the array contains a bucket (linked list or dynamic array). If multiple keys collide, they are simply appended to the list at that slot.
2. **Open Addressing (Closed Hashing)**: All entries live directly in the main array. If a slot is occupied, the table searches for another slot according to a probe sequence:
   - **Linear Probing**: $(h(k) + i) \pmod C$
   - **Quadratic Probing**: $(h(k) + c_1 i + c_2 i^2) \pmod C$
   - **Double Hashing**: $(h_1(k) + i \cdot h_2(k)) \pmod C$

---

## 📈 Load Factor ($\alpha$) & The Mechanics of $O(1)$

The **Load Factor** $\alpha$ measures how full the hash table is:
$$\alpha = \frac{n}{k} = \frac{\text{number of occupied items}}{\text{total bucket capacity}}$$

- If $\alpha$ is too high ($\alpha > 0.75$), collisions multiply, buckets grow long, and operations degrade toward $O(n)$ linear time.
- If $\alpha$ is kept small ($\alpha \le 0.70$), the expected length of any bucket is a small constant $O(1)$.

### The Rehash / Dynamic Resize
When $\alpha$ exceeds a threshold (typically $0.70$), the table:
1. Allocates a new array with double the capacity ($2 \times capacity$).
2. **Rehashes every single existing key** into the new array (because $hash(k) \pmod{new\_capacity}$ produces new bucket indices!).
3. Replaces the old storage.

Because resizing happens infrequently (exponential intervals: 8, 16, 32, 64...), the amortized time complexity for insertions remains strictly **$O(1)$**.

---

## 🐍 Python's Internal Implementation (Python 3.7+ Compact Dict)

Prior to Python 3.6, Python used a sparse open-addressing table where empty slots took up 24 bytes each.

In modern Python:
- An `indices` array holds sparse small integers (e.g. `[-1, 0, -1, 1, -1]`).
- An `entries` array holds dense key-value records `[hash, key, value]` in insertion order.

This architectural shift achieved:
1. **20% to 25% memory reduction**.
2. **Deterministic insertion ordering** (guaranteed by language specification in Python 3.7+).
3. Fast iteration directly over the compact array.

---

## 🎯 The 20 Progressive Drills in this Module

| # | Drill Name | Focus Concept |
|---|---|---|
| **01** | `01-manual-hash-function` | ASCII summation, deterministic hashing, modulo reduction |
| **02** | `02-collision-detection-and-pigeonhole` | Hash slot collisions, anagram collisions, bucket collisions |
| **03** | `03-bucket-linear-scan` | Pure list bucket scanning, key comparison vs hash index |
| **04** | `04-separate-chaining-hashmap` | Complete HashMap: `put`, `get`, `delete`, in-place update |
| **05** | `05-load-factor-and-metrics` | Calculating $\alpha = n / k$, tracking sizes, collision statistics |
| **06** | `06-linear-probing-hashmap` | Open addressing, probe sequences, tombstone markers for deletion |
| **07** | `07-quadratic-probing-hashmap` | Eliminating primary clustering via quadratic probe steps |
| **08** | `08-dynamic-resizing-and-rehash` | Automatic table doubling at $\alpha > 0.70$ and key redistribution |
| **09** | `09-custom-hashable-object` | The `__hash__` and `__eq__` contract, immutability requirements |
| **10** | `10-hashset-from-scratch` | Pure HashSet: `add`, `contains`, `remove`, union, intersection |
| **11** | `11-two-sum-one-pass` | Complement tracking with single-pass hash lookups |
| **12** | `12-group-anagrams-by-signature` | Canonical character-count tuple hashing |
| **13** | `13-first-unique-character` | Frequency and index tracking in $O(n)$ time |
| **14** | `14-longest-consecutive-sequence` | Sequence discovery in $O(n)$ without sorting |
| **15** | `15-subarray-sum-equals-k` | Prefix-sum frequency mapping for continuous subsegments |
| **16** | `16-lru-cache-hash-and-dll` | Least Recently Used Cache: HashMap + Doubly Linked List |
| **17** | `17-lfu-cache` | Least Frequently Used Cache: dual hash maps with frequency buckets |
| **18** | `18-consistent-hashing-ring` | Virtual nodes and distributed ring partitioning |
| **19** | `19-bloom-filter` | Probabilistic hashing, bit arrays, false-positive calculations |
| **20** | `20-ordered-dictionary-compact` | Python 3.7+ compact dict architecture (sparse index + dense entries) |
