#!/usr/bin/env python3
"""Compare the checker's body-word count with the outline budget.

The structural checker counts body words; this tool turns that count into a
text-page allowance and compares it with the budget table in ``outline.md``.
The two measures are deliberately separate:

* **Words** are the checker's body words: prose, headings, table cells, table
  captions, and table source/notes lines. Image captions, image alt text,
  footnote definitions, link destinations, and fenced or inline code are
  excluded.
* **Text pages** are a planning unit, not a PDF page count. A line's text pages
  are ``ceil(words / words_per_page)``. The total is the sum of the rounded
  lines, plus any fixed front/back-matter allowance. Images, image captions,
  and notes are outside the measure.

The outline's budget table must have a header containing ``Component``,
``Words``, and ``Text pages``, and the outline must state a measure such as
"500 words per text page". A row maps to a manuscript file when its component
is ``Preface``, ``Introduction``, ``Chapter N``, or ``Appendix X``.
``Front/back matter`` and ``Total`` are handled separately.

The initial planning allowance is produced by ``tools/estimate_book.py``; its
``--markdown`` table uses the aggregate rows this checker accepts. This tool
compares that plan with the draft; it does not re-estimate the book.

Usage:
    python3 tools/check_budget.py
    python3 tools/check_budget.py --strict
    python3 tools/check_budget.py --json

Exit status is 0 when no errors are found (or, with --strict, no warnings),
1 when the budget is inconsistent, and 2 for invalid usage.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_book  # noqa: E402

MEASURE_RE = re.compile(
    r"(\d[\d,]*)\s+words\s+per\s+(?:text\s+)?page", re.IGNORECASE
)
DASHES = {"", "—", "–", "-"}


@dataclass
class BudgetRow:
    component: str
    words_text: str
    pages_text: str
    line: int
    words: int | None = None
    pages: int | None = None
    path: Path | None = None
    actual_words: int | None = None
    actual_pages: int | None = None
    is_total: bool = False
    aggregate: str | None = None


@dataclass
class Budget:
    measure: int | None = None
    measure_line: int = 0
    rows: list[BudgetRow] = field(default_factory=list)


@dataclass
class Issue:
    level: str
    code: str
    path: Path
    line: int
    message: str

    def as_dict(self, root: Path) -> dict:
        try:
            shown = str(self.path.relative_to(root))
        except ValueError:
            shown = str(self.path)
        return {
            "level": self.level,
            "code": self.code,
            "file": shown,
            "line": self.line,
            "message": self.message,
        }


def clean_cell(value: str) -> str:
    value = value.strip()
    value = value.strip("*`")
    return check_book.normalize_text(value)


def parse_number(value: str) -> int | None:
    value = clean_cell(value).replace(",", "")
    if value in DASHES:
        return None
    if re.fullmatch(r"\d+", value):
        return int(value)
    return None


def find_budget(text: str) -> Budget:
    """Find the first Component/Words/Text pages table and the measure."""
    budget = Budget()
    lines = text.splitlines()
    masked = check_book.mask_document(text)
    for i, line in enumerate(lines, start=1):
        match = MEASURE_RE.search(line)
        if match:
            budget.measure = int(match.group(1).replace(",", ""))
            budget.measure_line = i
            break

    for table in check_book.parse_tables(lines, masked):
        header = [
            clean_cell(cell).lower()
            for cell in check_book.split_row(masked[table.start - 1])
        ]
        if not all(
            any(token in cell for cell in header)
            for token in ("component", "words", "text pages")
        ):
            continue
        for line, cells in table.rows:
            if len(cells) < 3:
                continue
            component = clean_cell(cells[0])
            row = BudgetRow(
                component=component,
                words_text=clean_cell(cells[1]),
                pages_text=clean_cell(cells[2]),
                line=line,
                words=parse_number(cells[1]),
                pages=parse_number(cells[2]),
                is_total=component.lower() == "total",
            )
            budget.rows.append(row)
        break
    return budget


def component_path(component: str, root: Path) -> Path | None:
    text = component.strip()
    if text.lower() == "preface":
        return root / "chapters" / "00-preface.md"
    if text.lower() == "introduction":
        return root / "chapters" / "00-introduction.md"
    match = re.fullmatch(r"chapter\s+(\d+)", text, re.IGNORECASE)
    if match:
        number = int(match.group(1))
        matches = sorted(
            (root / "chapters").glob(f"[0-9]*-chapter-{number}.md")
        )
        return matches[0] if matches else None
    match = re.fullmatch(r"appendix\s+([A-Za-z])", text, re.IGNORECASE)
    if match:
        return root / "chapters" / f"appendix-{match.group(1).lower()}.md"
    return None


def aggregate_kind(component: str) -> str | None:
    """Return the aggregate group a component names, if any.

    Only an exact group label is treated as an aggregate. A row such as
    "Part or chapter group" is not the sum of every chapter; it stays
    unmapped and is reported.
    """
    text = clean_cell(component).lower()
    if text in ("chapters", "chapter group", "all chapters"):
        return "chapters"
    if text in ("appendices", "appendix group", "all appendices"):
        return "appendices"
    return None


class BudgetChecker:
    def __init__(self, root: Path):
        self.root = root
        self.issues: list[Issue] = []
        self.budget = Budget()
        self.actual_words = 0
        self.actual_pages = 0

    def add(
        self, level: str, code: str, path: Path, line: int, message: str
    ) -> None:
        self.issues.append(Issue(level, code, path, line, message))

    def run(self) -> None:
        outline = self.root / "outline.md"
        if not outline.exists():
            self.add(
                "warning",
                "budget-outline-missing",
                outline,
                1,
                "outline.md is missing; no budget table to check",
            )
            return
        text = outline.read_text(encoding="utf-8")
        self.budget = find_budget(text)
        if not self.budget.rows:
            self.add(
                "warning",
                "budget-table-missing",
                outline,
                1,
                "no Component/Words/Text pages table found in outline.md",
            )
            return
        if self.budget.measure is None or self.budget.measure <= 0:
            self.add(
                "error",
                "budget-measure-missing",
                outline,
                1,
                "state a positive measure such as '500 words per text page' in outline.md",
            )
            return

        individual_chapters = any(
            re.fullmatch(r"chapter\s+\d+", row.component, re.IGNORECASE)
            for row in self.budget.rows
        )
        individual_appendices = any(
            re.fullmatch(r"appendix\s+[A-Za-z]", row.component, re.IGNORECASE)
            for row in self.budget.rows
        )

        for row in self.budget.rows:
            if row.is_total:
                continue
            row.aggregate = aggregate_kind(row.component)
            row.path = component_path(row.component, self.root)
            if row.aggregate is not None:
                if row.words is None and row.pages is None:
                    continue
                if row.aggregate == "chapters" and individual_chapters:
                    self.add(
                        "warning",
                        "budget-aggregate-duplicate",
                        outline,
                        row.line,
                        "aggregate 'Chapters' row is ignored because individual "
                        "chapter rows are present",
                    )
                    continue
                if row.aggregate == "appendices" and individual_appendices:
                    self.add(
                        "warning",
                        "budget-aggregate-duplicate",
                        outline,
                        row.line,
                        "aggregate 'Appendices' row is ignored because individual "
                        "appendix rows are present",
                    )
                    continue
                pattern = (
                    "[0-9]*-chapter-*.md"
                    if row.aggregate == "chapters"
                    else "appendix-*.md"
                )
                paths = sorted((self.root / "chapters").glob(pattern))
                if not paths:
                    self.add(
                        "warning",
                        "budget-aggregate-empty",
                        outline,
                        row.line,
                        f"aggregate row {row.component!r} found no manuscript files",
                    )
                    continue
                row.actual_words = 0
                row.actual_pages = 0
                for path in paths:
                    doc = check_book.parse_document(path)
                    row.actual_words += doc.words
                    row.actual_pages += math.ceil(
                        doc.words / self.budget.measure
                    )
                self.actual_words += row.actual_words
                self.actual_pages += row.actual_pages
            elif row.path is not None:
                if not row.path.exists():
                    self.add(
                        "warning",
                        "budget-file-missing",
                        row.path,
                        1,
                        f"budget row {row.component!r} points to a missing file",
                    )
                    continue
                doc = check_book.parse_document(row.path)
                row.actual_words = doc.words
                row.actual_pages = math.ceil(doc.words / self.budget.measure)
                self.actual_words += doc.words
                self.actual_pages += row.actual_pages
            elif row.pages is not None:
                # Fixed allowance such as front/back matter.
                row.actual_pages = row.pages
                self.actual_pages += row.pages
            elif row.words:
                self.add(
                    "warning",
                    "budget-row-unmapped",
                    outline,
                    row.line,
                    f"budget row {row.component!r} has words but no manuscript file",
                )

            if row.words is not None and row.actual_words is not None:
                if row.words != row.actual_words:
                    self.add(
                        "warning",
                        "budget-words",
                        outline,
                        row.line,
                        f"{row.component}: outline says {row.words:,} words; "
                        f"checker counts {row.actual_words:,}",
                    )
            if row.pages is not None and row.actual_pages is not None:
                if row.pages != row.actual_pages:
                    self.add(
                        "warning",
                        "budget-pages",
                        outline,
                        row.line,
                        f"{row.component}: outline says {row.pages} text pages; "
                        f"{row.actual_words:,} words at {self.budget.measure} "
                        f"words/page gives {row.actual_pages}",
                    )

        total = next((row for row in self.budget.rows if row.is_total), None)
        if total is not None:
            total.actual_words = self.actual_words
            total.actual_pages = self.actual_pages
            if total.words is not None and total.words != self.actual_words:
                self.add(
                    "warning",
                    "budget-total-words",
                    outline,
                    total.line,
                    f"total says {total.words:,} words; component rows sum to "
                    f"{self.actual_words:,}",
                )
            if total.pages is not None and total.pages != self.actual_pages:
                self.add(
                    "warning",
                    "budget-total-pages",
                    outline,
                    total.line,
                    f"total says {total.pages} text pages; rounded component "
                    f"pages plus fixed allowances sum to {self.actual_pages}",
                )


def run(root: Path) -> BudgetChecker:
    checker = BudgetChecker(root)
    checker.run()
    return checker


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compare checker word counts with the outline budget."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="repository root (default: parent of this script)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat warnings as failures",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit a JSON report",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    checker = run(root)
    errors = [issue for issue in checker.issues if issue.level == "error"]
    warnings = [issue for issue in checker.issues if issue.level == "warning"]
    failed = bool(errors) or (args.strict and bool(warnings))

    if args.json:
        rows = []
        for row in checker.budget.rows:
            rows.append(
                {
                    "component": row.component,
                    "file": (
                        str(row.path.relative_to(root)) if row.path else None
                    ),
                    "outline_words": row.words,
                    "checker_words": row.actual_words,
                    "outline_pages": row.pages,
                    "computed_pages": row.actual_pages,
                    "aggregate": row.aggregate,
                }
            )
        print(
            json.dumps(
                {
                    "ok": not failed,
                    "root": str(root),
                    "measure": checker.budget.measure,
                    "rows": rows,
                    "counts": {
                        "errors": len(errors),
                        "warnings": len(warnings),
                    },
                    "issues": [
                        issue.as_dict(root) for issue in checker.issues
                    ],
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        for issue in checker.issues:
            try:
                shown = issue.path.relative_to(root)
            except ValueError:
                shown = issue.path
            print(
                f"{issue.level.upper()} {shown}:{issue.line}: "
                f"[{issue.code}] {issue.message}"
            )
        if not checker.budget.rows:
            print("0 budget rows; no comparison")
        else:
            print()
            print(
                f"{'Component':<22} {'Check words':>12} {'Outline':>10} "
                f"{'Calc pages':>11} {'Outline':>8}"
            )
            for row in checker.budget.rows:
                words = "—" if row.actual_words is None else f"{row.actual_words:,}"
                pages = "—" if row.actual_pages is None else str(row.actual_pages)
                outline_words = "—" if row.words is None else f"{row.words:,}"
                outline_pages = "—" if row.pages is None else str(row.pages)
                print(
                    f"{row.component[:22]:<22} {words:>12} {outline_words:>10} "
                    f"{pages:>11} {outline_pages:>8}"
                )
            print(
                f"\nMeasure: {checker.budget.measure} words per text page; "
                f"{len(errors)} errors, {len(warnings)} warnings"
            )
        print("check_budget: FAIL" if failed else "check_budget: OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
