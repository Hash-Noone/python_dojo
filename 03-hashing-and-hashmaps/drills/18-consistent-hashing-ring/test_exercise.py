import unittest
from exercise import ConsistentHashRing

class TestConsistentHashRing(unittest.TestCase):
    def test_routing(self):
        ring = ConsistentHashRing(replicas=5)
        ring.add_node("server-A")
        ring.add_node("server-B")
        ring.add_node("server-C")

        node1 = ring.get_node("user_101")
        self.assertIn(node1, ["server-A", "server-B", "server-C"])

        # Consistency: Repeated lookups return the identical node
        self.assertEqual(ring.get_node("user_101"), node1)

        # Removal affects only that node
        ring.remove_node(node1)
        node_after = ring.get_node("user_101")
        self.assertNotEqual(node_after, node1)
        self.assertIn(node_after, ["server-A", "server-B", "server-C"])

if __name__ == '__main__':
    unittest.main()
