"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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
