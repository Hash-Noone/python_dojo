# Explanation: Drill 11 — Two Sum

### The Paradigm Shift
Instead of looking forward in the array for every element ($O(n^2)$), we store history in a hash map and check backward in $O(1)$. Total runtime drops to $O(n)$ with $O(n)$ space.
