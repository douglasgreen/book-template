#!/usr/bin/env python3
"""Tests for tools/check_budget.py.

Run with:
    python3 -m unittest discover -s tools -p 'test_*.py'
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_budget  # noqa: E402

INTRO = "# Introduction\n\nOne two three.\n"  # 4 body words
CHAPTER = "# Chapter 1\n\nFour five.\n"  # 4 body words
OUTLINE = """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Introduction | 4 | 1 | — |
| Chapter 1 | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **8** | **3** | — |
"""


class CheckBudgetTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "chapters").mkdir()
        (self.root / "chapters" / "00-introduction.md").write_text(
            INTRO, encoding="utf-8"
        )
        (self.root / "chapters" / "01-chapter-1.md").write_text(
            CHAPTER, encoding="utf-8"
        )
        self.write_outline(OUTLINE)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_outline(self, text: str) -> None:
        (self.root / "outline.md").write_text(text, encoding="utf-8")

    def codes(self, checker: check_budget.BudgetChecker) -> set[str]:
        return {issue.code for issue in checker.issues}

    def test_matching_budget(self) -> None:
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(8, checker.actual_words)
        self.assertEqual(3, checker.actual_pages)

    def test_preface_row(self) -> None:
        (self.root / "chapters" / "00-preface.md").write_text(
            "# Preface\n\nOne two three.\n", encoding="utf-8"
        )
        self.write_outline(
            """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Preface | 4 | 1 | — |
| Introduction | 4 | 1 | — |
| Chapter 1 | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **12** | **4** | — |
"""
        )
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(12, checker.actual_words)
        self.assertEqual(4, checker.actual_pages)

    def test_aggregate_chapters(self) -> None:
        (self.root / "chapters" / "02-chapter-2.md").write_text(
            "# Chapter 2\n\nSix seven.\n", encoding="utf-8"
        )
        self.write_outline(
            """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Chapters | 8 | 2 | Sum of chapter allowances. |
| **Total** | **8** | **2** | — |
"""
        )
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(8, checker.actual_words)
        self.assertEqual(2, checker.actual_pages)

    def test_aggregate_with_individual_rows_warns(self) -> None:
        self.write_outline(
            OUTLINE.replace(
                "| Chapter 1 | 4 | 1 | — |",
                "| Chapter 1 | 4 | 1 | — |\n| Chapters | 4 | 1 | Duplicate. |",
            )
        )
        self.assertIn(
            "budget-aggregate-duplicate",
            self.codes(check_budget.run(self.root)),
        )

    def test_word_mismatch(self) -> None:
        self.write_outline(OUTLINE.replace("| Introduction | 4 |", "| Introduction | 5 |"))
        self.assertIn("budget-words", self.codes(check_budget.run(self.root)))

    def test_page_mismatch(self) -> None:
        self.write_outline(OUTLINE.replace("| Chapter 1 | 4 | 1 |", "| Chapter 1 | 4 | 2 |"))
        self.assertIn("budget-pages", self.codes(check_budget.run(self.root)))

    def test_total_mismatch(self) -> None:
        self.write_outline(
            OUTLINE.replace("| **Total** | **8** | **3** |", "| **Total** | **9** | **4** |")
        )
        found = self.codes(check_budget.run(self.root))
        self.assertIn("budget-total-words", found)
        self.assertIn("budget-total-pages", found)

    def test_measure_missing(self) -> None:
        self.write_outline(OUTLINE.replace("**Measure:** 10 words per text page.\n\n", ""))
        self.assertIn(
            "budget-measure-missing", self.codes(check_budget.run(self.root))
        )

    def test_measure_zero(self) -> None:
        self.write_outline(
            OUTLINE.replace("10 words per text page", "0 words per text page")
        )
        self.assertIn(
            "budget-measure-missing", self.codes(check_budget.run(self.root))
        )

    def test_table_missing(self) -> None:
        self.write_outline("# Outline\n\nNo budget yet.\n")
        self.assertIn(
            "budget-table-missing", self.codes(check_budget.run(self.root))
        )

    def test_json_report(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            status = check_budget.main(
                ["--root", str(self.root), "--json"]
            )
        report = json.loads(output.getvalue())
        self.assertEqual(0, status)
        self.assertTrue(report["ok"])
        self.assertEqual(10, report["measure"])
        self.assertEqual(8, report["rows"][-1]["outline_words"])

    def test_strict_exit_code(self) -> None:
        self.write_outline(OUTLINE.replace("| Introduction | 4 |", "| Introduction | 5 |"))
        with redirect_stdout(io.StringIO()):
            self.assertEqual(0, check_budget.main(["--root", str(self.root)]))
            self.assertEqual(
                1,
                check_budget.main(["--root", str(self.root), "--strict"]),
            )


if __name__ == "__main__":
    unittest.main()
