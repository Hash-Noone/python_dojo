import unittest
from exercise import subarray_sum

class TestSubarraySum(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(subarray_sum([1, 1, 1], 2), 2)
        self.assertEqual(subarray_sum([1, 2, 3], 3), 2) # [1, 2] and [3]
        self.assertEqual(subarray_sum([1, -1, 0], 0), 3) # [1, -1], [0], [1, -1, 0]
        self.assertEqual(subarray_sum([], 5), 0)

if __name__ == '__main__':
    unittest.main()
