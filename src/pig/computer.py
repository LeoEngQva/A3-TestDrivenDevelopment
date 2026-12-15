"""The rules for when a computer should hold or roll"""


class HoldAt:
    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        """True when computer should roll"""
        return (
            game.turn_total < self.limit and game.scores[game.player] + game.turn_total < game.goal
        )


def play_turn(game, strategy):
    dice_rolls = []
    current_player = game.player
    while strategy.wants_to_roll(game):
        dice_rolls.append(game.roll())
        if current_player != game.player:
            return dice_rolls
    game.hold()
    return dice_rolls
