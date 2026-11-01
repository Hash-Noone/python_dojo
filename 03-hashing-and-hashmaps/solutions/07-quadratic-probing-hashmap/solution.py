"""
Solution for Drill 07: Quadratic Probing Hash Map
"""

_TOMBSTONE = object()

class QuadraticProbingHashMap:
    def __init__(self, capacity: int = 11):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self._slots = [None] * capacity
        self._size = 0

    def _hash(self, key: str) -> int:
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        return sum(ord(c) for c in key) % self.capacity

    def put(self, key: str, value: any) -> None:
        base_h = self._hash(key)
        first_tombstone = None

        for step in range(self.capacity):
            idx = (base_h + step * step) % self.capacity
            slot = self._slots[idx]

            if slot is None:
                insert_idx = first_tombstone if first_tombstone is not None else idx
                self._slots[insert_idx] = (key, value)
                self._size += 1
                return

            if slot is _TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = idx
                continue

            if slot[0] == key:
                self._slots[idx] = (key, value)
                return

        if first_tombstone is not None:
            self._slots[first_tombstone] = (key, value)
            self._size += 1
            return

        raise OverflowError("Hash table is full")

    def get(self, key: str) -> any:
        base_h = self._hash(key)
        for step in range(self.capacity):
            idx = (base_h + step * step) % self.capacity
            slot = self._slots[idx]
            if slot is None:
                return None
            if slot is not _TOMBSTONE and slot[0] == key:
                return slot[1]
        return None

    def delete(self, key: str) -> bool:
        base_h = self._hash(key)
        for step in range(self.capacity):
            idx = (base_h + step * step) % self.capacity
            slot = self._slots[idx]
            if slot is None:
                return False
            if slot is not _TOMBSTONE and slot[0] == key:
                self._slots[idx] = _TOMBSTONE
                self._size -= 1
                return True
        return False

    def __len__(self) -> int:
        return self._size
