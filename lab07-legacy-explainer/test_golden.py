import unittest
from legacy_report import rep

DATA = [
    (1, "alpha", 30000, 6, 2026, "dr"),
    (2, "alpha", 40000, 6, 2026, "dr"),
    (3, "beta", 9000, 6, 2026, "dr"),
    (4, "beta", 2000, 6, 2026, "cr"),
    (5, "gamma", 12000, 6, 2026, "dr"),
    (6, "alpha", 99999, 5, 2026, "dr"),
]


class Golden(unittest.TestCase):
    def test_snapshot(self):
        out = rep(DATA, 6, 2026)
        self.assertEqual(out["total"], 89000)
        self.assertEqual(out["count"], 5)
        self.assertEqual(out["avg"], 17800)
        rows = {r["team"]: r for r in out["rows"]}
        self.assertEqual(rows["alpha"]["band"], "H")
        self.assertEqual(rows["alpha"]["net"], 70000)
        self.assertEqual(rows["beta"]["net"], 7000)
        self.assertEqual(rows["beta"]["band"], "L")
        self.assertEqual(rows["gamma"]["band"], "M")
        self.assertEqual(rows["beta"]["max"], 9000)

    def test_filters_other_months(self):
        out = rep(DATA, 5, 2026)
        self.assertEqual(out["count"], 1)
        self.assertEqual(out["total"], 99999)


if __name__ == "__main__":
    unittest.main()
