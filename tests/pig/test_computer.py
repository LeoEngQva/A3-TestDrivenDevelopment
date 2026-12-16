# HoldAt
#   1. [x] HoldAt(20) rolls when the turn total is 0
#   2. [x] HoldAt(20) holds when the turn total is 20
#   3. [x] HoldAt(20) rolls when the turn total is 19, and holds at 25
#   4. [x] the limit is 20 by default
#   5. [x] the limit can be chosen: HoldAt(10) holds at 10
#   6. [x] holds below the limit when holding wins the game: score 95, turn total 5, goal 100
#   7. [x] rolls when holding is one short of winning: score 95, turn total 4

# play_turn
#   8. [x] rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
#   9. [x] stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
#  10. [x] returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
#  11. [x] can win the game: score 95, a 6, and Ada has won
#  12. [x] two computer players play a whole game to the end


"""Tests for pig.computer: a computer player for Pig, built test first."""

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


def test_hold_at_20_holds_when_turn_total_is_20(game):
    strategy = HoldAt(20)
    game.turn_total = 20

    assert not strategy.wants_to_roll(game)


def test_limit_is_20_by_default(game):
    strategy = HoldAt()

    game.turn_total = 19

    assert strategy.wants_to_roll(game)

    game.turn_total = 20

    assert not strategy.wants_to_roll(game)


def test_holds_below_limit_when_holding_would_win(game):
    strategy = HoldAt(20)

    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


@pytest.mark.parametrize(
    ("turn_total", "scores", "limit", "expected"),
    [
        (19, 0, 20, True),
        (25, 0, 20, False),
        (9, 0, 10, True),
        (10, 0, 10, False),
        (4, 95, 20, True),
    ],
    ids=(
        "rolls_below_limit_20",
        "holds_above_limit_20",
        "rolls_below_limit_10",
        "holds_at_limit_10",
        "rolls_one_point_short_of_winning",
    ),
)
def test_hold_at_rolls_or_holds_based_on_limit_and_score(game, turn_total, scores, limit, expected):
    strategy = HoldAt(limit)
    game.turn_total = turn_total
    game.scores[game.player] = scores

    assert strategy.wants_to_roll(game) == expected


def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_play_turn_stops_when_rolling_a_1(game, fake_die):
    game.die = fake_die(6, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_play_turn_return_dice_values(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    values = play_turn(game, HoldAt())

    assert values == [6, 6, 6, 4]


def test_play_turn_can_win_game(game, fake_die):
    game.die = fake_die(6)
    game.scores["Ada"] = 95

    play_turn(game, HoldAt())

    assert game.is_over()
    assert game.winner == "Ada"


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
