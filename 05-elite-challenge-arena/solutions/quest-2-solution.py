"""MASTER SOLUTION: Quest 2 — Big O: Growth, Not Guesswork (25 Marks)"""

# ==============================================================================
# PART A: Analyze (9 Marks)
# ==============================================================================
PART_A_ANALYSIS = """
1. Implementation A (Nested Loops):
   - Worst-Case Time Complexity: O(n^2)
     Created by the outer loop running n times and inner loop running (n - 1), (n - 2), ..., 1 times,
     performing n(n - 1)/2 index lookups and equality checks items[i] == items[j].
   - Auxiliary Space Complexity: O(1)
     Only uses two integer index pointers (i, j).

2. Implementation B (Hash Set):
   - Expected Time Complexity: O(n) [Worst-case O(n^2) under pathological hash collisions]
     Created by iterating through items once (n iterations). Each set lookup `item in seen`
     and insertion `seen.add(item)` takes expected O(1) time.
   - Auxiliary Space Complexity: O(n)
     The set stores up to n distinct elements in memory.

3. Implementation C (Sorting):
   - Worst-Case Time Complexity: O(n log n)
     Created by Python's Timsort algorithm (`sorted(items)`), which runs in O(n log n) time.
     The subsequent single linear pass over the sorted array takes O(n) time.
   - Auxiliary Space Complexity: O(n)
     `sorted()` allocates and returns a new list of length n. (Timsort also requires up to O(n) scratch space).
"""

# ==============================================================================
# PART B: Predict Before Running (5 Marks)
# ==============================================================================
PART_B_PREDICTION = """
1. Early Returns:
   - When the first two items are equal:
     * Implementation A returns True on its very first comparison (i=0, j=1), performing exactly 1 check: O(1).
     * Implementation B returns True on the second element (i=1), performing 1 check and 1 insert: O(1).
     * Implementation C CANNOT return early! It must sort the entire 10,000-item list via sorted() first before checking neighbors. It takes full O(n log n) time regardless.

2. Most Work on 10,000 Distinct Values:
   - Implementation A performs the most work by far. For n = 10,000, it executes:
     10,000 * 9,999 / 2 = ~50,000,000 inner loop iterations, while B performs ~10,000 iterations and C performs ~133,000 comparisons.

3. Big O vs Wall-Clock Stopwatch:
   - Big O models the asymptotic rate of growth of resource consumption as n approaches infinity; it does NOT measure raw seconds.
   - Big O intentionally drops constant factors, CPU instruction cycles, hardware cache locality, branch prediction, and memory allocation overhead.
"""

# ==============================================================================
# PART C: Correct the Misconception (5 Marks)
# ==============================================================================
PART_C_MISCONCEPTION = """
The student's error confuses the cost of a SINGLE primitive operation with the AGGREGATE cost of an algorithm.

While an individual set membership check (`item in seen`) takes expected O(1) time:
- The function executes that O(1) check inside a loop that runs up to n times.
- By the Multiplication Rule of algorithmic complexity:
  n iterations * O(1) per check = O(n) total expected time.

Calling an algorithm O(1) means its runtime remains strictly constant whether n = 10 or n = 10,000,000, which is demonstrably false here.
"""

# ==============================================================================
# PART D: Make an Engineering Choice (6 Marks)
# ==============================================================================
PART_D_ENGINEERING_CHOICE = """
Recommendation for Millions of Records in Production:

1. Primary Recommendation: Implementation B (Hash Set / Streaming Seen Set)
   - Reason: O(n) expected time is asymptotically superior to O(n log n). For 10,000,000 records, O(n) requires ~10 million steps, whereas O(n log n) requires ~230 million operations.
   - Streaming Early Return: It can return immediately as soon as a duplicate appears in an incoming data stream.

2. Critical Engineering Trade-off:
   - Memory Consumption: If the 10,000,000 records are 64-bit integers or long strings, storing them in a Python set requires hundreds of megabytes (or gigabytes) of RAM.
   - If memory is severely constrained (e.g., embedded worker or huge dataset on disk):
     We would choose external sort-merge (variant of C), accepting O(n log n) compute time to achieve O(1) or bounded chunk memory.
   - Hostile Input / Hash DOS: If inputs are untrusted and attacker-controlled, custom hash collision attacks could degrade the hash set toward O(n^2), which Python mitigates with SipHash randomized hash seeds.
"""
