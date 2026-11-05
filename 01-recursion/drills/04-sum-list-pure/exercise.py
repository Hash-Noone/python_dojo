"""
Drill 04: Pure Recursive List Sum
Module: 01-recursion
"""


def sum_list(numbers: list[int | float], index: int = 0) -> int | float:
    """
    Recursively sums a list of numbers using an index pointer.

    Args:
        numbers (list): List of integers or floats.
        index (int): Current position in the list.

    Returns:
        int | float: The sum of elements.

    Raises:
        TypeError: If numbers is not a list.
    """
    if index == len(numbers):
        return 0
    if not isinstance(numbers[index], (int,float)):
        raise TypeError("number is not an integer.")
    if not isinstance(numbers, list):
        raise TypeError("If n is not an integer.")
    return numbers[index] + sum_list(numbers, index + 1)