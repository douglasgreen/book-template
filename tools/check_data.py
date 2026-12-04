#!/usr/bin/env python3
"""Check data records and their printed manuscript tables.

The structural checker (``check_book.py``) checks Markdown. This checker
checks the CSV records in one book's ``data/`` directory, compares each ledger
table with the manuscript table that prints it, and checks that the book's
``status.md`` links every data record. It is a Stage 5/8 gate, not a substitute
for opening the source and verifying a value.

The root is one book directory (bookNN/) or a series root with exactly one
bookNN/ directory. Use ``--root bookNN`` when the series has more than one.

Usage:
    python3 tools/check_data.py
    python3 tools/check_data.py --root book02
    python3 tools/check_data.py --strict
    python3 tools/check_data.py --root .
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_book  # noqa: E402


LEDGER_FIELDS = [
    "table_id",
    "display",
    "title",
    "panel",
    "row_id",
    "row_label",
    "period",
    "universe",
    "source_keys",
    "status",
    "blocker",
    "note",
]

CELL_FIELDS = [
    "table_id",
    "panel",
    "row_id",
    "row_label",
    "column_id",
    "column_label",
    "value",
    "display_value",
    "unit",
    "observation_year",
    "universe",
    "source_key",
    "locator",
    "transformation",
    "status",
    "note",
]

STATUSES = {
    "not_started",
    "unverified",
    "verified",
    "n_a",
    "not_applicable",
    "reserve",
}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        rows: list[dict[str, str]] = []
        for row in reader:
            row["_line"] = str(reader.line_num)
            rows.append(row)
    return fields, rows


def known_status(value: str) -> bool:
    return value in STATUSES or value.startswith("pending_")


def is_data_record(directory: Path) -> bool:
    return any(
        (directory / name).exists()
        for name in ("contract.md", "ledger.csv")
    ) or bool(list(directory.glob("table-*.csv")))


def manuscript_for(root: Path, owner: str) -> Path | None:
    """Find the manuscript file that owns a data record.

    The owner directory keeps the stable names used by the data system:
    ``appendix-b``, ``ch12``, ``glossary``, and so on. The manuscript file
    itself lives under front/, body/, or back/ with a two-digit prefix.
    """
    for pattern in (
        f"front/*-{owner}.md",
        f"body/*/*-{owner}.md",
        f"back/*-{owner}.md",
    ):
        matches = sorted(root.glob(pattern))
        if matches:
            return matches[0]
    appendix = re.fullmatch(r"app(?:endix)?-([a-z])", owner)
    if appendix:
        matches = sorted(root.glob(f"back/*-appendix-{appendix.group(1)}.md"))
        if matches:
            return matches[0]
    chapter = re.fullmatch(r"ch(\d+)", owner)
    if chapter:
        number = int(chapter.group(1))
        matches = sorted(root.glob(f"body/*/*-chapter-{number}.md"))
        if matches:
            return matches[0]
    return None


def caption_number(doc: check_book.Doc, table: check_book.Table) -> int | None:
    index = table.end
    limit = min(len(doc.lines), table.end + 12)
    while index < limit:
        line = doc.lines[index].strip()
        if not line:
            index += 1
            continue
        if re.match(r"^\*\*Caption\.\*\*", line):
            match = re.search(r"\bTable\s+(\d+)\b", line)
            return int(match.group(1)) if match else None
        if re.match(r"^\*\*(?:Source|Notes?)\.\*\*", line, re.IGNORECASE):
            index += 1
            while index < limit and doc.lines[index].strip():
                index += 1
            continue
        break
    return None


def clean_label(value: str) -> str:
    value = value.strip()
    value = value.strip("*`")
    return check_book.normalize_text(value)


class DataChecker:
    def __init__(self, root: Path):
        self.root = root
        self.issues: list[check_book.Issue] = []
        self.files = 0

    def add(
        self, level: str, code: str, path: Path, line: int, message: str
    ) -> None:
        self.issues.append(check_book.Issue(level, code, path, line, message))

    def run(self) -> None:
        data = self.root / "data"
        if not data.is_dir():
            return
        for owner in sorted(path for path in data.iterdir() if path.is_dir()):
            ledger = owner / "ledger.csv"
            cells = sorted(owner.glob("table-*.csv"))
            if not ledger.exists() and not cells:
                continue
            self.check_owner(owner, ledger, cells)
        self.check_status_links(data)

    def check_status_links(self, data: Path) -> None:
        status = self.root / "status.md"
        if not status.exists():
            return
        text = status.read_text(encoding="utf-8")
        links = {
            check_book.unquote(target.partition("#")[0])
            for _, target in check_book.local_links(text)
        }
        for directory in sorted(
            path for path in data.iterdir() if path.is_dir()
        ):
            if not is_data_record(directory):
                continue
            prefix = f"data/{directory.name}/"
            if not any(link.startswith(prefix) for link in links):
                self.add(
                    "warning",
                    "data-status-missing",
                    directory,
                    1,
                    f"data record {directory.name!r} is not listed in status.md",
                )

    def check_owner(
        self, owner: Path, ledger: Path, cells: list[Path]
    ) -> None:
        for name in ("README.md", "contract.md", "checks.md", "exceptions.md"):
            if not (owner / name).exists():
                self.add(
                    "warning",
                    "data-file-missing",
                    owner / name,
                    1,
                    "data record is missing a required file",
                )
        if not ledger.exists():
            self.add(
                "error", "data-ledger-missing", ledger, 1, "ledger.csv is missing"
            )
            return
        if not cells:
            self.add(
                "error",
                "data-cells-missing",
                owner,
                1,
                "no table-NN.csv cell file exists",
            )
            return

        self.files += 1
        ledger_header, ledger_rows = read_csv(ledger)
        self.check_header(ledger, ledger_header, LEDGER_FIELDS)
        if not ledger_rows:
            self.add("error", "data-ledger-empty", ledger, 1, "ledger has no rows")
            return

        ledger_by_table: dict[str, list[dict[str, str]]] = defaultdict(list)
        ledger_ids: dict[str, set[str]] = defaultdict(set)
        for row in ledger_rows:
            table_id = row.get("table_id", "").strip()
            row_id = row.get("row_id", "").strip()
            if not table_id:
                self.add(
                    "error",
                    "data-table-id",
                    ledger,
                    int(row["_line"]),
                    "table_id is empty",
                )
            if not row_id:
                self.add(
                    "error",
                    "data-row-id",
                    ledger,
                    int(row["_line"]),
                    "row_id is empty",
                )
            elif row_id in ledger_ids[table_id]:
                self.add(
                    "error",
                    "data-row-duplicate",
                    ledger,
                    int(row["_line"]),
                    f"duplicate row_id {row_id!r} in {table_id}",
                )
            ledger_ids[table_id].add(row_id)
            status = row.get("status", "").strip()
            if not known_status(status):
                self.add(
                    "error",
                    "data-status",
                    ledger,
                    int(row["_line"]),
                    f"unknown ledger status {status!r}",
                )
            panel = row.get("panel", "").strip()
            if not panel:
                self.add(
                    "warning",
                    "data-panel-empty",
                    ledger,
                    int(row["_line"]),
                    "panel is blank; use — when the table has no panels",
                )
            for field in ("period", "universe", "source_keys"):
                if not row.get(field, "").strip():
                    self.add(
                        "error",
                        f"data-{field.replace('_', '-')}",
                        ledger,
                        int(row["_line"]),
                        f"{field} is empty",
                    )
            ledger_by_table[table_id].append(row)

        cell_by_table: dict[str, list[dict[str, str]]] = defaultdict(list)
        seen_cells: set[tuple[str, str, str]] = set()
        for path in cells:
            header, rows = read_csv(path)
            self.check_header(path, header, CELL_FIELDS)
            for row in rows:
                table_id = row.get("table_id", "").strip()
                row_id = row.get("row_id", "").strip()
                column_id = row.get("column_id", "").strip()
                line = int(row["_line"])
                if not table_id or not row_id or not column_id:
                    self.add(
                        "error",
                        "data-cell-key",
                        path,
                        line,
                        "table_id, row_id, and column_id must be non-empty",
                    )
                    continue
                key = (table_id, row_id, column_id)
                if key in seen_cells:
                    self.add(
                        "error",
                        "data-cell-duplicate",
                        path,
                        line,
                        f"duplicate cell {table_id}/{row_id}/{column_id}",
                    )
                seen_cells.add(key)
                if not row.get("value", "").strip():
                    self.add(
                        "error",
                        "data-cell-value",
                        path,
                        line,
                        "value is empty; use n.a. or — deliberately",
                    )
                status = row.get("status", "").strip()
                if not known_status(status):
                    self.add(
                        "error",
                        "data-status",
                        path,
                        line,
                        f"unknown cell status {status!r}",
                    )
                if row_id not in ledger_ids[table_id]:
                    self.add(
                        "error",
                        "data-cell-row",
                        path,
                        line,
                        f"row_id {row_id!r} is not in the ledger for {table_id}",
                    )
                cell_by_table[table_id].append(row)

        for table_id, rows in ledger_by_table.items():
            columns = {
                cell.get("column_id", "").strip()
                for cell in cell_by_table.get(table_id, [])
                if cell.get("column_id", "").strip()
            }
            if not columns:
                self.add(
                    "error",
                    "data-row-cells",
                    ledger,
                    int(rows[0]["_line"]),
                    f"table {table_id!r} has no cell records",
                )
                continue
            for row in rows:
                if row.get("status", "").strip() == "reserve":
                    continue
                row_id = row.get("row_id", "").strip()
                present = {
                    cell.get("column_id", "").strip()
                    for cell in cell_by_table.get(table_id, [])
                    if cell.get("row_id", "").strip() == row_id
                }
                missing = sorted(columns - present)
                if missing:
                    self.add(
                        "error",
                        "data-row-cells",
                        ledger,
                        int(row["_line"]),
                        f"printed row {row_id!r} is missing cell(s): "
                        f"{', '.join(missing)}",
                    )

        manuscript = manuscript_for(self.root, owner.name)
        if manuscript is None:
            if re.match(r"^(?:app(?:endix)?-[a-z]|ch\d+)$", owner.name):
                self.add(
                    "warning",
                    "data-manuscript-missing",
                    owner,
                    1,
                    "no chapter or appendix file matches this data owner",
                )
            return
        self.check_manuscript(manuscript, ledger_by_table, cell_by_table)

    def check_header(
        self, path: Path, header: list[str], expected: list[str]
    ) -> None:
        missing = [field for field in expected if field not in header]
        if missing:
            self.add(
                "error",
                "data-header",
                path,
                1,
                f"missing header field(s): {', '.join(missing)}",
            )

    def check_manuscript(
        self,
        manuscript: Path,
        ledger_by_table: dict[str, list[dict[str, str]]],
        cell_by_table: dict[str, list[dict[str, str]]],
    ) -> None:
        doc = check_book.parse_document(manuscript)
        for table_id, ledger_rows in sorted(ledger_by_table.items()):
            display = ledger_rows[0].get("display", "")
            match = re.search(r"\bTable\s+(\d+)\b", display)
            if not match:
                self.add(
                    "warning",
                    "data-display",
                    manuscript,
                    1,
                    f"cannot find a Table number in display {display!r}",
                )
                continue
            number = int(match.group(1))
            table = next(
                (
                    candidate
                    for candidate in doc.tables
                    if caption_number(doc, candidate) == number
                ),
                None,
            )
            if table is None:
                self.add(
                    "warning",
                    "data-table-missing",
                    manuscript,
                    1,
                    f"no captioned Table {number} matches {table_id}",
                )
                continue
            printed_rows = [
                row
                for row in ledger_rows
                if row.get("status", "").strip() != "reserve"
            ]
            if len(printed_rows) != len(table.rows):
                self.add(
                    "error",
                    "data-row-count",
                    manuscript,
                    table.start,
                    f"ledger has {len(printed_rows)} printed rows; "
                    f"manuscript Table {number} has {len(table.rows)}",
                )
            column_ids = {
                cell.get("column_id", "").strip()
                for cell in cell_by_table.get(table_id, [])
                if cell.get("column_id", "").strip()
            }
            if column_ids and len(column_ids) != table.columns:
                self.add(
                    "error",
                    "data-column-count",
                    manuscript,
                    table.start,
                    f"cell file has {len(column_ids)} columns; "
                    f"manuscript Table {number} has {table.columns}",
                )
            manuscript_labels = [
                clean_label(check_book.split_row(doc.masked[line - 1])[0])
                for line, _ in table.rows
            ]
            ledger_labels = [
                clean_label(row.get("row_label", "")) for row in printed_rows
            ]
            if manuscript_labels != ledger_labels:
                self.add(
                    "error",
                    "data-row-label",
                    manuscript,
                    table.start,
                    f"ledger row labels {ledger_labels!r} do not match "
                    f"manuscript labels {manuscript_labels!r}",
                )


def run(root: Path) -> DataChecker:
    checker = DataChecker(root)
    checker.run()
    return checker


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check data records and their printed manuscript tables."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help=(
            "book directory or series root (default: parent of this script; "
            "a series root with one bookNN/ selects that book)"
        ),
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
    try:
        root = check_book.resolve_book_root(root)
    except ValueError as error:
        parser.error(str(error))
    checker = run(root)
    errors = [issue for issue in checker.issues if issue.level == "error"]
    warnings = [issue for issue in checker.issues if issue.level == "warning"]
    failed = bool(errors) or (args.strict and bool(warnings))
    if args.json:
        print(
            json.dumps(
                {
                    "ok": not failed,
                    "root": str(root),
                    "files": checker.files,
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
        print(
            f"{checker.files} dataset{'s' if checker.files != 1 else ''}; "
            f"{len(errors)} errors, {len(warnings)} warnings"
        )
        print("check_data: FAIL" if failed else "check_data: OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
