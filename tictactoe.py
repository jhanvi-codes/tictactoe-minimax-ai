"""Tic-Tac-Toe against an unbeatable AI (Minimax with alpha-beta pruning).

Board cells are numbered 1-9:
   1 | 2 | 3
   4 | 5 | 6
   7 | 8 | 9
"""

from __future__ import annotations

import argparse
import math

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board: list[str]) -> str | None:
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def moves(board: list[str]) -> list[int]:
    return [i for i, v in enumerate(board) if v == " "]


def other(player: str) -> str:
    return "O" if player == "X" else "X"


class Stats:
    nodes = 0


def minimax(board: list[str], player: str, me: str, alpha: float, beta: float, depth: int = 0,
            stats: Stats | None = None) -> float:
    """Score of `board` from `me`'s point of view, with `player` to move.

    Wins score 10 - depth so the AI prefers faster wins and slower losses.
    """
    if stats:
        stats.nodes += 1
    w = winner(board)
    if w == me:
        return 10 - depth
    if w == other(me):
        return depth - 10
    if not moves(board):
        return 0

    maximising = player == me
    best = -math.inf if maximising else math.inf
    for m in moves(board):
        board[m] = player
        score = minimax(board, other(player), me, alpha, beta, depth + 1, stats)
        board[m] = " "
        if maximising:
            best = max(best, score)
            alpha = max(alpha, score)
        else:
            best = min(best, score)
            beta = min(beta, score)
        if beta <= alpha:
            break  # prune: the opponent will never allow this line
    return best


def best_move(board: list[str], player: str, stats: Stats | None = None) -> int:
    best_score, choice = -math.inf, None
    for m in moves(board):
        board[m] = player
        score = minimax(board, other(player), player, -math.inf, math.inf, 1, stats)
        board[m] = " "
        if score > best_score:
            best_score, choice = score, m
    if choice is None:
        raise ValueError("No moves left")
    return choice


def show(board: list[str]) -> str:
    cells = [v if v != " " else str(i + 1) for i, v in enumerate(board)]
    rows = [" " + " | ".join(cells[r:r + 3]) for r in (0, 3, 6)]
    return "\n---+---+---\n".join(rows)


def play(human: str) -> None:
    board = [" "] * 9
    turn = "X"
    while winner(board) is None and moves(board):
        print("\n" + show(board))
        if turn == human:
            raw = input(f"Your move ({human}), 1-9: ").strip()
            if not raw.isdigit() or not 1 <= int(raw) <= 9 or board[int(raw) - 1] != " ":
                print("Invalid move, try again.")
                continue
            board[int(raw) - 1] = human
        else:
            m = best_move(board, turn)
            board[m] = turn
            print(f"AI plays {m + 1}")
        turn = other(turn)
    print("\n" + show(board))
    w = winner(board)
    print("Draw!" if w is None else ("You win!" if w == human else "AI wins!"))


def main() -> None:
    p = argparse.ArgumentParser(description="Tic-Tac-Toe vs Minimax AI")
    p.add_argument("--play-as", choices=["X", "O"], default="X", help="X moves first")
    play(p.parse_args().play_as)


if __name__ == "__main__":
    main()
