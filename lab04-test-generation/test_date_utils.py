import unittest
from date_utils import days_between


class HappyPath(unittest.TestCase):
    def test_days_between(self):
        self.assertEqual(days_between("2026-01-01", "2026-01-11"), 10)


if __name__ == "__main__":
    unittest.main()
