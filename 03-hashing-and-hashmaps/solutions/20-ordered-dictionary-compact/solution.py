"""
Solution for Drill 20: Compact Ordered Dictionary
"""

class CompactDict:
    def __init__(self, capacity: int = 8):
        self.capacity = capacity
        self.indices = [-1] * capacity
        self.entries = [] # [[hash, key, value], ...]

    def _hash(self, key: str) -> int:
        return sum(ord(c) for c in key)

    def put(self, key: str, value: any) -> None:
        h = self._hash(key)
        start = h % self.capacity

        for step in range(self.capacity):
            idx = (start + step) % self.capacity
            entry_idx = self.indices[idx]

            if entry_idx == -1:
                # Add new dense entry
                new_pos = len(self.entries)
                self.entries.append([h, key, value])
                self.indices[idx] = new_pos
                return

            entry = self.entries[entry_idx]
            if entry is not None and entry[1] == key:
                entry[2] = value # update in-place
                return

        raise OverflowError("CompactDict is full")

    def get(self, key: str) -> any:
        h = self._hash(key)
        start = h % self.capacity

        for step in range(self.capacity):
            idx = (start + step) % self.capacity
            entry_idx = self.indices[idx]
            if entry_idx == -1:
                return None
            entry = self.entries[entry_idx]
            if entry is not None and entry[1] == key:
                return entry[2]
        return None

    def keys(self) -> list[str]:
        return [entry[1] for entry in self.entries if entry is not None]

    def __len__(self) -> int:
        return sum(1 for e in self.entries if e is not None)
