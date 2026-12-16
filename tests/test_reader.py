import unittest
from pathlib import Path

from graphs.reader import reader
from core.reachability import breadth_first_traversal


class TestReader(unittest.TestCase):

    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "data" / "graph.txt"
        self.graph = reader(path)

    def test_roots(self):
        self.assertEqual(self.graph.roots(), [1, 3])

    def test_neighbors(self):
        self.assertEqual(self.graph.neighbors(1), [2, 3])
        self.assertEqual(self.graph.neighbors(2), [3, 4])
        self.assertEqual(self.graph.neighbors(4), [])

    def test_traversal(self):
        self.assertEqual(
            breadth_first_traversal(self.graph),
            {1, 2, 3, 4}
        )