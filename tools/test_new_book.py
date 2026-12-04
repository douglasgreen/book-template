#!/usr/bin/env python3
"""Tests for tools/new_book.py.

Run with:
    python3 -m unittest discover -s tools -p 'test_*.py'
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_book  # noqa: E402
import check_budget  # noqa: E402
import check_data  # noqa: E402
import new_book  # noqa: E402


class NewBookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        docs = self.root / "docs"
        (docs / "genres").mkdir(parents=True)
        (docs / "writing-process.md").write_text(
            "# Writing Process\n\n## 13. Status Vocabulary\n",
            encoding="utf-8",
        )
        (docs / "genres" / "README.md").write_text(
            "# Genres\n", encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_scaffold_passes_checks(self) -> None:
        book = new_book.create_book(
            self.root / "book02",
            title="The Second Book",
            author="A. Writer",
        )
        checker = check_book.run(None, book)
        self.assertEqual([], checker.issues)
        self.assertEqual([], check_budget.run(book).issues)
        self.assertEqual([], check_data.run(book).issues)

    def test_invalid_directory_name(self) -> None:
        with self.assertRaises(ValueError):
            new_book.create_book(self.root / "book2")

    def test_existing_directory_is_not_overwritten(self) -> None:
        book = self.root / "book02"
        book.mkdir()
        (book / "keep.md").write_text("keep", encoding="utf-8")
        with self.assertRaises(ValueError):
            new_book.create_book(book)
        self.assertTrue((book / "keep.md").exists())


if __name__ == "__main__":
    unittest.main()
