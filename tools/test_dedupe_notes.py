#!/usr/bin/env python3
"""Tests for tools/dedupe-notes.lua.

The filter is a Pandoc Lua filter, so these tests run only when Pandoc is
installed. They are skipped otherwise.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILTER = ROOT / "tools" / "dedupe-notes.lua"
PANDOC = shutil.which("pandoc")

SOURCE = """# Chapter 1

First.[^a] Second.[^b] Repeat A.[^a] Repeat B.[^b]

[^a]: Note A. Used for: first.
[^b]: Note B. Used for: second.

# Chapter 2

Third.[^c] Fourth.[^d] Repeat C.[^c] Repeat D.[^d]

[^c]: Note C. Used for: third.
[^d]: Note D. Used for: fourth.
"""


@unittest.skipUnless(PANDOC, "pandoc is not installed")
class DedupeNotesTest(unittest.TestCase):
    def test_epub_note_links_stay_within_each_chapter(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "book.md"
            epub = root / "book.epub"
            source.write_text(SOURCE, encoding="utf-8")
            subprocess.run(
                [
                    PANDOC,
                    str(source),
                    "--split-level=1",
                    f"--lua-filter={FILTER}",
                    "--output",
                    str(epub),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            with zipfile.ZipFile(epub) as archive:
                chapters = sorted(
                    name
                    for name in archive.namelist()
                    if name.startswith("EPUB/text/ch") and name.endswith(".xhtml")
                )
                self.assertEqual(2, len(chapters))
                for name in chapters:
                    html = archive.read(name).decode("utf-8")
                    self.assertEqual(1, html.count('id="fn1"'))
                    self.assertEqual(1, html.count('id="fn2"'))
                    self.assertEqual(2, html.count('href="#fn1"'))
                    self.assertEqual(2, html.count('href="#fn2"'))
                    self.assertNotIn('href="#fn3"', html)
                    self.assertNotIn('href="#fn4"', html)


if __name__ == "__main__":
    unittest.main()
