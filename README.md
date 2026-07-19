# Dragon Academy

A terminal-based Python game where you play as a novice dragon rider training in the volcanic highlands. Navigate a 5x5 grid, collect dragon eggs to score, and avoid erupting volcanoes!

## Features

- **WASD Movement** - Navigate the grid using W (up), A (left), S (down), D (right)
- **Collectible Items** - Gather eggs (🥚) scattered across the grid to increase your score
- **Hazard Avoidance** - Dodge volcanoes (🌋) that end the game on contact
- **Score Tracking** - Your progress is displayed each turn (Score: X/10)
- **Win Condition** - Collect 10 eggs to win the game
- **Game Over** - Stepping on a volcano triggers an immediate game over
- **Play Again** - After winning or losing, choose to play again or exit
- **Clean Grid Rendering** - The terminal clears and re-renders the grid each turn

## How to Run

### Start the Game

```bash
python game.py
```

### Run the Tests

```bash
python -m pytest test_game.py -v
```

This runs 36 automated tests covering movement, boundaries, collectibles, hazards, grid rendering, and game reset functionality.

## What I Learned

### Iterative Development

This project was built incrementally, starting with a basic grid and player, then layering features one at a time: movement, collectibles, hazards, win/lose conditions, play-again support, and finally theming. Each step built on a working foundation, making it easy to isolate and fix issues as they arose.

### Engineering Prompts to Prevent Regression

Every time a new feature was added, I ran the existing test suite to catch unintended side effects. For example, when switching from text characters (P, X, O) to emojis, 7 grid-drawing tests failed immediately - guiding exactly which assertions needed updating. This practice of "test first, then change" prevented bugs from creeping into previously working code.

### Automated Testing with Pytest

Writing tests alongside game features ensured reliability from the start. The test suite covers:
- Player movement in all four directions
- Boundary checks preventing movement off the grid
- Collectible spawning, collection, and respawning
- Hazard spawning and collision detection
- Grid rendering accuracy
- Game state reset functionality

Having 36 tests that run in under 0.2 seconds gives confidence to refactor and extend the game without fear of breaking existing features.

---

*Built with Python 3.11 and Pytest*
