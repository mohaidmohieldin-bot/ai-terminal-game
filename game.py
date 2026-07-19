"""
A basic text-based game on a 5x5 grid.
Player starts at position (0, 0).
Controls: W (up), A (left), S (down), D (right). Type 'quit' to exit.
"""

import os

# Grid dimensions
GRID_SIZE = 5

# Player starting position (row, col)
player_row = 0
player_col = 0


def draw_grid():
    """Draw the grid with the player's position marked."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if row == player_row and col == player_col:
                print("P", end=" ")
            else:
                print(".", end=" ")
        print()  # Newline after each row
    print()  # Blank line after grid


def main():
    """Main game loop."""
    global player_row, player_col

    print("Welcome to the Grid Game!")
    print("You are 'P'. Empty spaces are '.'.")
    print("Controls: W (up), A (left), S (down), D (right)")
    print("Type 'quit' to exit.\n")
    input("Press Enter to start...")

    while True:
        os.system("clear")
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


if __name__ == "__main__":
    main()
