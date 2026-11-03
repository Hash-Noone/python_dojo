"""
Drill 06: Linear Probing Hash Map
Module: 03-hashing-and-hashmaps
"""

_TOMBSTONE = object()

class LinearProbingHashMap:
    def __init__(self, capacity: int = 11):
        # TODO: Initialize flat slots and size counter
        pass

    def _hash(self, key: str) -> int:
        pass

    def put(self, key: str, value: any) -> None:
        # TODO: Probe linearly, replace existing or use first tombstone/empty slot
        pass

    def get(self, key: str) -> any:
        # TODO: Probe linearly, skip tombstones, stop at None
        pass

    def delete(self, key: str) -> bool:
        # TODO: Mark deleted slot with _TOMBSTONE
        pass

    def __len__(self) -> int:
        pass
