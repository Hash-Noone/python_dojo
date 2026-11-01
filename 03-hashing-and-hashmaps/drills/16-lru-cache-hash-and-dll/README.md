# Drill 16: LRU Cache (HashMap + Doubly Linked List) ⚡

## Purpose
Build an industry-standard Least Recently Used (LRU) Cache achieving strictly $O(1)$ `get` and $O(1)$ `put` by combining a Hash Map with a Doubly Linked List.

---

## Architecture
- **Doubly Linked List**: Keeps access ordering. Most recently used node is moved to the `head`; least recently used node is evicted from the `tail`.
- **Hash Map**: Maps `key -> Node` for instantaneous $O(1)$ node lookups.
