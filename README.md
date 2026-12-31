# Daily Task Tracker

A local Python 3.9+ command-line planner. Uses only the standard library.

```sh
python tracker.py add "Practice SQL"
python tracker.py list
python tracker.py done 1
python tracker.py reopen 1
python tracker.py add "Review notes" --date 2027-01-02
python tracker.py list --date 2027-01-02
python report.py
```

Use the ID printed by add. Dates default to your computer's local day. The report counts tasks by scheduled date, including today and the previous six days.

Data stays in ~/.daily-tasks.sqlite3. For a separate practice database use `python tracker.py --db demo.sqlite3 list`. The weekly report reads the default database.

Run `python -m unittest -v` from the project root. Tests use isolated databases.
