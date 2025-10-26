# coin.py
import random
class Coin:
    # attribute
    def __init__(self):
        self.side_up = "heads"
    # methods
    def toss(self):
        if random.randint(0, 1) == 0:
            self.side_up = "heads"
        else:
            self.side_up = "tails"
    def get_side_up(self):
        return self.side_up

