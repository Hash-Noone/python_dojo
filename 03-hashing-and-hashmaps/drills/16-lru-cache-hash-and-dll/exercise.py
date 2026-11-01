"""
Drill 16: LRU Cache
Module: 03-hashing-and-hashmaps
"""

class Node:
    def __init__(self, key: any = None, value: any = None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        # TODO: Initialize hash map, sentinel head/tail nodes, and capacity
        pass

    def get(self, key: any) -> any:
        # TODO: Return value and move node to head. Return -1 if missing.
        pass

    def put(self, key: any, value: any) -> None:
        # TODO: Insert/update node, move to head, evict LRU from tail if over capacity
        pass
