"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_computer_holds_at_the_limit():
    assert not computer_wants_to_roll(0, 20)


def test_computer_holds_when_above_limit():
    assert not computer_wants_to_roll(0, 21)


@pytest.mark.parametrize("turn_total", [1, 10, 19])
def test_computer_rolls_when_turn_total_is_below_limit(turn_total):
    assert computer_wants_to_roll(0, turn_total)


def test_computer_rolls_when_1_away_from_goal():
    assert computer_wants_to_roll(95, 4)


@pytest.mark.parametrize("answer", ["h", "H", " h ", " H "])
def test_is_hold_returns_true_for_h_inputs(answer):
    assert is_hold(answer)


@pytest.mark.parametrize("answer", ["a", "r", "1", "", "  ", "q"])
def test_is_hold_returns_false_for_anything_but_h_inputs(answer):
    assert not is_hold(answer)


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """A stand-in for a die that gives the values, in order."""
    queue = list(values)
    return lambda: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_rolling_a_1_ends_your_turn_but_keeps_score():
    said = []

    score = human_turn(10, roll=dice(4, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 4.", "You rolled a 1 and lose your turn total."]


def test_computer_turn_holds_at_limit():
    said = []

    score = computer_turn(0, roll=dice(6, 6, 6, 4), pause=0, say=said.append)

    assert score == 22
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 4.",
        "The computer holds. Its score is 22.",
    ]


def test_rolling_a_1_ends_computer_turn_but_keeps_score():
    said = []

    score = computer_turn(10, roll=dice(6, 1), pause=0, say=said.append)

    assert score == 10
    assert said == ["The computer rolled a 6.", "The computer rolled a 1 and loses its turn total."]


def test_computer_turn_approaches_goal():
    said = []

    score = computer_turn(95, roll=dice(6), pause=0, say=said.append)

    assert score == 101
    assert said == ["The computer rolled a 6.", "The computer holds. Its score is 101."]


def test_computer_turn_already_reached_goal():
    said = []

    score = computer_turn(100, roll=dice(), pause=0, say=said.append)

    assert score == 100
    assert said == ["The computer holds. Its score is 100."]


def test_whole_game_human_wins():
    said = []
    rolls = [6, 6, 6, 6, 1] * 4 + [6, 6, 6, 6]
    replies = ["r", "r", "r", "r", "h"] * 5

    winner = play(roll=dice(*rolls), ask=answers(*replies), say=said.append, pause=0)

    assert winner == "you"
    assert "You win!" in said


def test_whole_game_computer_wins():
    said = []
    rolls = [1, 6, 6, 6, 6] * 5
    replies = ["r"] * 5

    winner = play(roll=dice(*rolls), ask=answers(*replies), say=said.append, pause=0)

    assert winner == "computer"
    assert "The computer wins." in said
