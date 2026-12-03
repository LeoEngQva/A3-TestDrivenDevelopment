"""Tests for pig.game."""

# A new game: who starts, the scores, the goal.
# A roll from 2 to 6 adds to the turn total; a 1 loses it and ends the turn
# Holding adds the turn total to the score and ends the turn; the turn goes to next player
# Reaching the goal wins, and ends game. Nothing more can be done.
# The games that cannot be created

import pytest

from pig.game import PigGame


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100


def test_a_roll_adds_to_the_turn_total(game):
    game.die = FakeDie(5)

    game.roll()

    assert game.turn_total == 5


def test_rolls_add_up_during_a_turn(game):
    # Arrange
    game.die = FakeDie(4, 2)

    # Act
    game.roll()
    game.roll()

    # Assert
    assert game.turn_total == 6


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    # Arrange
    game.die = FakeDie(3, 1)

    # Act
    game.roll()
    game.roll()

    # Assert
    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game):
    # Arrange
    game.die = FakeDie(5, 2)

    # Act
    game.roll()
    game.roll()
    game.hold()

    # Assert
    assert game.scores["Ada"] == 7


def test_a_hold_without_any_roll_passes_the_turn(game):
    # Act
    game.hold()

    # Assert
    assert game.scores["Ada"] == 0
    assert game.player == "Bo"
