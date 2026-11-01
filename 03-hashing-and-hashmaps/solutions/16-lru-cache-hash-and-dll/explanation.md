# Explanation: Drill 16 — LRU Cache
Using dummy sentinel head/tail nodes eliminates boundary checks for empty lists. Every lookup and eviction runs in $O(1)$ time and $O(\text{capacity})$ memory.
