import unittest
import tasks


class TaskTests(unittest.TestCase):
    def setUp(self):
        self.db = tasks.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_dates(self):
        key = tasks.add(self.db, " Study ", "2026-01-01")
        tasks.add(self.db, "Rest", "2026-01-02")
        for done in (True, True, False):
            tasks.set_done(self.db, key, done)
            self.assertEqual(tasks.daily(self.db, "2026-01-01"), [(key, "Study", done)])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            tasks.add(self.db, "  ")
        with self.assertRaises(ValueError):
            tasks.set_done(self.db, 99, True)
