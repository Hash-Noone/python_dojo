# Explanation: Drill 08 — Dynamic Resizing

### Amortized Analysis Proof
A single resize operation costs $O(n)$ work because all $n$ elements must be rehashed.
However, doubling occurs only after $n/2$ insertions:
$$\text{Amortized Cost per Insertion} = O(1) + \frac{O(n)}{n/2} = O(1) + O(1) = O(1)$$
