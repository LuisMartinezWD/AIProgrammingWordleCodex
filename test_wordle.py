import unittest

from wordle import Wordle


class TestWordleMethods(unittest.TestCase):
    def test_score_updates_attempts(self):
        game = Wordle("crane")
        game._current_guess = "cigar"

        game.Score()

        self.assertEqual(1, game.attempt_count)
        self.assertEqual(["cigar"], game.attempts)

    def test_is_winner_true_and_false(self):
        game = Wordle("crane")

        game._current_guess = "cigar"
        self.assertFalse(game.IsWinner())
        self.assertFalse(game.has_won)

        game._current_guess = "crane"
        self.assertTrue(game.IsWinner())
        self.assertTrue(game.has_won)

    def test_review_feedback(self):
        game = Wordle("crane")

        present, positioned = game._build_review("cared")

        self.assertEqual(["a", "c", "e", "r"], present)
        self.assertEqual([(1, "c")], positioned)


if __name__ == "__main__":
    unittest.main()
