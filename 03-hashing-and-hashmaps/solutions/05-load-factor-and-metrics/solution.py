"""
Solution for Drill 05: Load Factor & Distribution Metrics
"""

class MeasurableHashMap:
    def __init__(self, capacity: int = 7):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(capacity)]

    def _hash(self, key: str) -> int:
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

    def load_factor(self) -> float:
        return round(self._size / self.capacity, 4)

    def bucket_stats(self) -> dict:
        empty = sum(1 for b in self._buckets if len(b) == 0)
        max_len = max((len(b) for b in self._buckets), default=0)
        # Collisions are elements in buckets beyond the first item
        total_collisions = sum(len(b) - 1 for b in self._buckets if len(b) > 1)
        rate = round(total_collisions / self._size, 4) if self._size > 0 else 0.0
        return {
            "empty_buckets": empty,
            "max_bucket_length": max_len,
            "collision_rate": rate,
        }
