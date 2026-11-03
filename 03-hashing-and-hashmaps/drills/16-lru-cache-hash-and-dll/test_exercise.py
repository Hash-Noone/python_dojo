import unittest
from exercise import LRUCache

class TestLRUCache(unittest.TestCase):
    def test_lru_eviction(self):
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1) # 1 accessed, 2 is now LRU!

        cache.put(3, 3) # evicts key 2
        self.assertEqual(cache.get(2), -1)

        cache.put(4, 4) # evicts key 1 (since 3 was put after 1)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)

if __name__ == '__main__':
    unittest.main()
