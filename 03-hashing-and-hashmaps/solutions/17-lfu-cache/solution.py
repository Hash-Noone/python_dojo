"""
Solution for Drill 17: LFU Cache
"""
from collections import OrderedDict

class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.vals = {}
        self.counts = {}
        self.freq_buckets = {}
        self.min_freq = 0

    def get(self, key: int) -> int:
        if key not in self.vals:
            return -1
        freq = self.counts[key]
        self.counts[key] = freq + 1
        del self.freq_buckets[freq][key]

        if not self.freq_buckets[freq] and freq == self.min_freq:
            self.min_freq += 1

        next_freq = freq + 1
        if next_freq not in self.freq_buckets:
            self.freq_buckets[next_freq] = OrderedDict()
        self.freq_buckets[next_freq][key] = True

        return self.vals[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key in self.vals:
            self.vals[key] = value
            self.get(key)
            return

        if len(self.vals) >= self.capacity:
            evict_key, _ = self.freq_buckets[self.min_freq].popitem(last=False)
            del self.vals[evict_key]
            del self.counts[evict_key]

        self.vals[key] = value
        self.counts[key] = 1
        self.min_freq = 1
        if 1 not in self.freq_buckets:
            self.freq_buckets[1] = OrderedDict()
        self.freq_buckets[1][key] = True
