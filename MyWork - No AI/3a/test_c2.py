import unittest

from guildtools import dice

# SKILL 3.6 / 3.7

class TestDice(unittest.TestCase):
    def test_roll(self):
        res = dice.roll(6)
        self.assertIsInstance(res, int)
        self.assertIn(res, range(1, 7))

    def test_roll_many(self):
        res = dice.roll_many(5, 6)
        self.assertIsInstance(res, list)
        self.assertEqual(len(res), 5)
        for roll in res:
            self.assertIsInstance(roll, int)
            self.assertIn(roll, range(1, 7))