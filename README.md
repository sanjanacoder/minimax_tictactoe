# Tic-Tac-Toe Minimax AI

A Python + Pygame implementation of **Tic-Tac-Toe** featuring an AI opponent powered by the **minimax algorithm**. The computer evaluates future game states recursively to choose the best possible move, making it an unbeatable opponent in optimal play.

## Overview

This project demonstrates how adversarial search works in a simple board game. The human player uses `X`, while the AI uses `O`. Each turn, the game checks whether the board has a winner or draw, and the AI uses minimax to decide its move.

## Features

- Interactive Tic-Tac-Toe game built with **Pygame**.
- Human vs. AI gameplay.
- Minimax-based AI that searches all possible future moves.
- Automatic win/draw detection.
- Easy restart after each finished game.

## How It Works

The board is stored as a 3x3 Python list:

```python
data = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]
```

Cell values are encoded as:

- `1` for `X`.
- `-1` for `O`.
- `0` for an empty cell.

The AI uses minimax to test every possible move, then simulates the opponent’s response, and continues recursively until the game ends. It then picks the move that leads to the best outcome for itself.

## Minimax in This Project

The core idea is:

- If it is **X’s turn**, choose the move with the **maximum** score.
- If it is **O’s turn**, choose the move with the **minimum** score.

The recursive scoring is based on terminal outcomes:

- `1` means `X` wins.
- `-1` means `O` wins.
- `0` means draw.

## File Structure

```text
.
├── tictactoe_minimax.py
└── README.md
```

## Requirements

- Python 3.x
- Pygame

Install dependencies:

```bash
pip install pygame
```

## Running the Game

Run the Python script from the terminal:

```bash
python tictactoe_minimax.py
```

A game window will open. Click on a cell to make your move, and the AI will respond automatically.

## Code Highlights

### Board Initialization

```python
def init_data():
    global data
    data = []
    for i in range(3):
        data.append([0] * 3)
```

### Checking the Winner

```python
def check_result(data):
    # checks rows, columns, diagonals, and whether the board is full
```

### AI Move Selection

```python
def get_ai_move(data):
    res = 10
    best_move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if data[i][j] == 0:
                data[i][j] = O_VAL
                res_of_move = minimax(data, X_VAL)
                data[i][j] = 0
                if res_of_move < res:
                    res = res_of_move
                    best_move = (i, j)
    return best_move
```

### Recursive Minimax Search

```python
def minimax(data, turn):
    (board_full, res) = check_result(data)

    if res == 1:
        return 1
    elif res == -1:
        return -1
    elif board_full == True:
        return 0

    res = turn * -10
    for i in range(3):
        for j in range(3):
            if data[i][j] == 0:
                data[i][j] = turn
                res_of_move = minimax(data, turn * -1)
                data[i][j] = 0
                if turn == X_VAL:
                    res = max(res, res_of_move)
                else:
                    res = min(res, res_of_move)

    return res
```

## Learning Takeaways

This project is a great example of:

- recursive problem solving,
- game tree search,
- state evaluation,
- and building AI that can reason several moves ahead.

It is also a strong introduction to more advanced concepts like alpha-beta pruning, heuristic evaluation, and larger adversarial search problems.

## Future Improvements

Possible upgrades include:

- adding alpha-beta pruning for faster search,
- adding a difficulty setting,
- improving the UI design,
- highlighting the winning line,
- and tracking scores across multiple rounds.

## License

Choose any license you want to apply to this project.