import unittest
from tools.island_graph import groups


class TestIslandGraph(unittest.TestCase):
    def test_only_accepted_connections(self):
        data = {"islands": ["a", "b", "c", "d"], "connections": [
            {"a": "a", "b": "b", "status": "accepted", "audit": "A1"},
            {"a": "b", "b": "c", "status": "proposed"},
            {"a": "b", "b": "d", "status": "rejected"},
            {"a": "c", "b": "d", "status": "stale"},
        ]}
        self.assertEqual(groups(data), [["a", "b"], ["c"], ["d"]])

    def test_accepted_requires_audit(self):
        with self.assertRaises(ValueError):
            groups({"islands": ["a", "b"], "connections": [
                {"a": "a", "b": "b", "status": "accepted"}
            ]})

    def test_invalid_endpoint(self):
        with self.assertRaises(ValueError):
            groups({"islands": ["a"], "connections": [
                {"a": "a", "b": "b", "status": "proposed"}
            ]})

    def test_duplicate_island(self):
        with self.assertRaises(ValueError):
            groups({"islands": ["a", "a"], "connections": []})


if __name__ == "__main__":
    unittest.main()
