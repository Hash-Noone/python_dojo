"""
Drill 02: Collision Detection & Pigeonhole Principle
Module: 03-hashing-and-hashmaps
"""

def analyze_collisions(keys: list[str], capacity: int = 7) -> dict:
    """
    Distributes keys across slots and reports collision metrics.

    Args:
        keys (list[str]): List of string keys to analyze.
        capacity (int): Number of slots in the hash table.

    Returns:
        dict: Summary containing 'slots', 'collision_count', and 'max_bucket_depth'.

    Raises:
        TypeError: If keys is not a list or contains non-strings, or capacity is invalid.
        ValueError: If capacity <= 0.
    """
    # TODO: Implement distribution and collision metrics
    pass
