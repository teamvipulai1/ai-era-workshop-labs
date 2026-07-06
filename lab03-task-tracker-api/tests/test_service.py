import os
import tempfile
import unittest

from tasktracker.service import TaskService
from tasktracker.store import Store


class ServiceTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        os.unlink(self.path)
        self.svc = TaskService(Store(self.path))

    def tearDown(self):
        if os.path.exists(self.path):
            os.unlink(self.path)

    def test_add_and_list(self):
        self.svc.add("write baseline report")
        self.assertEqual(len(self.svc.list("open")), 1)

    def test_add_rejects_empty(self):
        with self.assertRaises(ValueError):
            self.svc.add("   ")

    def test_complete(self):
        t = self.svc.add("x")
        done = self.svc.complete(t["id"])
        self.assertEqual(done["status"], "done")
        self.assertIsNotNone(done["completed"])

    def test_complete_twice_rejected(self):
        t = self.svc.add("x")
        self.svc.complete(t["id"])
        with self.assertRaises(ValueError):
            self.svc.complete(t["id"])

    def test_list_validates_status(self):
        with self.assertRaises(ValueError):
            self.svc.list("finished")


if __name__ == "__main__":
    unittest.main()
