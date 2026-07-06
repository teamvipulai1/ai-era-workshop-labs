"""Minimal CLI so the demo has something visible to run."""
import sys

from tasktracker.service import TaskService


def main():
    svc = TaskService()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "add":
        task = svc.add(" ".join(sys.argv[2:]))
        print("added #%d %s" % (task["id"], task["title"]))
    elif cmd == "done":
        task = svc.complete(int(sys.argv[2]))
        print("completed #%d" % task["id"])
    elif cmd == "list":
        for t in svc.list():
            print("#%-3d %-8s %s" % (t["id"], t["status"], t["title"]))
    else:
        print("usage: cli.py [add <title> | done <id> | list]")


if __name__ == "__main__":
    main()
