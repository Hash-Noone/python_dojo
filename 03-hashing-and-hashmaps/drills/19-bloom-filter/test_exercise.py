import unittest
from exercise import BloomFilter

class TestBloomFilter(unittest.TestCase):
    def test_membership_and_zero_false_negatives(self):
        bf = BloomFilter(size=200, num_hashes=4)
        words = ["alpha", "beta", "gamma", "delta"]
        for w in words:
            bf.add(w)

        # Zero false negatives guaranteed:
        for w in words:
            self.assertTrue(bf.contains(w))

        # Words never added should mostly return False
        unseen = ["zebra", "omega", "random_string_999"]
        unseen_matches = sum(1 for w in unseen if bf.contains(w))
        self.assertLessEqual(unseen_matches, 1)

if __name__ == '__main__':
    unittest.main()
