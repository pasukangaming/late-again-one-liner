"""Tests for the Late Again one-line excuse entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

from main import LIMIT, output_dir, publish, read_excuse

HERE = Path(__file__).parent
EXPECTED = (
    "My alarm clock went on strike this morning, so I stayed in bed "
    "out of respect for the picket line."
)


class TestExcuse(unittest.TestCase):
    def test_entry_is_single_line_within_limit(self):
        line = read_excuse(HERE / "entry.txt")
        self.assertTrue(line)
        self.assertNotIn("\n", line)
        self.assertLessEqual(len(line), LIMIT)

    def test_entry_matches_file_contents(self):
        raw = (HERE / "entry.txt").read_text(encoding="utf-8").strip("\r\n")
        self.assertEqual(read_excuse(HERE / "entry.txt"), raw)
        self.assertEqual(read_excuse(HERE / "entry.txt"), EXPECTED)

    def test_rejects_too_long_line(self):
        bad = HERE / "too-long.txt"
        bad.write_text("x" * (LIMIT + 1) + "\n", encoding="utf-8")
        try:
            with self.assertRaises(ValueError):
                read_excuse(bad)
        finally:
            bad.unlink()

    def test_rejects_multiple_lines(self):
        bad = HERE / "two-lines.txt"
        bad.write_text("first line\nsecond line\n", encoding="utf-8")
        try:
            with self.assertRaises(ValueError):
                read_excuse(bad)
        finally:
            bad.unlink()

    def test_publish_writes_entry_into_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = publish(EXPECTED, Path(tmp))
            self.assertEqual(target, Path(tmp) / "entry.txt")
            self.assertEqual(
                target.read_text(encoding="utf-8").strip("\r\n"), EXPECTED
            )

    def test_program_writes_entry_txt_to_makefun_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "grader-output"
            self.assertFalse(out.exists())
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out))
            result = subprocess.run(
                [sys.executable, str(HERE / "main.py")],
                capture_output=True,
                text=True,
                env=env,
                cwd=str(HERE),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip("\r\n"), EXPECTED)
            delivered = out / "entry.txt"
            self.assertTrue(delivered.is_file())
            self.assertEqual(
                delivered.read_text(encoding="utf-8").strip("\r\n"), EXPECTED
            )

    def test_output_dir_defaults_to_slash_output(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(output_dir(), Path("/output"))


if __name__ == "__main__":
    unittest.main()
