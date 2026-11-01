# Explanation: Drill 02 — Collision Detection

### Understanding the Collision Count
When the first item lands in a bucket (e.g. `"cat"` into slot 4), no collision has occurred.
When a second item arrives at slot 4 (e.g. `"act"`), it collides with `"cat"`, incrementing `collision_count`.

### Significance
This demonstrates why naive hash functions that merely sum character codes are prone to **anagram collisions** (`cat`, `act`, `tac` all have the exact same ASCII sum 312). Real production hash functions (like Python's SipHash) incorporate position-dependent multipliers and secret random seeds to prevent such clustering.
