import unittest

import creatures

# SKILL 4.7 / 4.8

class TestCreaturesMine(unittest.TestCase):
    def test_creature_missing_health(self):
        with self.assertRaises(TypeError):
            creatures.Creature("Thing")

    def test_dragon_breath(self):
        d = creatures.Dragon("Dagron")
        self.assertEqual(d.breath, "fire")