import sqlite3
from datetime import date


def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY, day TEXT NOT NULL, title TEXT NOT NULL,
        done INTEGER NOT NULL DEFAULT 0 CHECK(done IN (0, 1)))""")
    return db


def add(db, title, day=None):
    if not title.strip():
        raise ValueError("Task cannot be blank")
    with db:
        return db.execute("INSERT INTO tasks(day,title) VALUES (?,?)",
                          (day or date.today().isoformat(), title.strip())).lastrowid


def daily(db, day):
    return db.execute("SELECT id,title,done FROM tasks WHERE day=? ORDER BY id",
                      (day,)).fetchall()


def set_done(db, task_id, done):
    with db:
        if not db.execute("UPDATE tasks SET done=? WHERE id=?", (int(done), task_id)).rowcount:
            raise ValueError("Unknown task ID")
