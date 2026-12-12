import unittest

from tictactoe import best_move, moves, other, winner


def board(s: str) -> list[str]:
    """Build a board from a 9-char string, '.' = empty."""
    return [" " if ch == "." else ch for ch in s]


def ai_never_loses(ai: str) -> bool:
    """Play the AI against every possible opponent move sequence."""
    def explore(b: list[str], turn: str) -> bool:
        w = winner(b)
        if w is not None:
            return w != other(ai)
        if not moves(b):
            return True
        if turn == ai:
            m = best_move(b, ai)
            b[m] = ai
            ok = explore(b, other(turn))
            b[m] = " "
            return ok
        for m in moves(b):
            b[m] = turn
            ok = explore(b, other(turn))
            b[m] = " "
            if not ok:
                return False
        return True

    return explore([" "] * 9, "X")


class TestTicTacToe(unittest.TestCase):
    def test_winner_rows_cols_diagonals(self):
        self.assertEqual(winner(board("XXX......")), "X")
        self.assertEqual(winner(board("O..O..O..")), "O")
        self.assertEqual(winner(board("X...X...X")), "X")
        self.assertIsNone(winner(board("XOXXOOOXX")))

    def test_takes_winning_move(self):
        self.assertEqual(best_move(board("XX.OO...."), "X"), 2)

    def test_blocks_opponent(self):
        self.assertEqual(best_move(board("OO..X...X"), "X"), 2)

    def test_ai_as_x_never_loses(self):
        self.assertTrue(ai_never_loses("X"))

    def test_ai_as_o_never_loses(self):
        self.assertTrue(ai_never_loses("O"))


if __name__ == "__main__":
    unittest.main()
