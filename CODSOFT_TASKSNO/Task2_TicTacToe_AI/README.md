# Task 2 – Tic-Tac-Toe AI

## Objective
Create an AI agent that plays Tic-Tac-Toe against a human player. The AI uses the Minimax search algorithm to choose moves.

## Technology
- Python 3
- Minimax algorithm
- Recursion and game-state evaluation

## Run
```bash
python main.py
```

## How it works
- The human plays as `X`; the AI plays as `O`.
- The board is stored as a list of nine cells.
- The `winner()` function checks all rows, columns, and diagonals.
- Minimax explores possible future moves. An AI win scores `10 - depth`, a human win `depth - 10` and a draw 0, so the AI prefers quicker wins and delays losses.
- The AI selects the available move with the highest score.

## Note
With optimal play from both sides, Tic-Tac-Toe can end in a draw. The AI should not lose when the algorithm is working correctly.
