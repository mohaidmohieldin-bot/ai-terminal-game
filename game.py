"""
A basic text-based game on a 5x5 grid.
Player starts at position (0, 0).
Controls: W (up), A (left), S (down), D (right). Type 'quit' to exit.
Collect 'X' items to score. Avoid 'O' hazards!
"""

import os
import random

# Grid dimensions
GRID_SIZE = 5

# Win condition
WIN_SCORE = 10

# Player starting position (row, col)
player_row = 0
player_col = 0

# Score
score = 0

# Collectible position (row, col)
item_row = 0
item_col = 0

# Hazard position (row, col)
hazard_row = 0
hazard_col = 0


def reset_game():
    """Reset all game state for a new game."""
    global player_row, player_col, score, item_row, item_col, hazard_row, hazard_col
    player_row = 0
    player_col = 0
    score = 0
    spawn_item()
    spawn_hazard()


def spawn_item():
    """Place the collectible at a random position not occupied by the player."""
    global item_row, item_col
    while True:
        item_row = random.randint(0, GRID_SIZE - 1)
        item_col = random.randint(0, GRID_SIZE - 1)
        if item_row != player_row or item_col != player_col:
            break


def spawn_hazard():
    """Place the hazard at a random position not occupied by the player or collectible."""
    global hazard_row, hazard_col
    while True:
        hazard_row = random.randint(0, GRID_SIZE - 1)
        hazard_col = random.randint(0, GRID_SIZE - 1)
        if (hazard_row, hazard_col) != (player_row, player_col) and \
           (hazard_row, hazard_col) != (item_row, item_col):
            break


def draw_grid():
    """Draw the grid with the player, collectible, and hazard marked."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if row == player_row and col == player_col:
                print("P", end=" ")
            elif row == item_row and col == item_col:
                print("X", end=" ")
            elif row == hazard_row and col == hazard_col:
                print("O", end=" ")
            else:
                print(".", end=" ")
        print()  # Newline after each row
    print()  # Blank line after grid


def play_game():
    """Run a single game. Returns 'win', 'loss', or 'quit'."""
    global player_row, player_col, score, item_row, item_col, hazard_row, hazard_col
    reset_game()

    while True:
        os.system("clear")
        print(f"Score: {score}/{WIN_SCORE}")
        draw_grid()

        command = input("Move: ").strip().lower()

        if command == "quit":
            return "quit"

        # --- Movement logic ---
        if command == "w" and player_row > 0:
            player_row -= 1
        elif command == "s" and player_row < GRID_SIZE - 1:
            player_row += 1
        elif command == "a" and player_col > 0:
            player_col -= 1
        elif command == "d" and player_col < GRID_SIZE - 1:
            player_col += 1

        # --- Collectible check ---
        if player_row == item_row and player_col == item_col:
            score += 1
            if score >= WIN_SCORE:
                os.system("clear")
                print(f"Score: {score}/{WIN_SCORE}")
                draw_grid()
                print("You win! Congratulations!")
                return "win"
            spawn_item()

        # --- Hazard check ---
        if player_row == hazard_row and player_col == hazard_col:
            os.system("clear")
            print(f"Score: {score}/{WIN_SCORE}")
            draw_grid()
            print("Game Over!")
            return "loss"


def main():
    """Main game loop with play again support."""
    print("Welcome to the Grid Game!")
    print("You are 'P'. Collect 'X' items and avoid 'O' hazards!")
    print("Controls: W (up), A (left), S (down), D (right)")
    print("Type 'quit' to exit.\n")
    input("Press Enter to start...")

    while True:
        result = play_game()

        if result == "quit":
            print("Thanks for playing!")
            break

        # Prompt to play again
        while True:
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again in ("y", "n"):
                break
            print("Please enter 'y' or 'n'.")

        if again == "n":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
