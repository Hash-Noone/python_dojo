"""
Drill 08: Dynamic Resizing & Rehashing
Module: 03-hashing-and-hashmaps
"""

class ResizableHashMap:
    def __init__(self, initial_capacity: int = 4):
        # TODO: Initialize map
        pass

    def put(self, key: str, value: any) -> None:
        # TODO: Insert and trigger _resize if load_factor > 0.70
        pass

    def _resize(self, new_capacity: int) -> None:
        # TODO: Rehash all existing items into new bucket array
        pass

    def get(self, key: str) -> any:
        pass

    def __len__(self) -> int:
        pass
