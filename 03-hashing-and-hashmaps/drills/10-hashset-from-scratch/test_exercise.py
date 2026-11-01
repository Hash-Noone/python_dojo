import unittest
from exercise import CustomHashSet

class TestHashSet(unittest.TestCase):
    def test_basic_set_ops(self):
        s = CustomHashSet(8)
        self.assertTrue(s.add("alpha"))
        self.assertFalse(s.add("alpha")) # duplicate
        self.assertEqual(len(s), 1)
        self.assertTrue(s.contains("alpha"))
        self.assertFalse(s.contains("beta"))

        self.assertTrue(s.remove("alpha"))
        self.assertFalse(s.contains("alpha"))
        self.assertFalse(s.remove("alpha"))

    def test_union_and_intersection(self):
        s1 = CustomHashSet()
        s1.add("a")
        s1.add("b")

        s2 = CustomHashSet()
        s2.add("b")
        s2.add("c")

        u = s1.union(s2)
        self.assertEqual(len(u), 3)
        self.assertTrue(u.contains("a") and u.contains("b") and u.contains("c"))

        inter = s1.intersection(s2)
        self.assertEqual(len(inter), 1)
        self.assertTrue(inter.contains("b"))

if __name__ == '__main__':
    unittest.main()
