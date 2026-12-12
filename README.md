# Tic-Tac-Toe with Minimax AI

Play Tic-Tac-Toe in the terminal against an AI that cannot be beaten. The AI
uses the **Minimax** algorithm with **alpha-beta pruning** — a standard topic
in Artificial Intelligence courses.

## Features
- Unbeatable AI: the best you can do is draw
- Play as X (first) or O (second)
- Prefers the quickest win and the slowest loss (depth-aware scoring)
- Alpha-beta pruning to skip branches that can't change the result
- Tests that play the AI against **every** possible opponent strategy

## Requirements
Python 3.9 or newer. No third-party packages.

## Usage
```bash
python tictactoe.py            # you play X and move first
python tictactoe.py --play-as O
```
Cells are numbered:
```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

## Running tests
```bash
python -m unittest -v
```

## How the AI thinks
See [docs/MINIMAX.md](docs/MINIMAX.md).

## Concepts practised
Game trees, recursion, adversarial search, Minimax, alpha-beta pruning,
exhaustive testing.

## License
MIT
