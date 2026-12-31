import unittest
from datetime import date
import tasks
from report import week


class ReportTests(unittest.TestCase):
    def test_new_year(self):
        db = tasks.connect(":memory:")
        self.addCleanup(db.close)
        tasks.add(db, "Earlier", "2025-12-25")
        tasks.set_done(db, tasks.add(db, "Study", "2025-12-26"), True)
        rows = list(week(db, date(2026, 1, 1)))
        self.assertEqual(len(rows), 7)
        self.assertEqual(rows[0], ("2025-12-26", 1, 1))
        self.assertEqual(rows[-1], ("2026-01-01", 0, 0))
