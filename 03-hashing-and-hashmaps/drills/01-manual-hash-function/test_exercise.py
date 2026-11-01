import unittest
from exercise import hash_key

class TestManualHashFunction(unittest.TestCase):
    def test_known_values_capacity_7(self):
        # 'cat': 99 + 97 + 116 = 312; 312 % 7 = 4
        self.assertEqual(hash_key("cat", 7), 4)
        # 'act': 97 + 99 + 116 = 312; 312 % 7 = 4 (anagram collision)
        self.assertEqual(hash_key("act", 7), 4)
        # 'dog': 100 + 111 + 103 = 314; 314 % 7 = 6
        self.assertEqual(hash_key("dog", 7), 6)
        # 'god': 103 + 111 + 100 = 314; 314 % 7 = 6
        self.assertEqual(hash_key("god", 7), 6)

    def test_empty_string(self):
        self.assertEqual(hash_key("", 7), 0)

    def test_single_char(self):
        # 'a' = 97; 97 % 10 = 7
        self.assertEqual(hash_key("a", 10), 7)

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            hash_key(123, 7)
        with self.assertRaises(TypeError):
            hash_key("cat", "7")
        with self.assertRaises(TypeError):
            hash_key("cat", 7.5)

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            hash_key("cat", 0)
        with self.assertRaises(ValueError):
            hash_key("cat", -5)

if __name__ == '__main__':
    unittest.main()
