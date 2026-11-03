# QUEST 5 — Reflection & Debugging (10 Marks Exemplar)

---

### Part 1: Conceptual Reflection (5 Marks)

1. **The Concept Found Hardest:**  
   > Open addressing deletion with tombstone markers vs. separate chaining bucket deletion.

2. **First Incorrect Assumption:**  
   > I originally assumed that deleting a key from an open-addressing linear-probing hash table could simply be done by resetting the slot back to `None`.

3. **The Concrete Evidence That Changed My Mind:**  
   > When I inserted `'cat'`, `'act'`, and `'tac'` (which all collided at the same initial index), deleted `'cat'` by setting its slot to `None`, and then tried to call `get('tac')`, the probe loop immediately halted at the empty `None` slot and returned `None`! `'tac'` became invisible even though it was present in the table.

---

### Part 2: Regression Prevention Test Design (5 Marks)

- **Target Function/Class:** `LinearProbingHashMap.delete` and `LinearProbingHashMap.get`
- **Specific Input / Edge Case:**  
  ```python
  table = LinearProbingHashMap(capacity=7)
  table.put("cat", 1)  # slot 4
  table.put("act", 2)  # probe to slot 5
  table.delete("cat")  # leaves _TOMBSTONE at slot 4
  assert table.get("act") == 2  # probe must continue past tombstone to find 'act'
  ```
- **Predicted Output:** `2` (probe must continue past tombstone, not terminate as if empty).
- **Guarantee Sentence:**  
  > This test guarantees that deletion preserves the continuity of collision probe chains for subsequent keys hashing past the deleted slot.

---

### 📝 Learner Review Notes (Completed Exemplar)

- **The concept I understand best is:**  
  *The winding and unwinding phases of recursion and how stack frames pause awaiting child returns.*
- **The concept I need to revisit is:**  
  *Designing amortized O(1) resizing policies to prevent table thrashing around threshold boundaries.*
- **One bug I found and fixed in this Dojo was:**  
  *Forgetting to return the result of `func(*args, **kwargs)` inside a decorator wrapper, causing callers to receive `None`.*
- **One question I can now answer without memorizing is:**  
  *Why set membership lookup is expected O(1), but checking duplicates across an n-element array is O(n) total time with O(n) space.*
