"""
Drill 04: Separate Chaining Hash Map
Module: 03-hashing-and-hashmaps
"""

class ChainingHashMap:
    """A 7-slot hash map using separate chaining for collision resolution."""

    def __init__(self, capacity: int = 7):
        # TODO: Initialize buckets and size counter
        pass

    def _hash(self, key: str) -> int:
        # TODO: Compute bucket index
        pass

    def put(self, key: str, value: any) -> None:
        # TODO: Insert or update key-value pair
        pass

    def get(self, key: str) -> any:
        # TODO: Retrieve value or return None
        pass

    def delete(self, key: str) -> bool:
        # TODO: Delete key if present
        pass

    def __len__(self) -> int:
        pass

    def __contains__(self, key: str) -> bool:
        pass
