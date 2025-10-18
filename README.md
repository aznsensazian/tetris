# Tetris Game

A classic Tetris game implemented in Python using Pygame.

## Features

- Classic Tetris gameplay with all 7 standard pieces (I, O, T, S, Z, J, L)
- Piece rotation and movement
- Line clearing mechanics
- Score tracking and level progression
- Next piece preview
- Game over detection and restart functionality
- Smooth controls and animations

## Installation

1. Make sure you have Python 3.6+ installed
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

```bash
python tetris.py
```

## Controls

- **Arrow Keys**: Move pieces left/right and soft drop
- **Up Arrow**: Rotate piece
- **Space**: Hard drop (instant drop)
- **R**: Restart game (when game over)

## Game Rules

- Pieces fall from the top of the grid
- Complete horizontal lines to clear them and score points
- Game speed increases with each level
- Game ends when pieces reach the top of the grid

## Scoring

- 100 points per line cleared
- Score multiplier increases with level
- Level increases every 10 lines cleared

Enjoy playing Tetris!
