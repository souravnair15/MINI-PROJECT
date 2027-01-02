"""Storage checks. Uses a fresh file per test, never the desktop user's database."""
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from task_manager import Tasks


class TaskTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.path = Path(temporary.name) / "tasks.db"
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        self.tasks = Tasks(self.db)

    def test_completed_renamed_task_survives_restart(self):
        task = self.tasks.add("Read")
        self.tasks.toggle(task)
        self.tasks.rename(task, " Read chapter 2 ")
        self.db.close()
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(Tasks(db).all(), [(task, "Read chapter 2", 1)])

    def test_reopening_a_task(self):
        task = self.tasks.add("Practice")
        self.tasks.toggle(task)
        self.tasks.toggle(task)
        self.assertEqual(self.tasks.all()[0][2], 0)

    def test_duplicate_titles_are_independent(self):
        first = self.tasks.add("Review")
        second = self.tasks.add("Review")
        self.tasks.delete(first)
        self.assertEqual(self.tasks.all(), [(second, "Review", 0)])

    def test_invalid_name_does_not_change_existing_task(self):
        task = self.tasks.add("Draft")
        for title in [" ", "", "x" * 161]:
            with self.subTest(title=title), self.assertRaises(ValueError):
                self.tasks.rename(task, title)
        self.assertEqual(self.tasks.all(), [(task, "Draft", 0)])

    def test_literal_text(self):
        title = "Review Sam's code — 100% ✓"
        task = self.tasks.add(title)
        self.assertEqual(self.tasks.all(), [(task, title, 0)])

    def test_stale_selection_cannot_change_a_new_task(self):
        old = self.tasks.add("Draft")
        self.tasks.delete(old)
        current = self.tasks.add("New")
        with self.assertRaises(ValueError):
            self.tasks.toggle(old)
        self.assertEqual(self.tasks.all(), [(current, "New", 0)])


if __name__ == "__main__":
    unittest.main()
