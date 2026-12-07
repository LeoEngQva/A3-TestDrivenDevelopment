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
def won_game():
    """A game with 4 rolls making total over 20, representing a won game."""
    return PigGame(["Leo", "Ada"], goal=20, die=FakeDie(6, 6, 6, 6))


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


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    game.die = FakeDie(value)

    game.roll()

    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),  # many small rolls
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total):
    game.die = FakeDie(*rolls)

    for _ in rolls:
        game.roll()

    assert game.turn_total == turn_total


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


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    # Arrange
    players = []
    for num in range(1, count + 1):
        players.append(f"Player {num}")

    game = PigGame(players)

    # Act
    for _ in range(count):
        game.hold()

    # Assert
    assert game.player == "Player 1"


@pytest.mark.parametrize(
    ("players", "goal", "message"),
    [
        (["Leo"], 10, "at least 2 players"),  # need more than 1 player
        ([], 30, "at least 2 players"),  # check if no players
        (["Leo", "Leo"], 50, "need different names"),  # check that names are different
        (["Leo", "Ada"], 0, "goal must be"),  # goal must be atleast 1
    ],
)
def test_a_new_game_that_cannot_be_created(players, goal, message):
    with pytest.raises(ValueError, match=message):
        PigGame(players, goal=goal)


def test_a_goal_of_1_is_allowed():
    # Arrange
    game = PigGame(["Leo", "Ada"], goal=1)

    # Assert
    assert game.goal == 1


def test_no_roll_after_the_game_is_over(won_game):
    # Act
    for _ in range(4):
        won_game.roll()
    won_game.hold()

    # Assert
    with pytest.raises(RuntimeError, match="the game is over"):
        won_game.roll()


def test_no_hold_after_the_game_is_over(won_game):
    # Act
    for _ in range(4):
        won_game.roll()
    won_game.hold()

    # Assert
    with pytest.raises(RuntimeError, match="the game is over"):
        won_game.hold()


def test_a_score_exactly_at_the_goal_wins(game):
    # Arrange
    game.die = FakeDie(6, 6, 4, 4)

    # Act
    for _ in range(4):
        game.roll()

    game.hold()

    # Assert
    assert game.winner == "Ada"
