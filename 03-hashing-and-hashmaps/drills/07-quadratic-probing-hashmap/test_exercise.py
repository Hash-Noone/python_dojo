import unittest
from exercise import QuadraticProbingHashMap

class TestQuadraticProbing(unittest.TestCase):
    def test_quadratic_jumps(self):
        hm = QuadraticProbingHashMap(11)
        hm.put("a", 1) # 'a'=97%11=9
        hm.put("l", 2) # 'l'=108%11=9 -> step 1: (9 + 1)%11 = 10
        hm.put("w", 3) # 'w'=119%11=9 -> step 2: (9 + 4)%11 = 2
        self.assertEqual(hm.get("a"), 1)
        self.assertEqual(hm.get("l"), 2)
        self.assertEqual(hm.get("w"), 3)

    def test_deletion_and_reprobe(self):
        hm = QuadraticProbingHashMap(11)
        hm.put("a", 1)
        hm.put("l", 2)
        hm.put("w", 3)
        self.assertTrue(hm.delete("l"))
        self.assertEqual(hm.get("w"), 3)
        self.assertIsNone(hm.get("l"))

if __name__ == '__main__':
    unittest.main()
