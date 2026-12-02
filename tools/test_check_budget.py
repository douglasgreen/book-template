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
PART_INTRO = "# Part 1\n\nFive six.\n"  # 4 body words
CHAPTER = "# Chapter 1\n\nSeven eight.\n"  # 4 body words
PART_CONCLUSION = "# Part 1 Conclusion\n\nNine.\n"  # 4 body words
APPENDIX = "# Appendix A\n\nTen eleven.\n"  # 4 body words
GLOSSARY = "# Glossary\n\nTwelve thirteen fourteen.\n"  # 4 body words

OUTLINE = """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Introduction | 4 | 1 | — |
| Part 1 Introduction | 4 | 1 | — |
| Chapter 1 | 4 | 1 | — |
| Part 1 Conclusion | 4 | 1 | — |
| Appendix A | 4 | 1 | — |
| Glossary | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **24** | **7** | — |
"""


class CheckBudgetTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.write("front/00-introduction.md", INTRO)
        self.write("body/01-part/00-part-introduction.md", PART_INTRO)
        self.write("body/01-part/01-chapter-1.md", CHAPTER)
        self.write("body/01-part/02-part-conclusion.md", PART_CONCLUSION)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.write("back/01-glossary.md", GLOSSARY)
        self.write_outline(OUTLINE)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def write_outline(self, text: str) -> None:
        (self.root / "outline.md").write_text(text, encoding="utf-8")

    def codes(self, checker: check_budget.BudgetChecker) -> set[str]:
        return {issue.code for issue in checker.issues}

    def test_matching_budget(self) -> None:
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(24, checker.actual_words)
        self.assertEqual(7, checker.actual_pages)

    def test_preface_row(self) -> None:
        self.write(
            "front/00-preface.md", "# Preface\n\nFifteen sixteen seventeen.\n"
        )
        self.write_outline(
            """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Preface | 4 | 1 | — |
| Introduction | 4 | 1 | — |
| Part 1 Introduction | 4 | 1 | — |
| Chapter 1 | 4 | 1 | — |
| Part 1 Conclusion | 4 | 1 | — |
| Appendix A | 4 | 1 | — |
| Glossary | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **28** | **8** | — |
"""
        )
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(28, checker.actual_words)
        self.assertEqual(8, checker.actual_pages)

    def test_aggregate_chapters(self) -> None:
        self.write_outline(
            """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Introduction | 4 | 1 | — |
| Part 1 Introduction | 4 | 1 | — |
| Chapters | 4 | 1 | Sum of chapter allowances. |
| Part 1 Conclusion | 4 | 1 | — |
| Appendix A | 4 | 1 | — |
| Glossary | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **24** | **7** | — |
"""
        )
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)
        self.assertEqual(24, checker.actual_words)
        self.assertEqual(7, checker.actual_pages)

    def test_aggregate_part_framing_and_back_matter(self) -> None:
        self.write_outline(
            """# Outline

**Measure:** 10 words per text page.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Introduction | 4 | 1 | — |
| Part introductions | 4 | 1 | — |
| Chapter 1 | 4 | 1 | — |
| Part conclusions | 4 | 1 | — |
| Appendix A | 4 | 1 | — |
| Back matter | 4 | 1 | — |
| Front/back matter | — | 1 | Generated. |
| **Total** | **24** | **7** | — |
"""
        )
        checker = check_budget.run(self.root)
        self.assertEqual([], checker.issues)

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
        self.write_outline(
            OUTLINE.replace("| Introduction | 4 |", "| Introduction | 5 |")
        )
        self.assertIn("budget-words", self.codes(check_budget.run(self.root)))

    def test_page_mismatch(self) -> None:
        self.write_outline(
            OUTLINE.replace("| Chapter 1 | 4 | 1 |", "| Chapter 1 | 4 | 2 |")
        )
        self.assertIn("budget-pages", self.codes(check_budget.run(self.root)))

    def test_total_mismatch(self) -> None:
        self.write_outline(
            OUTLINE.replace(
                "| **Total** | **24** | **7** |",
                "| **Total** | **25** | **8** |",
            )
        )
        found = self.codes(check_budget.run(self.root))
        self.assertIn("budget-total-words", found)
        self.assertIn("budget-total-pages", found)

    def test_measure_missing(self) -> None:
        self.write_outline(
            OUTLINE.replace("**Measure:** 10 words per text page.\n\n", "")
        )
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

    def test_file_without_budget_row_warns(self) -> None:
        self.write("back/02-afterword.md", "# Afterword\n\nA close.\n")
        self.assertIn(
            "budget-file-unmapped", self.codes(check_budget.run(self.root))
        )

    def test_page_row_without_file_warns(self) -> None:
        self.write_outline(
            OUTLINE.replace(
                "| Glossary | 4 | 1 | — |",
                "| Glossary | 4 | 1 | — |\n| Appendix C | — | 1 | Missing. |",
            )
        )
        self.assertIn(
            "budget-row-unmapped", self.codes(check_budget.run(self.root))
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
        self.assertEqual(24, report["rows"][-1]["outline_words"])

    def test_strict_exit_code(self) -> None:
        self.write_outline(
            OUTLINE.replace("| Introduction | 4 |", "| Introduction | 5 |")
        )
        with redirect_stdout(io.StringIO()):
            self.assertEqual(0, check_budget.main(["--root", str(self.root)]))
            self.assertEqual(
                1,
                check_budget.main(["--root", str(self.root), "--strict"]),
            )


if __name__ == "__main__":
    unittest.main()
