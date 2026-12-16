import unittest

from core.reachability import (
    breadth_first_traversal,
    breadth_first_search
)
from graphs.dictionary_rooted_graph import DictionaryRootedGraph
from graphs.edge_list_rooted_graph import EdgeListRootedGraph


class TestReachability(unittest.TestCase):

    def setUp(self):
        self.graph1 = DictionaryRootedGraph(
            {1: [2, 3], 2: [3, 4]},
            [1, 3]
        )

        self.graph2 = EdgeListRootedGraph(
            [(1, 2), (1, 3), (2, 3), (2, 4)],
            [1, 3]
        )

    # Test BFS avec un dictionnaire
    def test_dictionary_traversal(self):
        self.assertEqual(
            breadth_first_traversal(self.graph1),
            {1, 2, 3, 4}
        )

    # Test BFS avec une liste d'aretes
    def test_edge_list_traversal(self):
        self.assertEqual(
            breadth_first_traversal(self.graph2),
            {1, 2, 3, 4}
        )

    # Tests des cas limites de ex1.py
    def test_edge_cases(self):
        self.assertEqual(
            breadth_first_traversal(DictionaryRootedGraph()),
            set()
        )

        self.assertEqual(
            breadth_first_traversal(DictionaryRootedGraph({}, None)),
            set()
        )

        self.assertEqual(
            breadth_first_traversal(DictionaryRootedGraph(None, [])),
            set()
        )

        self.assertEqual(
            breadth_first_traversal(DictionaryRootedGraph({1: None}, [])),
            set()
        )

    # Test de recherche d'un sommet
    def test_find_vertex(self):

        def find_vertex(n, opaque):
            return n == opaque

        result = breadth_first_search(
            self.graph1, find_vertex, 2
        )

        self.assertEqual(result, (2, {1, 3}))

    # Test de l'ordre de parcours
    def test_record_order(self):

        def record_order(n, opaque):
            opaque.append(n)
            return False

        result = breadth_first_search(
            self.graph1, record_order, []
        )

        self.assertEqual(
            result,
            ([1, 3, 2, 4], {1, 2, 3, 4})
        )

    # Test du nombre de sommets accessibles
    def test_count_vertices(self):

        def count_vertices(n, opaque):
            opaque["count"] += 1
            return False

        result = breadth_first_search(
            self.graph1, count_vertices, {"count": 0}
        )

        self.assertEqual(
            result,
            ({"count": 4}, {1, 2, 3, 4})
        )