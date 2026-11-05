"""
Drill 10: Deep Nested Dictionary Lookup
Module: 01-recursion
"""


def deep_get(data: dict, keys: list[str], index: int = 0):
    """
    Recursively retrieves a value from a nested dictionary following a list of keys.

    Args:
        data (dict): The root or current dictionary.
        keys (list[str]): Path of keys to follow.
        index (int): Current position in keys.

    Returns:
        The retrieved value, or None if not found.
    """
    if data is None:
        return None
    if not isinstance(data,dict) and index == 0:
        raise TypeError
    return None if index >= len(keys) or not keys or not isinstance(data,dict) or keys[index] not in data else data.get(keys[index], None) if index == len(keys)-1 else deep_get(data.get(keys[index], None),keys,index+1)

