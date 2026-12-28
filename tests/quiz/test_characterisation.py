"""Characterisation tests for the quiz: they pin down what the game does today, bugs and all."""

import contextlib
import io
import json

import pytest

from quiz.quiz import main


@pytest.fixture
def play(monkeypatch, capsys, tmp_path):
    """Return a function that plays the quiz with the answers, and returns the output."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("random.shuffle", lambda items: None)
    monkeypatch.setattr("random.sample", lambda items, k: items[:k])

    def run(*answers: str, clock_step=2) -> str:
        ticks = iter(range(0, 10_000, clock_step))
        monkeypatch.setattr("time.time", lambda: next(ticks))
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run


def test_a_whole_quiz_game_(play):
    out = play(
        "Leo",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
    )

    assert out.count("Right!") == 5
    assert "Leo, you got 5 of 5 right (100 %)" in out
    assert "Your score: 140" in out
    assert "Perfect! You are the quiz master." in out
    assert "Play again? [y/n]" in out
    assert "Thanks for playing!" in out
    assert "Right! 35 points" in out
    assert "Leo           140  python   1970-01-01" in out
    assert "HIGHSCORES" in out


def test_one_wrong_answer(play):
    out = play(
        "Leo",
        "python",
        "A",
        "A",
        "D",
        "C",
        "B",
        "n",
    )

    assert out.count("Right!") == 4
    assert "Leo, you got 4 of 5 right (80 %)" in out
    assert "Your score: 125" in out
    assert "Well done!" in out
    assert "Wrong, it was 4" in out


def test_joker_removes_two_wrong_answers(play):
    out = play(
        "Leo",
        "python",
        "J",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
    )

    assert out.count("Right!") == 5
    assert "Leo, you got 5 of 5 right (100 %)" in out
    assert "Your score: 140" in out
    assert "Perfect! You are the quiz master." in out
    assert " C) -" in out
    assert " A) -" in out


def test_joker_can_only_be_used_once(play):
    out = play(
        "Leo",
        "python",
        "J",
        "B",
        "J",
        "A",
        "D",
        "C",
        "B",
        "n",
    )

    assert out.count("Right!") == 5
    assert out.count("Please answer A, B, C or D:") == 1
    assert out.count(" A) -") == 1
    assert out.count(" C) -") == 1
    assert "Your score: 140" in out


def test_slow_answers_receive_no_time_bonus(play):
    out = play(
        "Leo",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
        clock_step=12,
    )

    assert out.count("Right!") == 5
    assert "Right! 10 points (12.0 seconds)." in out
    assert "Your score: 110" in out
    assert "Perfect! You are the quiz master." in out


@pytest.mark.parametrize(
    ("answers", "expected_verdict"),
    [
        (["B", "A", "D", "C", "B"], "Perfect! You are the quiz master."),
        (["A", "A", "D", "C", "B"], "Well done!"),
        (["A", "B", "A", "C", "B"], "Not bad."),
        (["A", "B", "A", "A", "B"], "Better luck next time."),
    ],
)
def test_percentage_gives_correct_verdict(play, answers, expected_verdict):
    out = play("Leo", "python", *answers, "n")

    assert expected_verdict in out


def test_start_and_play_a_second_game(play, tmp_path):
    out = play(
        "First_player",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "y",
        "Second_player",
        "animals",
        "D",
        "C",
        "B",
        "A",
        "D",
        "n",
    )

    assert "First_player" in out
    assert "Second_player" in out
    assert out.count("QUIZ NIGHT") == 2
    assert "Thanks for playing!" in out
    assert out.count("HIGHSCORES") == 2

    with open(tmp_path / "highscores.json", encoding="utf-8") as f:
        highscores = json.load(f)

    assert len(highscores) == 2

    assert highscores[0]["name"] == "First_player"
    assert highscores[0]["score"] == 140
    assert highscores[0]["category"] == "python"

    assert highscores[1]["name"] == "Second_player"
    assert highscores[1]["score"] == 140
    assert highscores[1]["category"] == "animals"


def test_an_answer_between_5_and_10_seconds_gives_time_bounus(play):
    out = play(
        "Leo",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
        clock_step=8,
    )

    assert out.count("Right!") == 5
    assert "Right! 12 points (8.0 seconds)." in out
    assert "Your score: 122" in out
    assert "Perfect! You are the quiz master." in out


def test_empty_name_gives_predetermined_name(play, tmp_path):
    out = play(
        "",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
    )

    with open(tmp_path / "highscores.json", encoding="utf-8") as f:
        highscores = json.load(f)

    assert len(highscores) == 1

    assert highscores[0]["name"] == "Anonymous"
    assert highscores[0]["score"] == 140
    assert highscores[0]["category"] == "python"
