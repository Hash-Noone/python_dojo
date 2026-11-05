"""
Drill 11: Fast Exponentiation
Module: 01-recursion
"""


def power(base: int | float, exp: int) -> int | float:
    """
    Recursively calculates base ** exp in O(log exp) time.

    Args:
        base (int | float): The base value.
        exp (int): The integer exponent (can be negative).

    Returns:
        int | float: base raised to the power of exp.

    Raises:
        ZeroDivisionError: If base is 0 and exp < 0.
        TypeError: If exp is not an integer.
    """
    if not isinstance(exp, int) or isinstance(exp,bool):
        raise TypeError
    if base == 0 and exp < 0:
        raise ZeroDivisionError
    return 1 if exp == 0 else base if exp == 1 else 1/power(base,-exp) if exp < 0 else power(base, exp//2) * power(base, exp//2) if exp% 2 == 0 else power(base, exp//2) * power(base, exp//2) * base