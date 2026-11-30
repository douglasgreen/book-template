#!/usr/bin/env python3
"""Tests for tools/check_data.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_data  # noqa: E402


CHAPTER = """# Appendix B — Test

| Unit | File |
|---|---|
| **Introduction** | `front/00-introduction.md` |

**Caption.** Table 1. Test table.
"""

LEDGER = """table_id,display,title,panel,row_id,row_label,period,universe,source_keys,status,blocker,note
app-b-table-01,"App. B, Table 1",Test,—,r1,Introduction,2026,test,src,verified,,
"""

CELLS = """table_id,panel,row_id,row_label,column_id,column_label,value,display_value,unit,observation_year,universe,source_key,locator,transformation,status,note
app-b-table-01,—,r1,Introduction,unit,Unit,Introduction,Introduction,label,2026,test,src,loc,none,verified,
app-b-table-01,—,r1,Introduction,file,File,front/00-introduction.md,front/00-introduction.md,pattern,2026,test,src,loc,none,verified,
"""


class CheckDataTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "back").mkdir()
        self.owner = self.root / "data" / "appendix-b"
        self.owner.mkdir(parents=True)
        (self.root / "back" / "01-appendix-b.md").write_text(
            CHAPTER, encoding="utf-8"
        )
        for name in ("README.md", "contract.md", "checks.md", "exceptions.md"):
            (self.owner / name).write_text("# Record\n", encoding="utf-8")
        (self.owner / "ledger.csv").write_text(LEDGER, encoding="utf-8")
        (self.owner / "table-01.csv").write_text(CELLS, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def codes(self) -> set[str]:
        return {issue.code for issue in check_data.run(self.root).issues}

    def test_valid_dataset(self) -> None:
        self.assertEqual(set(), self.codes())

    def test_row_without_cells(self) -> None:
        (self.owner / "ledger.csv").write_text(
            LEDGER
            + 'app-b-table-01,"App. B, Table 1",Test,—,r2,Chapter,2026,test,src,verified,,\n',
            encoding="utf-8",
        )
        self.assertIn("data-row-cells", self.codes())

    def test_column_count_mismatch(self) -> None:
        (self.owner / "table-01.csv").write_text(
            CELLS.splitlines()[0] + "\n" + "\n".join(CELLS.splitlines()[1:2]),
            encoding="utf-8",
        )
        self.assertIn("data-column-count", self.codes())

    def test_blank_panel_warns(self) -> None:
        (self.owner / "ledger.csv").write_text(
            LEDGER.replace(",—,", ",,"), encoding="utf-8"
        )
        self.assertIn("data-panel-empty", self.codes())


if __name__ == "__main__":
    unittest.main()
