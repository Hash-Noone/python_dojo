"""
Drill 12: Greatest Common Divisor
Module: 01-recursion
"""


def gcd(a: int, b: int) -> int:
    """
    Recursively calculates the greatest common divisor using the Euclidean algorithm.

    Args:
        a (int): First integer.
        b (int): Second integer.

    Returns:
        int: Non-negative greatest common divisor.

    Raises:
        TypeError: If arguments are not integers.
    """
    if not isinstance(a,int) or not isinstance(b,int) or isinstance(a,bool) or isinstance(b,bool):
        raise TypeError
    return abs(a) if b == 0 else gcd(b,a%b)