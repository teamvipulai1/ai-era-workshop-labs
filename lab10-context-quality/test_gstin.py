import unittest
try:
    from gstin import validate_gstin
except ImportError:
    def validate_gstin(x):
        raise NotImplementedError


class T(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(validate_gstin("27AAPFU0939F1ZV"))
    def test_valid_whitespace(self):
        self.assertTrue(validate_gstin("  27AAPFU0939F1ZV  "))
    def test_bad_state(self):
        self.assertFalse(validate_gstin("99AAPFU0939F1ZV"))
    def test_missing_Z(self):
        self.assertFalse(validate_gstin("27AAPFU0939F1XV"))
    def test_too_short(self):
        self.assertFalse(validate_gstin("27AAPFU0939"))
    def test_non_string(self):
        self.assertFalse(validate_gstin(None))
    def test_bad_pan(self):
        self.assertFalse(validate_gstin("2712345U0939F1ZV"))


if __name__ == "__main__":
    unittest.main()
