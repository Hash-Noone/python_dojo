import unittest
from exercise import group_anagrams

class TestGroupAnagrams(unittest.TestCase):
    def test_grouping(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams(words)
        # Normalize for comparison
        sorted_groups = sorted([sorted(g) for g in result])
        expected = [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
        self.assertEqual(sorted_groups, expected)

    def test_empty_and_single(self):
        self.assertEqual(group_anagrams([]), [])
        self.assertEqual(group_anagrams(["a"]), [["a"]])

if __name__ == '__main__':
    unittest.main()
