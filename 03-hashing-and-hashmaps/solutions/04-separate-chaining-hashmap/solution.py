"""
Solution for Drill 04: Separate Chaining Hash Map
"""

class ChainingHashMap:
    def __init__(self, capacity: int = 7):
        if not isinstance(capacity, int) or isinstance(capacity, bool):
            raise TypeError("Capacity must be an integer")
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(capacity)]

    def _hash(self, key: str) -> int:
        if not isinstance(key, str):
            raise TypeError("Keys must be strings")
        return sum(ord(c) for c in key) % self.capacity

    def put(self, key: str, value: any) -> None:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key: str) -> any:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key: str) -> bool:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __len__(self) -> int:
        return self._size

    def __contains__(self, key: str) -> bool:
        return self.get(key) is not None
