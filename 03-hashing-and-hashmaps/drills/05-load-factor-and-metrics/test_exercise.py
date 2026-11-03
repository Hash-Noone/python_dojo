import unittest
from exercise import MeasurableHashMap

class TestLoadFactorAndMetrics(unittest.TestCase):
    def test_load_factor(self):
        hm = MeasurableHashMap(10)
        self.assertEqual(hm.load_factor(), 0.0)
        hm.put("a", 1)
        hm.put("b", 2)
        self.assertEqual(hm.load_factor(), 0.2)

    def test_bucket_stats(self):
        hm = MeasurableHashMap(7)
        # 'cat' & 'act' both hash to 4
        hm.put("cat", 1)
        hm.put("act", 2)
        stats = hm.bucket_stats()
        self.assertEqual(stats["empty_buckets"], 6)
        self.assertEqual(stats["max_bucket_length"], 2)
        # 1 item out of 2 is a collision -> 50% collision rate
        self.assertEqual(stats["collision_rate"], 0.5)

if __name__ == '__main__':
    unittest.main()
