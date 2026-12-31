import subprocess
import sys
import tempfile
import unittest


class CliTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            def run(*args):
                return subprocess.check_output(
                    [sys.executable, "tracker.py", "--db", folder + "/demo.sqlite3", *args],
                    text=True)
            run("add", "Practice SQL", "--date", "2026-12-31")
            run("done", "1")
            self.assertIn("1/1 complete", run("list", "--date", "2026-12-31"))
            run("reopen", "1")
            self.assertIn("[ ] #1 Practice SQL", run("list", "--date", "2026-12-31"))
