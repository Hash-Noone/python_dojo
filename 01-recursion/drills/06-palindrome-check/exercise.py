"""
Drill 06: Recursive Palindrome Check
Module: 01-recursion
"""


def is_palindrome(text: str, left: int = 0, right: int | None = None) -> bool:
    """
    Recursively determines if a string is a palindrome using two pointers.

    Args:
        text (str): String to check.
        left (int): Left index pointer.
        right (int | None): Right index pointer.

    Returns:
        bool: True if text is a palindrome, False otherwise.

    Raises:
        TypeError: If text is not a string.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if right is None:
        right = len(text) -1 
    return True if left >= right else False if text[right] != text[left] else is_palindrome(text,left+1,right-1)
