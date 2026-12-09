import os
import tempfile
import unittest

import roster

# SKILL 2.7 / 2.8

class TestRosterMine(unittest.TestCase):
    def setUp(self):
        self.temp_db_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db_file.close()
        self.roster = roster.Roster(self.temp_db_file.name)

    def tearDown(self):
        os.unlink(self.temp_db_file.name)

    def test_heroes_in_roles(self):
        self.roster.add_hero("Brenna", "Warrior", 3)
        self.roster.add_hero("Elsbeth", "Mage", 4)
        heroes = self.roster.heroes_in_roles()
        self.assertEqual(len(heroes), 2)

    def test_avg_level_after_level_up(self):
        self.roster.add_hero("Dax", "Rogue", 2)
        self.roster.level_uo("Dax")
        avg = self.roster.average_level()
        self.assertIs(avg, 3)


if __name__ == "__main__":
    unittest.main()