import unittest
from exercise import ChainingHashMap

class TestChainingHashMap(unittest.TestCase):
    def test_put_and_get(self):
        hm = ChainingHashMap(7)
        hm.put("cat", 10)
        hm.put("act", 20) # collides with 'cat'
        self.assertEqual(hm.get("cat"), 10)
        self.assertEqual(hm.get("act"), 20)
        self.assertEqual(len(hm), 2)

    def test_update_existing_key(self):
        hm = ChainingHashMap(7)
        hm.put("key", 100)
        self.assertEqual(hm.get("key"), 100)
        hm.put("key", 200)
        self.assertEqual(hm.get("key"), 200)
        self.assertEqual(len(hm), 1)

    def test_missing_key(self):
        hm = ChainingHashMap(7)
        self.assertIsNone(hm.get("nonexistent"))
        self.assertFalse("nonexistent" in hm)

    def test_delete(self):
        hm = ChainingHashMap(7)
        hm.put("cat", 10)
        hm.put("act", 20)
        self.assertTrue(hm.delete("cat"))
        self.assertIsNone(hm.get("cat"))
        self.assertEqual(hm.get("act"), 20)
        self.assertEqual(len(hm), 1)
        self.assertFalse(hm.delete("cat")) # second delete fails

    def test_contains(self):
        hm = ChainingHashMap(7)
        hm.put("hello", "world")
        self.assertTrue("hello" in hm)
        self.assertFalse("world" in hm)

if __name__ == '__main__':
    unittest.main()
