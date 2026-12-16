import unittest

from models.person import Person
from graphs.edge_list_rooted_graph import EdgeListRootedGraph
from core.reachability import breadth_first_traversal


class TestPerson(unittest.TestCase):

    def setUp(self):
        self.p1 = Person("Hussein", "HOUHOU")
        self.p2 = Person("Balsem", "DAKHLI")
        self.p3 = Person("Maria Eduarda", "RIZO")
        self.p4 = Person("Hussein", "HOUHOU")

    # Test de l'egalite
    def test_equality(self):
        self.assertEqual(self.p1, self.p4)
        self.assertNotEqual(self.p1, self.p2)

    # Test de l'identite
    def test_identity(self):
        self.assertIsNot(self.p1, self.p4)

    # Test du hachage
    def test_hash(self):
        self.assertEqual(hash(self.p1), hash(self.p4))

    # Test du set
    def test_set(self):
        persons = {self.p1, self.p2, self.p3, self.p4}
        self.assertEqual(len(persons), 3)

    # Test BFS avec des personnes
    def test_person_traversal(self):
        graph = EdgeListRootedGraph(
            [
                (self.p1, self.p2),
                (self.p2, self.p3)
            ],
            [self.p1]
        )

        self.assertEqual(
            breadth_first_traversal(graph),
            {self.p1, self.p2, self.p3}
        )

    # Test BFS avec deux personnes equivalentes
    def test_duplicate_person(self):
        graph = EdgeListRootedGraph(
            [(self.p1, self.p4)],
            [self.p1]
        )

        self.assertEqual(
            breadth_first_traversal(graph),
            {self.p1}
        )