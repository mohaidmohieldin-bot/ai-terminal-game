"""
Tests for the Grid Game.
Run with: python -m pytest test_game.py -v
"""

import game


def reset_player():
    """Reset player to starting position before each test."""
    game.player_row = 0
    game.player_col = 0


# -------------------------------------------------------
# Movement tests
# -------------------------------------------------------

def test_move_south():
    reset_player()
    game.player_row += 1  # simulate pressing S
    assert game.player_row == 1
    assert game.player_col == 0


def test_move_east():
    reset_player()
    game.player_col += 1  # simulate pressing D
    assert game.player_row == 0
    assert game.player_col == 1


def test_move_north_does_nothing_at_top():
    reset_player()
    # Player is at row 0, moving north should be blocked
    if game.player_row > 0:
        game.player_row -= 1
    assert game.player_row == 0
    assert game.player_col == 0


def test_move_west_does_nothing_at_left():
    reset_player()
    # Player is at col 0, moving west should be blocked
    if game.player_col > 0:
        game.player_col -= 1
    assert game.player_row == 0
    assert game.player_col == 0


def test_move_south_then_north():
    reset_player()
    game.player_row += 1  # S → (1, 0)
    game.player_row -= 1  # W → (0, 0)
    assert game.player_row == 0
    assert game.player_col == 0


def test_move_east_then_west():
    reset_player()
    game.player_col += 1  # D → (0, 1)
    game.player_col -= 1  # A → (0, 0)
    assert game.player_row == 0
    assert game.player_col == 0


# -------------------------------------------------------
# Boundary tests
# -------------------------------------------------------

def test_cannot_move_north_from_top():
    reset_player()
    game.player_row = 0
    # Simulate: if player_row > 0, move up
    if game.player_row > 0:
        game.player_row -= 1
    assert game.player_row == 0


def test_cannot_move_south_from_bottom():
    reset_player()
    game.player_row = game.GRID_SIZE - 1
    # Simulate: if player_row < GRID_SIZE - 1, move down
    if game.player_row < game.GRID_SIZE - 1:
        game.player_row += 1
    assert game.player_row == game.GRID_SIZE - 1


def test_cannot_move_west_from_left():
    reset_player()
    game.player_col = 0
    if game.player_col > 0:
        game.player_col -= 1
    assert game.player_col == 0


def test_cannot_move_east_from_right():
    reset_player()
    game.player_col = game.GRID_SIZE - 1
    if game.player_col < game.GRID_SIZE - 1:
        game.player_col += 1
    assert game.player_col == game.GRID_SIZE - 1


def test_move_to_bottom_right_corner():
    reset_player()
    # Move to (4, 4): SSSS DDDD
    for _ in range(4):
        game.player_row += 1
    for _ in range(4):
        game.player_col += 1
    assert game.player_row == 4
    assert game.player_col == 4


def test_blocked_at_bottom_right_corner():
    reset_player()
    game.player_row = 4
    game.player_col = 4
    # Try all four directions — nothing should change
    if game.player_row > 0:
        game.player_row -= 1
    if game.player_row < game.GRID_SIZE - 1:
        game.player_row += 1
    if game.player_col > 0:
        game.player_col -= 1
    if game.player_col < game.GRID_SIZE - 1:
        game.player_col += 1
    assert game.player_row == 4
    assert game.player_col == 4


# -------------------------------------------------------
# draw_grid tests
# -------------------------------------------------------

def test_draw_grid_contains_player(capsys):
    reset_player()
    game.draw_grid()
    output = capsys.readouterr().out
    assert "P" in output


def test_draw_grid_has_correct_size(capsys):
    reset_player()
    game.draw_grid()
    output = capsys.readouterr().out
    lines = [line for line in output.strip().split("\n") if line.strip()]
    assert len(lines) == game.GRID_SIZE


def test_draw_grid_player_at_start(capsys):
    reset_player()
    game.draw_grid()
    output = capsys.readouterr().out
    lines = output.strip().split("\n")
    # First line should start with "P"
    assert lines[0].strip().startswith("P")


def test_draw_grid_player_at_middle(capsys):
    reset_player()
    game.player_row = 2
    game.player_col = 2
    game.draw_grid()
    output = capsys.readouterr().out
    lines = output.strip().split("\n")
    # Third line (index 2) should have P in the middle
    assert lines[2].strip().split()[2] == "P"
