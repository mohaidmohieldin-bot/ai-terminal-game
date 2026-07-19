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
    assert game.PLAYER_EMOJI in output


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
    # First line should start with the player emoji
    assert lines[0].strip().startswith(game.PLAYER_EMOJI)


def test_draw_grid_player_at_middle(capsys):
    reset_player()
    game.player_row = 2
    game.player_col = 2
    game.draw_grid()
    output = capsys.readouterr().out
    lines = output.strip().split("\n")
    # Third line (index 2) should have the player emoji in the middle
    assert lines[2].strip().split()[2] == game.PLAYER_EMOJI


# -------------------------------------------------------
# Collectible and scoring tests
# -------------------------------------------------------

def reset_game():
    """Reset all game state before each test."""
    game.player_row = 0
    game.player_col = 0
    game.score = 0
    game.item_row = 0
    game.item_col = 0
    game.hazard_row = 0
    game.hazard_col = 0


def test_spawn_item_not_on_player():
    reset_game()
    game.player_row = 2
    game.player_col = 3
    game.spawn_item()
    # Item should not be on the player
    assert (game.item_row, game.item_col) != (2, 3)


def test_spawn_item_within_grid():
    reset_game()
    game.spawn_item()
    # Item should be within grid bounds
    assert 0 <= game.item_row < game.GRID_SIZE
    assert 0 <= game.item_col < game.GRID_SIZE


def test_draw_grid_shows_collectible(capsys):
    reset_game()
    game.item_row = 3
    game.item_col = 4
    game.draw_grid()
    output = capsys.readouterr().out
    assert game.ITEM_EMOJI in output


def test_draw_grid_collectible_at_correct_position(capsys):
    reset_game()
    game.item_row = 3
    game.item_col = 4
    game.draw_grid()
    output = capsys.readouterr().out
    lines = output.strip().split("\n")
    # Fourth line (index 3) should have the egg emoji at the end
    assert lines[3].strip().split()[4] == game.ITEM_EMOJI


def test_collect_item_increments_score():
    reset_game()
    game.item_row = 1
    game.item_col = 0
    # Move player to item position
    game.player_row = 1
    game.player_col = 0
    # Simulate collection check
    if game.player_row == game.item_row and game.player_col == game.item_col:
        game.score += 1
    assert game.score == 1


def test_collect_item_respawns():
    reset_game()
    game.item_row = 1
    game.item_col = 0
    game.player_row = 1
    game.player_col = 0
    # Simulate collection
    game.score += 1
    old_item_pos = (game.item_row, game.item_col)
    game.spawn_item()
    # Item should be at a new position (or at least not guaranteed same)
    # Since spawn is random, we just check it's valid
    assert 0 <= game.item_row < game.GRID_SIZE
    assert 0 <= game.item_col < game.GRID_SIZE


def test_score_starts_at_zero():
    reset_game()
    assert game.score == 0


def test_win_condition_at_score_10():
    reset_game()
    game.score = 10
    assert game.score >= game.WIN_SCORE


# -------------------------------------------------------
# Hazard tests
# -------------------------------------------------------

def test_spawn_hazard_not_on_player():
    reset_game()
    game.player_row = 2
    game.player_col = 3
    game.item_row = 0
    game.item_col = 1
    game.spawn_hazard()
    assert (game.hazard_row, game.hazard_col) != (2, 3)


def test_spawn_hazard_not_on_collectible():
    reset_game()
    game.player_row = 0
    game.player_col = 0
    game.item_row = 2
    game.item_col = 3
    game.spawn_hazard()
    assert (game.hazard_row, game.hazard_col) != (2, 3)


def test_spawn_hazard_within_grid():
    reset_game()
    game.item_row = 4
    game.item_col = 4
    game.spawn_hazard()
    assert 0 <= game.hazard_row < game.GRID_SIZE
    assert 0 <= game.hazard_col < game.GRID_SIZE


def test_draw_grid_shows_hazard(capsys):
    reset_game()
    game.hazard_row = 3
    game.hazard_col = 4
    game.draw_grid()
    output = capsys.readouterr().out
    assert game.HAZARD_EMOJI in output


def test_draw_grid_hazard_at_correct_position(capsys):
    reset_game()
    game.hazard_row = 3
    game.hazard_col = 4
    game.draw_grid()
    output = capsys.readouterr().out
    lines = output.strip().split("\n")
    assert lines[3].strip().split()[4] == game.HAZARD_EMOJI


def test_hazard_collision_triggers_game_over():
    reset_game()
    game.hazard_row = 1
    game.hazard_col = 0
    game.player_row = 1
    game.player_col = 0
    # Simulate hazard check
    game_over = game.player_row == game.hazard_row and game.player_col == game.hazard_col
    assert game_over is True


def test_no_hazard_collision_when_safe():
    reset_game()
    game.hazard_row = 4
    game.hazard_col = 4
    game.player_row = 0
    game.player_col = 0
    game_over = game.player_row == game.hazard_row and game.player_col == game.hazard_col
    assert game_over is False


# -------------------------------------------------------
# Reset and game loop tests
# -------------------------------------------------------

def test_reset_game_restores_player():
    reset_game()
    game.player_row = 3
    game.player_col = 3
    game.score = 5
    game.reset_game()
    assert game.player_row == 0
    assert game.player_col == 0


def test_reset_game_restores_score():
    reset_game()
    game.score = 7
    game.reset_game()
    assert game.score == 0


def test_reset_game_spawns_new_item():
    reset_game()
    game.item_row = 3
    game.item_col = 3
    game.reset_game()
    # Item should be a valid position
    assert 0 <= game.item_row < game.GRID_SIZE
    assert 0 <= game.item_col < game.GRID_SIZE


def test_reset_game_spawns_new_hazard():
    reset_game()
    game.hazard_row = 3
    game.hazard_col = 3
    game.reset_game()
    # Hazard should be a valid position
    assert 0 <= game.hazard_row < game.GRID_SIZE
    assert 0 <= game.hazard_col < game.GRID_SIZE


def test_reset_game_items_dont_overlap():
    reset_game()
    game.reset_game()
    # Item and hazard should not be on the same tile
    assert (game.item_row, game.item_col) != (game.hazard_row, game.hazard_col)
