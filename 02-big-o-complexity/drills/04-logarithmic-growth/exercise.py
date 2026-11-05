"""
Drill 04: Logarithmic Growth
Module: 02-big-o-complexity
"""


def count_divisions(n: int) -> int:
    """
    Returns the number of times n can be divided by 2 until it reaches 1.

    Raises:
        ValueError: If n <= 0.
    """
    if n <= 0:
        raise ValueError
    return 0 if n == 1 else 1 + count_divisions(n//2)
