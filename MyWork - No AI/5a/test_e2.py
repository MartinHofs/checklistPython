import unittest

import caves

# SKILL 5.7 / 5.8

def room(name, gold, tunnels=None):
    return {"name": name, "gold": gold, "tunnels": tunnels or []}

class TestCavesMine(unittest.TestCase):
    def setUp(self):
        self.cave = room("Main", 0, [
            room("Side Room 1", 10),
            room("Side Room 2", 20, [room("Deep Room", 100)]),
        ])

    def test_find_missing_room(self):
        self.assertIs(caves.find_room(self.cave, "???"), None)

    def test_total_gold_cave(self):
        self.assertEqual(caves.total_gold(self.cave), 130)