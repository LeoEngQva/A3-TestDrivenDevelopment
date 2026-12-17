"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def roll_die() -> int:
    """Roll a six-sided die and return its value."""
    return random.randint(1, 6)


def human_turn(score: int, roll=roll_die, say=print, ask=input) -> int:
    """Play a human turn and return the updated score.

    The player can roll or hold. Rolling a 1 loses the turn total.
    The roll, say, and ask parameters allow testing with stand-ins.
    """
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_wants_to_roll(score, turn_total) -> bool:
    """Return True if the computer should roll again.

    The computer rolls while its turn total is below the holding
    limit and its combined score is below the winning goal.
    """
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def computer_turn(score: int, roll=roll_die, pause=0.5, say=print) -> int:
    """Play a computer turn and return the updated score.

    The computer rolls until it reaches its holding limit,
    reaches the winning goal, or rolls a 1.
    The roll, pause, and say parameters allow controlled testing.
    """
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(roll=roll_die, pause: float = 0.5, say=print, ask=input) -> str:
    """Play a complete game of Pig and return the winner.

    The human and computer take turns until one reaches GOAL.
    Returns 'you' if the human wins or 'computer' otherwise.
    """
    human_score = 0
    computer_score = 0
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        human_score = human_turn(human_score, roll=roll, say=say, ask=ask)
        if human_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, roll=roll, pause=pause, say=say)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {human_score}, the computer {computer_score}.")


def main():
    """Run Pig games until the player chooses to quit."""
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
