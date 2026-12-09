"""Tests for the Late Again one-line excuse entry."""

import unittest
from pathlib import Path

from main import MAX_CHARS, load_excuse

HERE = Path(__file__).parent


class TestExcuse(unittest.TestCase):
    def test_entry_is_single_line_within_limit(self):
        line = load_excuse(HERE / "entry.txt")
        self.assertTrue(line)
        self.assertNotIn("\n", line)
        self.assertLessEqual(len(line), MAX_CHARS)

    def test_entry_matches_file_contents(self):
        raw = (HERE / "entry.txt").read_text(encoding="utf-8").rstrip("\n")
        self.assertEqual(load_excuse(HERE / "entry.txt"), raw)

    def test_rejects_too_long_line(self):
        bad = HERE / "too-long.txt"
        bad.write_text("x" * (MAX_CHARS + 1) + "\n", encoding="utf-8")
        try:
            with self.assertRaises(ValueError):
                load_excuse(bad)
        finally:
            bad.unlink()

    def test_rejects_multiple_lines(self):
        bad = HERE / "two-lines.txt"
        bad.write_text("first line\nsecond line\n", encoding="utf-8")
        try:
            with self.assertRaises(ValueError):
                load_excuse(bad)
        finally:
            bad.unlink()


if __name__ == "__main__":
    unittest.main()
