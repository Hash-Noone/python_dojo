import unittest
from exercise import analyze_collisions

class TestCollisionDetection(unittest.TestCase):
    def test_known_anagram_collisions(self):
        keys = ["cat", "act", "dog", "god"]
        result = analyze_collisions(keys, 7)
        # cat & act both hash to 4
        # dog & god both hash to 6
        self.assertEqual(result["slots"][4], ["cat", "act"])
        self.assertEqual(result["slots"][6], ["dog", "god"])
        self.assertEqual(result["collision_count"], 2) # 'act' is 1st collision, 'god' is 2nd collision
        self.assertEqual(result["max_bucket_depth"], 2)

    def test_no_collisions(self):
        keys = ["a", "b", "c"]
        # 'a'=97%7=6, 'b'=98%7=0, 'c'=99%7=1
        result = analyze_collisions(keys, 7)
        self.assertEqual(result["collision_count"], 0)
        self.assertEqual(result["max_bucket_depth"], 1)

    def test_empty_keys(self):
        result = analyze_collisions([], 7)
        self.assertEqual(result["collision_count"], 0)
        self.assertEqual(result["max_bucket_depth"], 0)
        self.assertEqual(len(result["slots"]), 7)

    def test_invalid_inputs(self):
        with self.assertRaises(TypeError):
            analyze_collisions("not a list", 7)
        with self.assertRaises(TypeError):
            analyze_collisions(["cat", 123], 7)
        with self.assertRaises(ValueError):
            analyze_collisions(["cat"], 0)

if __name__ == '__main__':
    unittest.main()
