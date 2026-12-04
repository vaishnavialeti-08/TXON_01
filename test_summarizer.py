import unittest
from ai_summarizer import validate_text


class TestSummarizer(unittest.TestCase):

    def test_empty_text(self):
        valid, message = validate_text("")
        self.assertFalse(valid)

    def test_whitespace(self):
        valid, message = validate_text("   ")
        self.assertFalse(valid)

    def test_short_text(self):
        valid, message = validate_text("Hello Python")
        self.assertFalse(valid)

    def test_valid_text(self):
        text = "Python is a popular programming language used in artificial intelligence."
        valid, message = validate_text(text)
        self.assertTrue(valid)

    def test_long_text(self):
        valid, message = validate_text("Python " * 5000)
        self.assertFalse(valid)


if __name__ == "__main__":
    unittest.main()
