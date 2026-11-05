"""
Drill 02: Safe Factorial
Module: 01-recursion
"""


def factorial(n: int) -> int:
    """
    Recursively calculates n! with strict validation.

    Args:
        n (int): Non-negative integer.

    Returns:
        int: The factorial value.

    Raises:
        ValueError: If n < 0.
        TypeError: If n is not an integer.
    """
    if not (isinstance(n, int) and not isinstance(n, bool)):
        raise TypeError("If n is not an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return 1 if n == 0 else n * factorial(n-1) 
