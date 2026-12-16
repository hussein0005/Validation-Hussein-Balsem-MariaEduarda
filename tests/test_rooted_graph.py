import unittest

from graphs.dictionary_rooted_graph import DictionaryRootedGraph
from graphs.edge_list_rooted_graph import EdgeListRootedGraph


class TestRootedGraph(unittest.TestCase):

    def setUp(self):
        self.graph1 = DictionaryRootedGraph(
            {1: [2, 3], 2: [3, 4]},
            [1, 3]
        )

        self.graph2 = EdgeListRootedGraph(
            [(1, 2), (1, 3), (2, 3), (2, 4)],
            [1, 3]
        )

    def test_dictionary_roots(self):
        self.assertEqual(self.graph1.roots(), [1, 3])

    def test_dictionary_neighbors(self):
        self.assertEqual(self.graph1.neighbors(1), [2, 3])
        self.assertEqual(self.graph1.neighbors(2), [3, 4])
        self.assertIsNone(self.graph1.neighbors(4))

    def test_edge_list_roots(self):
        self.assertEqual(self.graph2.roots(), [1, 3])

    def test_edge_list_neighbors(self):
        self.assertEqual(self.graph2.neighbors(1), [2, 3])
        self.assertEqual(self.graph2.neighbors(2), [3, 4])
        self.assertEqual(self.graph2.neighbors(4), [])