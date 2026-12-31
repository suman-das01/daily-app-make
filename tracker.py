import argparse
from contextlib import closing
from datetime import date
from pathlib import Path
import tasks


def main():
    parser = argparse.ArgumentParser(description="Track daily tasks locally")
    parser.add_argument("--db", default=Path.home() / ".daily-tasks.sqlite3")
    actions = parser.add_subparsers(dest="action", required=True)
    for action in ("add", "list"):
        sub = actions.add_parser(action)
        sub.add_argument("--date", type=date.fromisoformat, default=date.today())
        if action == "add":
            sub.add_argument("title")
    for action in ("done", "reopen"):
        actions.add_parser(action).add_argument("id", type=int)
    args = parser.parse_args()
    with closing(tasks.connect(args.db)) as db:
        try:
            if args.action == "add":
                print("Added #", tasks.add(db, args.title, args.date.isoformat()), sep="")
            elif args.action == "list":
                rows = tasks.daily(db, args.date.isoformat())
                for key, title, done in rows:
                    print(f"[{'x' if done else ' '}] #{key} {title}")
                print(f"{args.date}: {sum(r[2] for r in rows)}/{len(rows)} complete")
            else:
                tasks.set_done(db, args.id, args.action == "done")
                print(f"Updated #{args.id}")
        except ValueError as error:
            parser.error(str(error))


if __name__ == "__main__":
    main()
