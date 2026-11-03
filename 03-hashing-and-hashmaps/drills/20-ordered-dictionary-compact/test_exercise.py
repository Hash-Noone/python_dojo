import unittest
from exercise import CompactDict

class TestCompactDict(unittest.TestCase):
    def test_ordered_retrieval(self):
        cd = CompactDict(8)
        cd.put("zebra", 10)
        cd.put("apple", 20)
        cd.put("monkey", 30)

        self.assertEqual(cd.get("zebra"), 10)
        self.assertEqual(cd.get("apple"), 20)
        self.assertEqual(cd.get("monkey"), 30)

        # Insertion order must be strictly preserved!
        self.assertEqual(cd.keys(), ["zebra", "apple", "monkey"])

    def test_in_place_update_retains_order(self):
        cd = CompactDict(8)
        cd.put("a", 1)
        cd.put("b", 2)
        cd.put("c", 3)

        cd.put("a", 999) # update
        self.assertEqual(cd.get("a"), 999)
        self.assertEqual(cd.keys(), ["a", "b", "c"]) # 'a' remains at index 0

if __name__ == '__main__':
    unittest.main()
