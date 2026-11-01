# Drill 08: Dynamic Resizing & Rehashing 🔄

## Purpose
Implement automatic table expansion when load factor $\alpha > 0.70$ to guarantee amortized $O(1)$ operations.

---

## Mental Model
Why can't we simply copy items to the same indices in the larger table?
Because bucket index depends on capacity:
$$\text{index} = \text{hash}(key) \pmod{\text{capacity}}$$

When capacity doubles from 7 to 14, `"cat"` (hash 312) moves from:
- $312 \pmod 7 = 4$
- $312 \pmod{14} = 4$
While `"dog"` (hash 314) moves from:
- $314 \pmod 7 = 6$
- $314 \pmod{14} = 6$
While `"bird"` (hash 418) moves from:
- $418 \pmod 7 = 5$
- $418 \pmod{14} = 12$  <-- New slot!

Every existing item must be **re-hashed** with the new capacity!

---

## Instructions
In `exercise.py`, build `ResizableHashMap`:
- Trigger `_resize(self, new_capacity: int)` whenever `len(self) / self.capacity > 0.70`.
- New capacity should be $2 \times \text{old capacity}$.
