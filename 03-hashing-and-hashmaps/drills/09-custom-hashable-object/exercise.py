"""
Drill 09: Custom Hashable Object
Module: 03-hashing-and-hashmaps
"""

class Point:
    """An immutable 2D point usable in hash maps and sets."""

    def __init__(self, x: int, y: int):
        # TODO: Initialize immutable coordinates
        pass

    def __eq__(self, other) -> bool:
        # TODO: Compare points
        pass

    def __hash__(self) -> int:
        # TODO: Implement hash adhering to equality contract
        pass
