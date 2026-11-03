import unittest
from exercise import longest_consecutive

class TestLongestConsecutive(unittest.TestCase):
    def test_cases(self):
        # [100, 4, 200, 1, 3, 2] -> 1, 2, 3, 4 -> length 4
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        # [0,3,7,2,5,8,4,6,0,1] -> 0..8 -> length 9
        self.assertEqual(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9)
        self.assertEqual(longest_consecutive([]), 0)
        self.assertEqual(longest_consecutive([10]), 1)

if __name__ == '__main__':
    unittest.main()
