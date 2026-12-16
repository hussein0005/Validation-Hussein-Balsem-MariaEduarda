import unittest

from models.tower_of_hanoi import (
    TowerOfHanoi,
    HanoiConfiguration
)

from core.reachability import (breadth_first_traversal,breadth_first_search)

class TestTowerOfHanoi(unittest.TestCase):

    def test_initial_state_one_disk(self):
        game = TowerOfHanoi(3, 1)
        self.assertEqual(
            game.roots(),
            [HanoiConfiguration(3, 1)]
        )

    def test_initial_state_two_disks(self):
        game = TowerOfHanoi(3, 2)
        self.assertEqual(
            game.roots(),
            [HanoiConfiguration(3, 2)]
        )

    def test_initial_state_three_disks(self):
        game = TowerOfHanoi(3, 3)
        self.assertEqual(
            game.roots(),
            [HanoiConfiguration(3, 3)]
        )

    def test_configuration_content(self):
        config = HanoiConfiguration(3, 4)

        self.assertEqual(
            list(config),
            [[4, 3, 2, 1], [], []]
        )

    def test_configuration_equality(self):
        c1 = HanoiConfiguration(3, 3)
        c2 = HanoiConfiguration(3, 3)

        self.assertEqual(c1, c2)
        self.assertIsNot(c1, c2)

    def test_configuration_hash(self):
        c1 = HanoiConfiguration(3, 3)
        c2 = HanoiConfiguration(3, 3)

        self.assertEqual(hash(c1), hash(c2))
        self.assertEqual(len({c1, c2}), 1)

    def test_valid_move(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        self.assertTrue(game.is_valid_move(state, 0, 1))
        self.assertTrue(game.is_valid_move(state, 0, 2))

    def test_same_stack(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        self.assertFalse(game.is_valid_move(state, 0, 0))

    def test_empty_source(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        self.assertFalse(game.is_valid_move(state, 1, 2))

    def test_larger_disk_on_smaller(self):
        game = TowerOfHanoi(3, 3)

        state = HanoiConfiguration(3, 3)
        state[1].append(state[0].pop())

        # state = [[3, 2], [1], []]

        self.assertFalse(game.is_valid_move(state, 0, 1))
        self.assertTrue(game.is_valid_move(state, 1, 0))
    def test_move(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        new_state = game.move(state, 0, 1)

        self.assertEqual(
            list(new_state),
            [[3, 2], [1], []]
        )

    def test_original_state_unchanged(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        new_state = game.move(state, 0, 1)

        self.assertEqual(
            list(state),
            [[3, 2, 1], [], []]
        )

        self.assertIsNot(state, new_state)

    def test_invalid_move(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        self.assertIsNone(game.move(state, 1, 2))  


    def test_initial_neighbors(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        neighbors = game.neighbors(state)

        self.assertEqual(len(neighbors), 2)

        self.assertEqual(
            [list(n) for n in neighbors],
            [
                [[3, 2], [1], []],
                [[3, 2], [], [1]]
            ]
        )

    def test_neighbors_preserve_original(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        game.neighbors(state)

        self.assertEqual(
            list(state),
            [[3, 2, 1], [], []]
        )

    def test_neighbors_hashable(self):
        game = TowerOfHanoi(3, 3)
        state = game.roots()[0]

        neighbors = game.neighbors(state)

        self.assertEqual(len(set(neighbors)), 2)    


    def test_reachability_one_disk(self):
        game = TowerOfHanoi(3, 1)
        states = breadth_first_traversal(game)

        self.assertEqual(len(states), 3)

    def test_reachability_two_disks(self):
        game = TowerOfHanoi(3, 2)
        states = breadth_first_traversal(game)

        self.assertEqual(len(states), 9)

    def test_reachability_three_disks(self):
        game = TowerOfHanoi(3, 3)
        states = breadth_first_traversal(game)

        self.assertEqual(len(states), 27)   

    def test_goal(self):
        game = TowerOfHanoi(3, 3)

        initial = game.roots()[0]

        final = HanoiConfiguration(3, 3)
        final[2] = final[0]
        final[0] = []

        self.assertFalse(game.is_goal(initial))
        self.assertTrue(game.is_goal(final))

    def test_search_goal(self):
        game = TowerOfHanoi(3, 3)

        def on_entry(state, opaque):
            if game.is_goal(state):
                opaque["found"] = True
                opaque["target"] = state
                return True

            return False

        opaque, K = breadth_first_search(
            game,
            on_entry,
            {"found": False, "target": None}
        )

        self.assertTrue(opaque["found"])

        self.assertEqual(
            list(opaque["target"]),
            [[], [], [3, 2, 1]]
        )     