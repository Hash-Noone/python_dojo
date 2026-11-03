"""
Solution for Drill 01: Manual Hash Function
"""

def hash_key(key: str, capacity: int = 7) -> int:
    if not isinstance(key, str):
        raise TypeError("Key must be a string")
    if not isinstance(capacity, int) or isinstance(capacity, bool):
        raise TypeError("Capacity must be an integer")
    if capacity <= 0:
        raise ValueError("Capacity must be strictly positive")

    raw_sum = sum(ord(char) for char in key)
    return raw_sum % capacity
