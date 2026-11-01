import unittest
from exercise import Point

class TestCustomHashableObject(unittest.TestCase):
    def test_equality_and_hash_contract(self):
        p1 = Point(3, 4)
        p2 = Point(3, 4)
        p3 = Point(4, 3)

        self.assertEqual(p1, p2)
        self.assertNotEqual(p1, p3)
        self.assertEqual(hash(p1), hash(p2))

    def test_usable_in_set_and_dict(self):
        point_set = {Point(1, 2), Point(1, 2), Point(3, 4)}
        self.assertEqual(len(point_set), 2)

        point_dict = {Point(0, 0): "origin"}
        self.assertEqual(point_dict[Point(0, 0)], "origin")

    def test_immutability(self):
        p = Point(1, 2)
        with self.assertRaises((AttributeError, TypeError)):
            p.x = 10

if __name__ == '__main__':
    unittest.main()
