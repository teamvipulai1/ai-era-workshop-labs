"""Task operations. Every mutation validates first, then persists.

Pattern rules (the ones the AI must follow in Demo 1):
- validate inputs at the top, raise ValueError with a clear message
- statuses: open -> done -> archived, never skip backwards
- timestamps are ISO date strings (YYYY-MM-DD)
- every public method returns plain data (dict/list), never internal objects
"""
import datetime

from .store import Store

VALID_STATUSES = ("open", "done", "archived")


class TaskService:
    def __init__(self, store=None):
        self.store = store or Store()

    def add(self, title):
        if not title or not title.strip():
            raise ValueError("title must be a non-empty string")
        tasks = self.store.load()
        task = {
            "id": (max((t["id"] for t in tasks), default=0) + 1),
            "title": title.strip(),
            "status": "open",
            "created": datetime.date.today().isoformat(),
            "completed": None,
        }
        tasks.append(task)
        self.store.save(tasks)
        return task

    def complete(self, task_id):
        tasks = self.store.load()
        for t in tasks:
            if t["id"] == task_id:
                if t["status"] != "open":
                    raise ValueError("only open tasks can be completed")
                t["status"] = "done"
                t["completed"] = datetime.date.today().isoformat()
                self.store.save(tasks)
                return t
        raise ValueError("no task with id %s" % task_id)

    def list(self, status=None):
        tasks = self.store.load()
        if status is None:
            return tasks
        if status not in VALID_STATUSES:
            raise ValueError("status must be one of %s" % (VALID_STATUSES,))
        return [t for t in tasks if t["status"] == status]

    # Ticket #42 lands here: archive_completed(days=30)
