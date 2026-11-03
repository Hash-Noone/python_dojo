"""
Solution for Drill 08: Dynamic Resizing & Rehashing
"""

class ResizableHashMap:
    def __init__(self, initial_capacity: int = 4):
        if initial_capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = initial_capacity
        self._size = 0
        self._buckets = [[] for _ in range(initial_capacity)]

    def _hash(self, key: str, cap: int) -> int:
        return sum(ord(c) for c in key) % cap

    def put(self, key: str, value: any) -> None:
        idx = self._hash(key, self.capacity)
        bucket = self._buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1

        if (self._size / self.capacity) > 0.70:
            self._resize(self.capacity * 2)

    def _resize(self, new_capacity: int) -> None:
        old_buckets = self._buckets
        self.capacity = new_capacity
        self._buckets = [[] for _ in range(new_capacity)]
        self._size = 0

        for bucket in old_buckets:
            for k, v in bucket:
                self.put(k, v)

    def get(self, key: str) -> any:
        idx = self._hash(key, self.capacity)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return None

    def __len__(self) -> int:
        return self._size
