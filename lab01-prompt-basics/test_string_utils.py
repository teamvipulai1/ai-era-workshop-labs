import unittest
from string_utils import slugify


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_punctuation(self):
        self.assertEqual(slugify("AI, for Managers!"), "ai-for-managers")

    def test_collapse(self):
        self.assertEqual(slugify("a  _  b"), "a-b")


if __name__ == "__main__":
    unittest.main()
