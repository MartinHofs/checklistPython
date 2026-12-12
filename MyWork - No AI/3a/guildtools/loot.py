"""Loot and bonus gold helpers for the guild hall."""

# SKILL 3.1

import math # SKILL 3.5
from guildtools.dice import roll

def split_loot(total, heroes):
    """Return each hero's share of the gold, rounded up."""
    if heroes == 0:
        raise ZeroDivisionError("Can't divide by 0")
    return math.ceil(total / heroes)

def bonus_gold():
    """Return a random bonus amount of gold."""
    return roll(6) * 10

if __name__ == "__main__":
    split_loot(500, 20)