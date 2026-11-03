"""
Solution for Drill 19: Bloom Filter
"""
import hashlib

class BloomFilter:
    def __init__(self, size: int = 100, num_hashes: int = 3):
        self.size = size
        self.num_hashes = num_hashes
        self.bits = [0] * size

    def _hashes(self, item: str) -> list[int]:
        res = []
        for i in range(self.num_hashes):
            digest = hashlib.sha256(f"{item}:{i}".encode('utf-8')).hexdigest()
            res.append(int(digest, 16) % self.size)
        return res

    def add(self, item: str) -> None:
        for h in self._hashes(item):
            self.bits[h] = 1

    def contains(self, item: str) -> bool:
        for h in self._hashes(item):
            if self.bits[h] == 0:
                return False
        return True
