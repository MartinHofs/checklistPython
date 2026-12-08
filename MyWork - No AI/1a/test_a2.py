import os
import tempfile
import unittest

import journal

class TestJournalMine(unittest.TestCase):
    def test_add_entry_with_space_in_place_name(self):
        path = "test_space.txt"
        with open(path, "w") as file:
            file.write("")
        journal.add_entry(path, "Glow Worm Grotto", 12)
        self.assertEqual(journal.read_entries(path), [("Glow Worm Grotto", 12)])

    def test_total_gold_after_some_entries(self):
        path = "test_space.txt"
        with open(path, "w") as file:
            file.write("")
        journal.add_entry(path, "Puff Mines", 15)
        journal.add_entry(path, "Iron Hold", 40)
        journal.add_entry(path, "Slime Nest", 5)
        self.assertEqual(journal.total_gold(path), 60)


if __name__ == "__main__":
    unittest.main()