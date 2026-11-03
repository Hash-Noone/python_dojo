# Explanation: Drill 06 — Linear Probing & Tombstones

### Probe Lifecycle
1. **Search (`get`)**: We calculate $h(key)$ and step forward. If we hit `_TOMBSTONE`, we MUST keep going. We stop only when we hit `None` (proof that the key was never inserted past here) or find the key.
2. **Insertion Optimization**: During `put`, we record the `first_tombstone` we encounter. If the key doesn't already exist further down the probe chain, we place the new item into that earlier recycled tombstone slot!
