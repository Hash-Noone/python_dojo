import unittest
from exercise import ResizableHashMap

class TestDynamicResizing(unittest.TestCase):
    def test_automatic_growth(self):
        hm = ResizableHashMap(initial_capacity=4)
        self.assertEqual(hm.capacity, 4)

        # 4 * 0.70 = 2.8 -> inserting 3rd item triggers resize to 8!
        hm.put("k1", 1)
        hm.put("k2", 2)
        self.assertEqual(hm.capacity, 4)

        hm.put("k3", 3)
        self.assertEqual(hm.capacity, 8)
        self.assertEqual(len(hm), 3)

        # Verify all items remain accessible after rehash
        self.assertEqual(hm.get("k1"), 1)
        self.assertEqual(hm.get("k2"), 2)
        self.assertEqual(hm.get("k3"), 3)

    def test_repeated_growth(self):
        hm = ResizableHashMap(initial_capacity=2)
        for i in range(20):
            hm.put(f"key_{i}", i)
        self.assertEqual(len(hm), 20)
        self.assertTrue(hm.capacity >= 32)
        for i in range(20):
            self.assertEqual(hm.get(f"key_{i}"), i)

if __name__ == '__main__':
    unittest.main()
