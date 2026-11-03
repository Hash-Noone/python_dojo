import unittest
from exercise import first_unique_char

class TestFirstUniqueChar(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(first_unique_char("leetcode"), 0)
        self.assertEqual(first_unique_char("loveleetcode"), 2)
        self.assertEqual(first_unique_char("aabb"), -1)
        self.assertEqual(first_unique_char(""), -1)

if __name__ == '__main__':
    unittest.main()
