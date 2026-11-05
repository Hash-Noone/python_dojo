"""
Drill 09: Flatten Arbitrarily Nested List
Module: 01-recursion
"""


def flatten(nested: list, index: int = 0) -> list:
    """
    Recursively flattens an arbitrarily nested list of items.

    Args:
        nested (list): The nested list.
        index (int): Pointer index in the current list level.

    Returns:
        list: A 1D flattened list.

    Raises:
        TypeError: If nested is not a list.
    """

    if not isinstance(nested,list):
        raise TypeError("Input must be a list")
    
    return [] if index >= len(nested) else [nested[index]] + flatten(nested, index+1) if not isinstance(nested[index], list) else flatten(nested[index], 0) + flatten(nested, index+1)
