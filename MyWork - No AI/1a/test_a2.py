import os
import tempfile
import unittest

import journal

# SKILL 1.5 / 1.6

class TestJournalMine(unittest.TestCase):
    def setUp(self): # This method is called before each test. It creates a temporary directory and sets the path for the journal file within that directory.
            folder = tempfile.mkdtemp()
            self.path = os.path.join(folder, "journal.txt")

    def test_add_entry_with_space_in_place_name(self):
        journal.add_entry(self.path, "Glow Worm Grotto", 12)
        self.assertEqual(journal.read_entries(self.path), [("Glow Worm Grotto", 12)])

    def test_total_gold_after_some_entries(self):
        journal.add_entry(self.path, "Puff Mines", 15)
        journal.add_entry(self.path, "Iron Hold", 40)
        journal.add_entry(self.path, "Slime Nest", 5)
        self.assertEqual(journal.total_gold(self.path), 60)


if __name__ == "__main__":
    unittest.main()