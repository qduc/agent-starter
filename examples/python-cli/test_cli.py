import subprocess
import sys
import unittest


class WordsTest(unittest.TestCase):
    def words(self, *args):
        return subprocess.run(
            [sys.executable, "dist/words.pyz", *args],
            capture_output=True, text=True, timeout=10,
        )

    def test_repeated_whitespace(self):
        result = self.words("  two\t words   ")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "2\n")

    def test_no_text_argument(self):
        result = self.words()
        self.assertEqual(result.returncode, 2)
        self.assertIn("text", result.stderr)
        self.assertEqual(result.stdout, "")
