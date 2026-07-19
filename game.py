"""
A basic text-based game on a 5x5 grid.
Player starts at position (0, 0).
Controls: W (up), A (left), S (down), D (right). Type 'quit' to exit.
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


def spawn_item():
    """Place the collectible at a random position not occupied by the player."""
    global item_row, item_col
    while True:
        item_row = random.randint(0, GRID_SIZE - 1)
        item_col = random.randint(0, GRID_SIZE - 1)
        if item_row != player_row or item_col != player_col:
            break


def draw_grid():
    """Draw the grid with the player and collectible marked."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if row == player_row and col == player_col:
                print("P", end=" ")
            elif row == item_row and col == item_col:
                print("X", end=" ")
            else:
                print(".", end=" ")
        print()  # Newline after each row
    print()  # Blank line after grid


def main():
    """Main game loop."""
    global player_row, player_col, score

    print("Welcome to the Grid Game!")
    print("You are 'P'. Collect the 'X' items!")
    print("Controls: W (up), A (left), S (down), D (right)")
    print("Type 'quit' to exit.\n")
    input("Press Enter to start...")

    spawn_item()

    while True:
        os.system("clear")
        print(f"Score: {score}/{WIN_SCORE}")
        draw_grid()

        command = input("Move: ").strip().lower()

        if command == "quit":
            print("Thanks for playing!")
            break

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
                break
            spawn_item()


if __name__ == "__main__":
    main()
