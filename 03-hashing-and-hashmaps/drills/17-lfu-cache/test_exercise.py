import unittest
from exercise import LFUCache

class TestLFUCache(unittest.TestCase):
    def test_lfu_eviction(self):
        cache = LFUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1) # 1 has freq 2, 2 has freq 1

        cache.put(3, 3) # evicts key 2 (freq 1)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), 3) # 3 has freq 2

        cache.put(4, 4) # tie between 1 (freq 2) and 3 (freq 2) -> 1 is LRU, evict 1!
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)

if __name__ == '__main__':
    unittest.main()
