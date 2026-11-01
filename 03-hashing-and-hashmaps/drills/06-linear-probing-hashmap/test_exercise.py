import unittest
from exercise import LinearProbingHashMap

class TestLinearProbingHashMap(unittest.TestCase):
    def test_probing_and_collision(self):
        hm = LinearProbingHashMap(5)
        # Use capacity 5 to force early collisions
        hm.put("a", 1) # 'a' = 97 % 5 = 2
        hm.put("f", 2) # 'f' = 102 % 5 = 2 -> probes to 3
        self.assertEqual(hm.get("a"), 1)
        self.assertEqual(hm.get("f"), 2)

    def test_tombstone_chain_integrity(self):
        hm = LinearProbingHashMap(5)
        hm.put("a", 1) # slot 2
        hm.put("f", 2) # slot 3
        hm.put("k", 3) # 'k' = 107 % 5 = 2 -> probes to 4

        # Delete 'f' in slot 3
        self.assertTrue(hm.delete("f"))
        # Search for 'k' must probe PAST the deleted slot 3 to find slot 4!
        self.assertEqual(hm.get("k"), 3)

        # Inserting a new key can reuse tombstone slot 3
        hm.put("z", 99)
        self.assertEqual(hm.get("z"), 99)

    def test_table_full(self):
        hm = LinearProbingHashMap(2)
        hm.put("x", 1)
        hm.put("y", 2)
        with self.assertRaises(OverflowError):
            hm.put("z", 3)

if __name__ == '__main__':
    unittest.main()
