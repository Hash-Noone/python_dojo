"""QUEST 1 — Recursion: Follow the Calls (20 Marks)

Learning Target:
    Understand base cases, recursive cases, call stacks, return values,
    and progress toward termination.

A student writes this function to add the integers from 1 through n:

def total(n):
    if n == 1:
        return 1
    return n + total(n - 1)
"""

# ==============================================================================
# PART A: Trace It (5 Marks)
# ==============================================================================
"""
Without running the code, trace total(4).
List the calls in the order they begin (winding phase),
then show how the return values travel back (unwinding phase).

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_A_TRACE = """
# TODO: Write your step-by-step trace of total(4) here.
# 1. Call Order (Winding Phase):
# 2. Return Order (Unwinding Phase):
"""


# ==============================================================================
# PART B: Find the Problem & Fix It (5 Marks)
# ==============================================================================
"""
What happens for total(0) and total(-3)?
Rewrite the function as total_safe(n) so:
- Negative inputs raise ValueError("n must be non-negative")
- Zero returns 0
- Non-integer inputs raise TypeError("n must be an integer")
"""

def total_safe(n: int) -> int:
    """Recursively computes the sum of integers from n down to 1 safely.
    
    Raises:
        TypeError: If n is not an int (or is a bool).
        ValueError: If n < 0.
    """
    # TODO: Implement total_safe(n)
    pass


# ==============================================================================
# PART C: Explain Termination (5 Marks)
# ==============================================================================
"""
In your own words:
1. Distinguish the base case from the recursive case.
2. Explain why each call must move strictly toward a stopping condition.
3. What failure occurs in Python if the stopping condition is never reached?

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_C_EXPLANATION = """
# TODO: Write your explanation here.
# 1. Base Case vs Recursive Case:
# 2. Progress Toward Termination:
# 3. Failure Mode:
"""


# ==============================================================================
# PART D: Code It — countdown_sum(n) (5 Marks)
# ==============================================================================
"""
Write countdown_sum(n), which recursively returns the sum of odd positive
integers from n down to 1. Return 0 for n <= 0.

Constraints:
- Pure recursion only.
- Strict Forbidden List: No `for`, `while`, `sum()`, `count()`, or list comprehensions.

Examples:
    countdown_sum(5) -> 9 (5 + 3 + 1)
    countdown_sum(4) -> 4 (3 + 1)
    countdown_sum(1) -> 1
    countdown_sum(0) -> 0
    countdown_sum(-5) -> 0
"""

def countdown_sum(n: int) -> int:
    """Recursively returns the sum of odd positive integers from n down to 1."""
    # TODO: Implement countdown_sum(n) purely recursively
    pass
