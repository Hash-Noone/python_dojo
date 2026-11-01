"""
Solution for Drill 10: Hash Set From Scratch
"""

class CustomHashSet:
    def __init__(self, capacity: int = 16):
        self.capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(capacity)]

    def _hash(self, item: str) -> int:
        return sum(ord(c) for c in item) % self.capacity

    def add(self, item: str) -> bool:
        idx = self._hash(item)
        bucket = self._buckets[idx]
        if item in bucket:
            return False
        bucket.append(item)
        self._size += 1
        return True

    def contains(self, item: str) -> bool:
        idx = self._hash(item)
        return item in self._buckets[idx]

    def remove(self, item: str) -> bool:
        idx = self._hash(item)
        bucket = self._buckets[idx]
        for i in range(len(bucket)):
            if bucket[i] == item:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def union(self, other: 'CustomHashSet') -> 'CustomHashSet':
        res = CustomHashSet(max(self.capacity, other.capacity))
        for b in self._buckets:
            for item in b:
                res.add(item)
        for b in other._buckets:
            for item in b:
                res.add(item)
        return res

    def intersection(self, other: 'CustomHashSet') -> 'CustomHashSet':
        res = CustomHashSet(min(self.capacity, other.capacity))
        for b in self._buckets:
            for item in b:
                if other.contains(item):
                    res.add(item)
        return res

    def __len__(self) -> int:
        return self._size
