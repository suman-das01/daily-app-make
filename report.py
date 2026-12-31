from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
import tasks


def week(db, end):
    for offset in range(6, -1, -1):
        day = (end - timedelta(days=offset)).isoformat()
        rows = tasks.daily(db, day)
        yield day, sum(row[2] for row in rows), len(rows)


if __name__ == "__main__":
    with closing(tasks.connect(Path.home() / ".daily-tasks.sqlite3")) as db:
        for day, done, total in week(db, date.today()):
            print(f"{day}  {done}/{total}" if total else f"{day}  No tasks")
