"""MASTER SOLUTION: Quest 1 — Recursion: Follow the Calls (20 Marks)"""

# ==============================================================================
# PART A: Trace It (5 Marks)
# ==============================================================================
PART_A_TRACE = """
1. Call Order (Winding Phase):
   total(4) -> checks 4 == 1 (False) -> evaluates 4 + total(3)
     total(3) -> checks 3 == 1 (False) -> evaluates 3 + total(2)
       total(2) -> checks 2 == 1 (False) -> evaluates 2 + total(1)
         total(1) -> checks 1 == 1 (True) -> hits base case, returns 1

2. Return Order (Unwinding Phase):
   - total(1) returns 1 to total(2)
   - total(2) completes 2 + 1 = 3, returns 3 to total(3)
   - total(3) completes 3 + 3 = 6, returns 6 to total(4)
   - total(4) completes 4 + 6 = 10, returns 10
"""

# ==============================================================================
# PART B: Find the Problem & Fix It (5 Marks)
# ==============================================================================
def total_safe(n: int) -> int:
    """Recursively computes the sum of integers from n down to 1 safely.
    
    Raises:
        TypeError: If n is not an integer (or is a bool).
        ValueError: If n < 0.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return n + total_safe(n - 1)

# ==============================================================================
# PART C: Explain Termination (5 Marks)
# ==============================================================================
PART_C_EXPLANATION = """
1. Base Case vs Recursive Case:
   - Base Case: The halting condition that returns an immediate, non-recursive value without placing another frame onto the call stack.
   - Recursive Case: The branch that breaks the problem into a smaller subproblem and calls the function again.

2. Progress Toward Termination:
   - Each recursive call must strictly decrement or reduce its state arguments toward the base case. If the distance between the state and the base case does not decrease, the recurrence relation cannot converge.

3. Failure Mode:
   - When termination is unreachable, Python keeps allocating new stack frames until reaching sys.getrecursionlimit() (default ~1000 frames), raising a RecursionError to avoid an unrecoverable C-level stack overflow segmentation fault.
"""

# ==============================================================================
# PART D: Code It — countdown_sum(n) (5 Marks)
# ==============================================================================
def countdown_sum(n: int) -> int:
    """Recursively returns the sum of odd positive integers from n down to 1."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n <= 0:
        return 0
    if n % 2 != 0:
        return n + countdown_sum(n - 2)
    return countdown_sum(n - 1)
