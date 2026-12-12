"""Dice helpers for the guild hall."""

# SKILL 3.1

import random # SKILL 3.5

def roll(sides):
    """Return one random roll from 1 to sides."""
    if sides == 0:
        raise ValueError("Sides can't be 0")
    return random.randint(1, sides)

def roll_many(count, sides):
    """Return a list of count rolls of a die with the given sides."""
    if sides == 0:
        raise ValueError("Sides can't be 0")
    return [roll(sides) for _ in range(count)]

if __name__ == "__main__":
    roll(20)
    roll_many(5, 20)