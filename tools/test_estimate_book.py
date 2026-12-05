#!/usr/bin/env python3
"""Tests for tools/estimate_book.py.

Run with:
    python3 -m unittest discover -s tools -p 'test_*.py'
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_budget  # noqa: E402
import estimate_book  # noqa: E402


class EstimateBookTest(unittest.TestCase):
    def run_main(self, *args: str) -> tuple[int, str]:
        output = io.StringIO()
        with redirect_stdout(output):
            status = estimate_book.main(list(args))
        return status, output.getvalue()

    def run_json(self, *args: str) -> dict:
        status, output = self.run_main(*args, "--json")
        self.assertEqual(0, status)
        return json.loads(output)

    def assert_usage_error(self, *args: str) -> None:
        with redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                estimate_book.main(list(args))
        self.assertEqual(2, raised.exception.code)

    def test_default_estimate(self) -> None:
        report = self.run_json()
        self.assertEqual(450, report["estimate"]["text_pages"])
        self.assertEqual(220000, report["estimate"]["body_words"])
        self.assertEqual(20, report["assumptions"]["chapter"]["count"])
        self.assertEqual(5, report["assumptions"]["parts"]["count"])
        self.assertEqual(3, len(report["assumptions"]["appendices"]))
        self.assertEqual([14, 22], report["ranges"]["chapter_pages"])
        self.assertEqual([16, 24], report["ranges"]["introduction_pages"])
        self.assertTrue(report["ok"])

    def test_typed_appendices(self) -> None:
        report = self.run_json(
            "--chapters",
            "30",
            "--appendices",
            "documents,chronology,guide",
        )
        self.assertEqual(646, report["estimate"]["text_pages"])
        self.assertEqual(317450, report["estimate"]["body_words"])
        self.assertEqual(52, report["assumptions"]["appendix_total"]["pages"])
        self.assertEqual(25450, report["assumptions"]["appendix_total"]["words"])
        self.assertEqual(8, report["assumptions"]["parts"]["count"])

    def test_target_pages_three_appendices(self) -> None:
        report = self.run_json("--target-pages", "500", "--appendices", "3")
        self.assertEqual(23, report["target"]["chapters"])
        self.assertEqual(6, report["target"]["parts"])
        self.assertEqual(507, report["estimate"]["text_pages"])
        self.assertEqual(22.611, report["target"]["raw_chapters"])

    def test_target_pages_five_appendices(self) -> None:
        report = self.run_json("--target-pages", "500", "--appendices", "5")
        self.assertEqual(21, report["target"]["chapters"])
        self.assertEqual(501, report["estimate"]["text_pages"])

    def test_target_pages_with_preface(self) -> None:
        report = self.run_json(
            "--target-pages",
            "500",
            "--appendices",
            "3",
            "--preface-pages",
            "10",
        )
        self.assertEqual(22, report["target"]["chapters"])
        self.assertEqual(499, report["estimate"]["text_pages"])

    def test_target_pages_typed_appendices(self) -> None:
        report = self.run_json(
            "--target-pages",
            "600",
            "--appendices",
            "documents,chronology,guide",
        )
        self.assertEqual(28, report["target"]["chapters"])
        self.assertEqual(607, report["estimate"]["text_pages"])

    def test_target_pages_with_explicit_parts(self) -> None:
        report = self.run_json(
            "--target-pages",
            "500",
            "--parts",
            "4",
            "--appendices",
            "3",
        )
        self.assertEqual(23, report["target"]["chapters"])
        self.assertEqual(4, report["target"]["parts"])
        self.assertEqual(501, report["estimate"]["text_pages"])

    def test_custom_chapter_pages(self) -> None:
        report = self.run_json(
            "--chapters",
            "10",
            "--chapter-pages",
            "20",
            "--appendices",
            "none",
        )
        self.assertEqual(239, report["estimate"]["text_pages"])
        self.assertEqual(114500, report["estimate"]["body_words"])
        self.assertEqual(10000, report["assumptions"]["chapter"]["words"])
        self.assertEqual(3, report["assumptions"]["parts"]["count"])

    def test_chapter_words(self) -> None:
        report = self.run_json(
            "--chapters",
            "30",
            "--chapter-words",
            "9000",
            "--appendices",
            "none",
        )
        self.assertEqual(594, report["estimate"]["text_pages"])
        self.assertEqual(292000, report["estimate"]["body_words"])
        self.assertEqual(18, report["assumptions"]["chapter"]["pages"])

    def test_appendix_page_override(self) -> None:
        report = self.run_json(
            "--appendices",
            "2",
            "--appendix-pages",
            "10",
        )
        self.assertEqual(425, report["estimate"]["text_pages"])
        self.assertEqual(207500, report["estimate"]["body_words"])
        self.assertEqual(
            [5000, 5000],
            [item["words"] for item in report["assumptions"]["appendices"]],
        )

    def test_explicit_appendix_pages(self) -> None:
        report = self.run_json(
            "--appendices",
            "documents:25,chronology",
            "--appendix-pages",
            "10",
        )
        documents, chronology = report["assumptions"]["appendices"]
        self.assertEqual(25, documents["pages"])
        self.assertEqual(12500, documents["words"])
        self.assertEqual(10, chronology["pages"])
        self.assertEqual(5000, chronology["words"])

    def test_no_appendices(self) -> None:
        report = self.run_json("--appendices", "none")
        self.assertEqual([], report["assumptions"]["appendices"])
        self.assertEqual(405, report["estimate"]["text_pages"])

    def test_preface_pages(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--preface-pages",
            "5",
        )
        self.assertEqual(5, report["assumptions"]["preface"]["pages"])
        self.assertEqual(2500, report["assumptions"]["preface"]["words"])
        self.assertEqual(56, report["estimate"]["text_pages"])
        self.assertEqual(23000, report["estimate"]["body_words"])

    def test_preface_words(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--preface-words",
            "3000",
        )
        self.assertEqual(6, report["assumptions"]["preface"]["pages"])
        self.assertEqual(3000, report["assumptions"]["preface"]["words"])
        self.assertEqual(57, report["estimate"]["text_pages"])
        self.assertEqual(23500, report["estimate"]["body_words"])

    def test_preface_markdown_row(self) -> None:
        status, table = self.run_main(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--preface-pages",
            "5",
            "--markdown",
        )
        self.assertEqual(0, status)
        self.assertIn(
            "| Preface | 2,500 | 5 | Only if specifically requested. |", table
        )

    def test_introduction_words(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--introduction-words",
            "5000",
            "--appendices",
            "none",
        )
        self.assertEqual(5000, report["assumptions"]["introduction"]["words"])
        self.assertEqual(10, report["assumptions"]["introduction"]["pages"])
        self.assertEqual(41, report["estimate"]["text_pages"])

    def test_measure_change(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--words-per-page",
            "400",
        )
        self.assertEqual(8000, report["assumptions"]["introduction"]["words"])
        self.assertEqual(7200, report["assumptions"]["chapter"]["words"])
        self.assertEqual(51, report["estimate"]["text_pages"])
        self.assertEqual([18, 27], report["ranges"]["chapter_pages"])
        self.assertEqual([20, 30], report["ranges"]["introduction_pages"])

    def test_front_matter_zero(self) -> None:
        report = self.run_json("--front-matter-pages", "0")
        self.assertEqual(440, report["estimate"]["text_pages"])

    def test_part_introduction_and_conclusion(self) -> None:
        report = self.run_json(
            "--chapters",
            "8",
            "--parts",
            "2",
            "--part-introduction-pages",
            "3",
            "--part-conclusion-pages",
            "2",
            "--appendices",
            "none",
        )
        self.assertEqual(3, report["assumptions"]["parts"]["introduction"]["pages"])
        self.assertEqual(2, report["assumptions"]["parts"]["conclusion"]["pages"])
        self.assertEqual(6, report["estimate"]["part_introduction_pages"])
        self.assertEqual(4, report["estimate"]["part_conclusion_pages"])

    def test_no_part_framing(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--part-introduction-pages",
            "0",
            "--part-conclusion-pages",
            "0",
        )
        self.assertEqual(0, report["estimate"]["part_introduction_pages"])
        self.assertEqual(0, report["estimate"]["part_conclusion_pages"])
        self.assertEqual(48, report["estimate"]["text_pages"])
        self.assertEqual(19000, report["estimate"]["body_words"])

    def test_back_matter(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--parts",
            "1",
            "--appendices",
            "none",
            "--back-matter",
            "glossary,bibliography",
        )
        self.assertEqual(10, report["assumptions"]["back_matter_total"]["pages"])
        self.assertEqual(5000, report["assumptions"]["back_matter_total"]["words"])
        self.assertEqual(61, report["estimate"]["text_pages"])
        self.assertEqual(25500, report["estimate"]["body_words"])

    def test_back_matter_page_override(self) -> None:
        report = self.run_json(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--back-matter",
            "glossary:8",
        )
        glossary = report["assumptions"]["back_matter"][0]
        self.assertEqual(8, glossary["pages"])
        self.assertEqual(4000, glossary["words"])

    def test_markdown_is_budget_table(self) -> None:
        status, table = self.run_main(
            "--chapters",
            "30",
            "--appendices",
            "documents,chronology,guide",
            "--markdown",
        )
        self.assertEqual(0, status)
        with tempfile.TemporaryDirectory() as tmp:
            outline = Path(tmp) / "outline.md"
            outline.write_text(
                f"# Outline\n\n**Measure:** 500 words per text page.\n\n{table}\n",
                encoding="utf-8",
            )
            budget = check_budget.find_budget(outline.read_text(encoding="utf-8"))
        self.assertEqual(500, budget.measure)
        self.assertEqual(
            [
                "Introduction",
                "Part introductions",
                "Part conclusions",
                "Chapters",
                "Appendices",
                "Front/back matter",
                "Total",
            ],
            [row.component for row in budget.rows],
        )
        self.assertEqual(317450, budget.rows[-1].words)
        self.assertEqual(646, budget.rows[-1].pages)

    def test_markdown_without_appendices(self) -> None:
        status, table = self.run_main(
            "--chapters",
            "1",
            "--appendices",
            "none",
            "--markdown",
        )
        self.assertEqual(0, status)
        self.assertNotIn("Appendices", table)
        self.assertIn("| **Total** |", table)

    def test_json_shape(self) -> None:
        report = self.run_json("--chapters", "30")
        self.assertEqual(
            {
                "ok",
                "measure",
                "assumptions",
                "estimate",
                "ranges",
                "target",
            },
            set(report),
        )
        self.assertIsNone(report["target"])
        self.assertEqual(500, report["measure"])
        self.assertEqual(0, report["assumptions"]["preface"]["pages"])
        self.assertIn("chapter_words", report["ranges"])
        self.assertEqual(18, report["estimate"]["chapter_pages_each"])
        self.assertEqual(540, report["estimate"]["chapter_total_pages"])
        self.assertEqual(16, report["estimate"]["part_introduction_pages"])
        self.assertEqual(8, report["estimate"]["part_conclusion_pages"])
        self.assertEqual(0.971, report["ranges"]["chapter_target_ratio"]["mean"])

    def test_types_menu(self) -> None:
        status, output = self.run_main("--types")
        self.assertEqual(0, status)
        self.assertIn("documents", output)
        self.assertIn("Planning defaults", output)
        self.assertIn("generic", output)
        self.assertIn("Named back matter", output)
        self.assertIn("glossary", output)

    def test_unknown_appendix_type(self) -> None:
        self.assert_usage_error("--appendices", "nope")

    def test_glossary_is_not_an_appendix_type(self) -> None:
        self.assert_usage_error("--appendices", "glossary")

    def test_unknown_back_matter_type(self) -> None:
        self.assert_usage_error("--back-matter", "nope")

    def test_two_works_lists_rejected(self) -> None:
        self.assert_usage_error("--back-matter", "bibliography,references")

    def test_invalid_appendix_pages(self) -> None:
        self.assert_usage_error("--appendices", "documents:many")

    def test_conflicting_chapters_and_target(self) -> None:
        self.assert_usage_error(
            "--chapters",
            "20",
            "--target-pages",
            "500",
        )

    def test_target_too_low(self) -> None:
        self.assert_usage_error(
            "--target-pages",
            "20",
            "--appendices",
            "documents",
        )

    def test_zero_chapters(self) -> None:
        self.assert_usage_error("--chapters", "0")

    def test_chapter_limit(self) -> None:
        self.assert_usage_error("--chapters", "51")

    def test_part_limit(self) -> None:
        self.assert_usage_error("--chapters", "20", "--parts", "13")

    def test_more_parts_than_chapters(self) -> None:
        self.assert_usage_error("--chapters", "2", "--parts", "3")

    def test_appendix_words_and_explicit_pages_conflict(self) -> None:
        self.assert_usage_error(
            "--appendices",
            "documents:25",
            "--appendix-words",
            "5000",
        )

    def test_back_matter_words_and_explicit_pages_conflict(self) -> None:
        self.assert_usage_error(
            "--back-matter",
            "glossary:8",
            "--back-matter-words",
            "5000",
        )


if __name__ == "__main__":
    unittest.main()
