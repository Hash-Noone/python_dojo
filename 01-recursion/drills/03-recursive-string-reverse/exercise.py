"""
Drill 03: Recursive String Reversal
Module: 01-recursion
"""


def reverse_string(text: str) -> str:
    """
    Recursively reverses a string.

    Args:
        text (str): The string to reverse.

    Returns:
        str: The reversed string.

    Raises:
        TypeError: If input is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("If n is not a string.")
    return "" if len(text) == 0 else text if len(text) == 1 else reverse_string(text[1:]) + text[0]
