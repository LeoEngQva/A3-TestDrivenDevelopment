class HoldAt:
    def __init__(self, limit):
        self.limit = limit

    def wants_to_roll(self, game):
        return game.turn_total < self.limit
