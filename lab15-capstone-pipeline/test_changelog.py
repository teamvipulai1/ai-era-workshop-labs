import json
import unittest

from changelog import generate

with open("commits.json") as f:
    COMMITS = json.load(f)


class Contract(unittest.TestCase):
    def setUp(self):
        self.out = generate(COMMITS)

    def test_breaking_section_present(self):
        self.assertIn("BREAKING CHANGES", self.out)
        self.assertIn("archive endpoint for old tasks", self.out)

    def test_chore_excluded(self):
        # chore/ci commits must not reach user-facing notes
        self.assertNotIn("cache deps", self.out)

    def test_no_invented_entries(self):
        # every bullet subject must come from a real commit
        subjects = [c["subject"] for c in COMMITS]
        for line in self.out.splitlines():
            if line.startswith("- "):
                self.assertTrue(any(s in line for s in subjects),
                                "invented line: " + line)

    def test_features_and_fixes_present(self):
        self.assertIn("Features", self.out)
        self.assertIn("Bug Fixes", self.out)


if __name__ == "__main__":
    unittest.main()
