import unittest
from exercise import bucket_get, bucket_put, bucket_delete

class TestBucketLinearScan(unittest.TestCase):
    def test_bucket_operations(self):
        bucket = []
        # Insert 'cat'
        inserted = bucket_put(bucket, "cat", 10)
        self.assertTrue(inserted)
        self.assertEqual(bucket_get(bucket, "cat"), (True, 10))

        # Insert 'act' (colliding slot companion)
        inserted = bucket_put(bucket, "act", 20)
        self.assertTrue(inserted)
        self.assertEqual(len(bucket), 2)

        # Update 'cat' in-place
        inserted = bucket_put(bucket, "cat", 999)
        self.assertFalse(inserted) # updated, not inserted
        self.assertEqual(bucket_get(bucket, "cat"), (True, 999))
        self.assertEqual(len(bucket), 2)

        # Delete 'cat'
        deleted = bucket_delete(bucket, "cat")
        self.assertTrue(deleted)
        self.assertEqual(bucket_get(bucket, "cat"), (False, None))
        self.assertEqual(bucket_get(bucket, "act"), (True, 20))

        # Delete non-existent
        deleted = bucket_delete(bucket, "dog")
        self.assertFalse(deleted)

if __name__ == '__main__':
    unittest.main()
