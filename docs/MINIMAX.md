# How the AI works

## Minimax
The game is a tree: each node is a board, each edge a move. Minimax looks at
every line of play to the end and scores the final boards:

| Result | Score |
|--------|-------|
| AI wins | `10 − depth` |
| Opponent wins | `depth − 10` |
| Draw | `0` |

On the AI's turn it picks the **maximum** child score; on the opponent's turn
it assumes the opponent picks the **minimum** (the best reply for them).
Subtracting the depth makes the AI win as fast as possible and, if losing were
possible, lose as slowly as possible.

## Alpha-beta pruning
- `alpha` = best score the maximiser is already guaranteed.
- `beta` = best score the minimiser is already guaranteed.

When `beta <= alpha`, the current branch can't affect the final choice, so
the loop stops early. The result is identical to plain Minimax, but far
fewer boards are examined (the full tree from an empty board has 549,946
nodes; pruning cuts that down dramatically).

## Proof it's unbeatable
`test_ai_as_x_never_loses` and `test_ai_as_o_never_loses` play the AI against
every possible sequence of opponent moves and check the AI never loses.

## Extensions to try
- Memoise board scores in a dictionary (transposition table)
- Add a "difficulty" setting that sometimes plays a random move
- Generalise to an n×n board with k-in-a-row
