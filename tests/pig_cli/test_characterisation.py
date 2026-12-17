"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_a_1_loses_turn_for_you_and_computer(run):
    output = run(["r"], [1, 1])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize(
    ("input", "roll", "print"),
    [
        (
            ["a"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["A"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["b"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["B"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["c"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["C"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["d"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["D"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["e"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["E"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["f"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["F"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["g"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["G"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["i"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["I"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["j"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["J"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["k"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["K"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["l"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["L"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["m"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["M"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["n"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["N"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["o"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["O"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["p"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["P"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["q"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["Q"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["r"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["R"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["s"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["S"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["t"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["T"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["u"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["U"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["v"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["V"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["w"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["W"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["x"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["X"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["y"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["Y"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["z"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            ["Z"],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
        (
            [""],
            [2],
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 2.\n"
                "Your turn total is 2. Roll or hold? [r/h] "
            ),
        ),
    ],
)
def test_any_answer_but_h_rolls(run, input, roll, print):
    output = run(input, roll)

    assert output == print


def test_you_win_and_quit_with_n(run):
    output = run(["r"] * 17 + ["h", "n"], [6] * 17)

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
        "You win!\n"
        "Play again? [y/n] Bye!\n"
    )


def test_computer_wins_by_holding_below_limit_when_that_would_win_and_answer_y_to_play_again(run):
    output = run(["h"] * 5 + ["y"], [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 24.\n"
        "You have 0, the computer 24.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 48.\n"
        "You have 0, the computer 48.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 72.\n"
        "You have 0, the computer 72.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 96.\n"
        "You have 0, the computer 96.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 102.\n"
        "The computer wins.\n"
        "Play again? [y/n] Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize(
    ("input", "roll", "print"),
    [
        (
            ["r"] * 17 + ["h", "a"],
            [6] * 17,
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
                "You win!\n"
                "Play again? [y/n] Bye!\n"
            ),
        ),
        (
            ["r"] * 17 + ["h", "Y"],
            [6] * 17,
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
                "You win!\n"
                "Play again? [y/n] Bye!\n"
            ),
        ),
        (
            ["r"] * 17 + ["h", "x"],
            [6] * 17,
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
                "You win!\n"
                "Play again? [y/n] Bye!\n"
            ),
        ),
        (
            ["r"] * 17 + ["h", ""],
            [6] * 17,
            (
                "Pig: the first to 100 wins. A 1 loses your turn total.\n"
                "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
                "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
                "You win!\n"
                "Play again? [y/n] Bye!\n"
            ),
        ),
    ],
)
def test_any_answer_but_small_y_quits_game(run, input, roll, print):
    output = run(input, roll)

    assert output == print
