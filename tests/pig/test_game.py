"""Tests for pig.game."""

# A new game: who starts, the scores, the goal.
# A roll from 2 to 6 adds to the turn total; a 1 loses it and ends the turn
# Holding adds the turn total to the score and ends the turn; the turn goes to next player
# Reaching the goal wins, and ends game. Nothing more can be done.
# The games that cannot be created

import pytest

from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"
