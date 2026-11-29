#!/usr/bin/env python3
"""Tests for tools/check_book.py.

Run with:
    python3 -m unittest discover -s tools -p 'test_*.py'
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_book  # noqa: E402


CLEAN = """# Introduction — Test

A claim.[^intro-one]

Table 1 compares the positions.

| Position | Claim |
|---|---|
| **A** | B |

**Caption.** Table 1. Test table.

[^intro-one]: Author, *Title* (2020), 1. [Consulted text](https://example.org). Accessed October 29, 2026. Used for: the claim.
"""

CHAPTER = """# Chapter 1 — Test

A claim.[^ch01-one]

[^ch01-one]: A note. Used for: the claim.
"""

APPENDIX = """# Appendix A — Test

A short reference unit.
"""

OUTLINE = """# Outline

[Introduction](chapters/00-introduction.md)

[Chapter 1](chapters/01-chapter-1.md)

[Appendix A](chapters/appendix-a.md)
"""

STATUS = """# Status

| File | Status |
|---|---|
| [`chapters/00-introduction.md`](chapters/00-introduction.md) | seeded |
| [`chapters/01-chapter-1.md`](chapters/01-chapter-1.md) | seeded |
| [`chapters/appendix-a.md`](chapters/appendix-a.md) | seeded |
"""


class CheckBookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "chapters").mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        path = self.root / "chapters" / name
        path.write_text(text, encoding="utf-8")
        return path

    def write_outline(self, text: str = OUTLINE) -> Path:
        path = self.root / "outline.md"
        path.write_text(text, encoding="utf-8")
        return path

    def write_status(self, text: str = STATUS) -> Path:
        path = self.root / "status.md"
        path.write_text(text, encoding="utf-8")
        return path

    def write_root(self, name: str, text: str = "") -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def seed_manifest(self) -> None:
        self.write("00-introduction.md", CLEAN)
        self.write("01-chapter-1.md", CHAPTER)
        self.write("appendix-a.md", APPENDIX)
        self.write_outline()
        self.write_status()

    def check(self, *paths: Path) -> check_book.Checker:
        return check_book.run(list(paths), self.root)

    def check_manifest(self) -> check_book.Checker:
        return check_book.run(None, self.root)

    def codes(self, checker: check_book.Checker) -> set[str]:
        return {issue.code for issue in checker.issues}

    def test_clean_document(self) -> None:
        path = self.write("00-introduction.md", CLEAN)
        checker = self.check(path)
        self.assertEqual([], checker.issues)
        self.assertEqual(1, checker.stats.notes)
        self.assertEqual(1, checker.stats.tables)

    def test_missing_definition(self) -> None:
        path = self.write(
            "00-introduction.md", "# Introduction — Test\n\nA claim.[^intro-gone]\n"
        )
        self.assertIn("note-missing-definition", self.codes(self.check(path)))

    def test_duplicate_definition_across_files(self) -> None:
        text = "# Chapter — Test\n\nA claim.[^dup]\n\n[^dup]: A note. Used for: the claim.\n"
        first = self.write("a.md", text)
        second = self.write("b.md", text)
        self.assertIn(
            "note-duplicate-definition", self.codes(self.check(first, second))
        )

    def test_unused_definition(self) -> None:
        path = self.write(
            "00-introduction.md",
            "# Introduction — Test\n\n[^intro-unused]: A note. Used for: nothing.\n",
        )
        self.assertIn("note-unused-definition", self.codes(self.check(path)))

    def test_ragged_table(self) -> None:
        path = self.write(
            "00-introduction.md",
            "# Introduction — Test\n\n| A | B |\n|---|---|\n| 1 |\n",
        )
        self.assertIn("table-ragged", self.codes(self.check(path)))

    def test_table_reference_and_bold(self) -> None:
        text = """# Introduction — Test

| Position | Claim |
|---|---|
| A | B |

**Caption.** Table 1. Test table.
"""
        path = self.write("00-introduction.md", text)
        found = self.codes(self.check(path))
        self.assertIn("table-reference", found)
        self.assertIn("table-leading-cell", found)

    def test_typography(self) -> None:
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\nHe said "hello" in 1861-65.\n',
        )
        found = self.codes(self.check(path))
        self.assertIn("straight-double-quote", found)
        self.assertIn("hyphen-range", found)

    def test_html_attribute_quotes_are_not_typography_errors(self) -> None:
        path = self.write(
            "00-introduction.md",
            """# Introduction — Test

<figure>
  <img src="../images/maps/map-05.png"
       alt="Map of the Ohio Valley." />
  <figcaption>A map.</figcaption>
</figure>
""",
        )
        self.assertNotIn("straight-double-quote", self.codes(self.check(path)))
        self.assertNotIn("hard-break", self.codes(self.check(path)))

    def test_html_tag_does_not_mask_prose_quotes(self) -> None:
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\n<em>He said "hello".</em>\n',
        )
        self.assertIn("straight-double-quote", self.codes(self.check(path)))

    def test_markdown_hard_break_still_warns(self) -> None:
        path = self.write(
            "00-introduction.md",
            "# Introduction — Test\n\nA line with a hard break.  \nNext line.\n",
        )
        self.assertIn("hard-break", self.codes(self.check(path)))

    def test_short_year_range(self) -> None:
        path = self.write(
            "00-introduction.md",
            "# Introduction — Test\n\nThe period 2026-3 is a range.\n",
        )
        self.assertIn("hyphen-range", self.codes(self.check(path)))

    def test_word_count_excludes_image_caption_and_notes(self) -> None:
        path = self.write(
            "00-introduction.md",
            """# Introduction — Test

A sentence.

<figure>
  <img src="../images/maps/map-05.png" alt="Alt words are excluded.">
  <figcaption>Caption words are excluded.</figcaption>
</figure>

[^intro-note]: Note words are excluded.
""",
        )
        doc = check_book.parse_document(path)
        self.assertEqual(4, doc.words)

    def test_numbered_subsection_under_unnumbered_section(self) -> None:
        text = """# Introduction — Test

## 1. A numbered section

### 1.1 A subsection

## Summary

### 2.1 An orphaned subsection
"""
        path = self.write("00-introduction.md", text)
        self.assertIn("subsection-parent", self.codes(self.check(path)))

    def test_content_after_notes(self) -> None:
        text = """# Introduction — Test

A claim.[^intro-one]

[^intro-one]: A note. Used for: the claim.

Trailing prose.
"""
        path = self.write("00-introduction.md", text)
        self.assertIn("content-after-notes", self.codes(self.check(path)))

    def test_separate_sources_heading(self) -> None:
        path = self.write(
            "00-introduction.md", "# Introduction — Test\n\n## Sources\n\nA list.\n"
        )
        self.assertIn("separate-sources", self.codes(self.check(path)))

    def test_missing_link_target(self) -> None:
        path = self.write(
            "00-introduction.md",
            "# Introduction — Test\n\nSee [the missing file](nope.md).\n",
        )
        self.assertIn("link-missing", self.codes(self.check(path)))

    def test_missing_image_and_alt(self) -> None:
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\n<img src="../images/maps/map-05.png">\n',
        )
        found = self.codes(self.check(path))
        self.assertIn("image-missing", found)
        self.assertIn("image-alt-missing", found)

    def test_image_alt_too_long(self) -> None:
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\n'
            '<img src="../images/maps/map-05.png" alt="' + "x" * 141 + '">\n',
        )
        self.assertIn("image-alt-length", self.codes(self.check(path)))

    def test_image_register_parity(self) -> None:
        image = self.root / "images" / "maps" / "map-05.png"
        image.parent.mkdir(parents=True)
        image.write_bytes(b"not a real png")
        self.write_root(
            "visuals.md",
            """# Visual Register

| ID | Asset | Alt | Status |
|---|---|---|---|
| ch01-map-01 | images/maps/map-05.png | Map of the valley. | planned |
""",
        )
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\n'
            '<img src="../images/maps/map-05.png" alt="Map of the valley.">\n',
        )
        found = self.codes(self.check(path))
        self.assertNotIn("image-missing", found)
        self.assertNotIn("visual-not-registered", found)
        self.assertNotIn("visual-alt-mismatch", found)

    def test_visual_register_asset_missing(self) -> None:
        self.seed_manifest()
        self.write_root(
            "visuals.md",
            """# Visual Register

| ID | Asset | Alt | Status |
|---|---|---|---|
| ch01-map-01 | images/maps/map-05.png | Map of the valley. | verified |
""",
        )
        self.assertIn(
            "visual-asset-missing", self.codes(self.check_manifest())
        )

    def test_image_register_alt_mismatch(self) -> None:
        image = self.root / "images" / "maps" / "map-05.png"
        image.parent.mkdir(parents=True)
        image.write_bytes(b"not a real png")
        self.write_root(
            "visuals.md",
            """# Visual Register

| ID | Asset | Alt | Status |
|---|---|---|---|
| ch01-map-01 | images/maps/map-05.png | A different alt. | planned |
""",
        )
        path = self.write(
            "00-introduction.md",
            '# Introduction — Test\n\n'
            '<img src="../images/maps/map-05.png" alt="Map of the valley.">\n',
        )
        self.assertIn("visual-alt-mismatch", self.codes(self.check(path)))

    def test_visual_promise_must_be_registered(self) -> None:
        self.seed_manifest()
        self.write_outline(OUTLINE + "\nVisual: ch01-map-01\n")
        self.assertIn(
            "visual-promise-missing", self.codes(self.check_manifest())
        )

    def test_register_visual_must_be_in_outline(self) -> None:
        self.seed_manifest()
        self.write_root(
            "visuals.md",
            """# Visual Register

| ID | Asset | Alt | Status |
|---|---|---|---|
| ch01-map-01 | images/maps/map-05.png | Map of the valley. | planned |
""",
        )
        self.assertIn(
            "visual-not-in-outline", self.codes(self.check_manifest())
        )

    def test_visual_promise_and_register_can_agree(self) -> None:
        self.seed_manifest()
        self.write_root(
            "visuals.md",
            """# Visual Register

| ID | Asset | Alt | Status |
|---|---|---|---|
| ch01-map-01 | images/maps/map-05.png | Map of the valley. | planned |
""",
        )
        self.write_outline(OUTLINE + "\nVisual: ch01-map-01\n")
        found = self.codes(self.check_manifest())
        self.assertNotIn("visual-promise-missing", found)
        self.assertNotIn("visual-not-in-outline", found)

    def test_editorial_check_exempt_from_used_for(self) -> None:
        text = """# Introduction — Test

A question.[^intro-check]

[^intro-check]: Editorial check — see [the source](https://example.org).
"""
        path = self.write("00-introduction.md", text)
        self.assertNotIn("note-used-for", self.codes(self.check(path)))

    def test_missing_file(self) -> None:
        path = self.root / "chapters" / "00-introduction.md"
        self.assertIn("file-missing", self.codes(self.check(path)))

    def test_manifest_discovery_ok(self) -> None:
        self.seed_manifest()
        self.assertEqual([], self.check_manifest().issues)

    def test_preface_is_optional_and_first(self) -> None:
        self.seed_manifest()
        self.write(
            "00-preface.md",
            "# Preface\n\nA note.[^preface-one]\n\n"
            "[^preface-one]: A note. Used for: the preface.\n",
        )
        self.write_outline(
            OUTLINE + "\n[Preface](chapters/00-preface.md)\n"
        )
        self.write_status(
            STATUS + "| [`chapters/00-preface.md`](chapters/00-preface.md) | seeded |\n"
        )
        paths, issues = check_book.discover_manifest(self.root)
        self.assertEqual("00-preface.md", paths[0].name)
        self.assertEqual([], issues)
        self.assertEqual([], self.check_manifest().issues)

    def test_preface_note_prefix(self) -> None:
        self.write(
            "00-preface.md",
            "# Preface\n\nA note.[^intro-wrong]\n\n"
            "[^intro-wrong]: A note. Used for: the preface.\n",
        )
        path = self.root / "chapters" / "00-preface.md"
        self.assertIn("note-prefix", self.codes(self.check(path)))

    def test_manifest_chapter_gap(self) -> None:
        self.seed_manifest()
        (self.root / "chapters" / "02-chapter-2.md").unlink(missing_ok=True)
        self.write("03-chapter-3.md", "# Chapter 3 — Test\n\nA short unit.\n")
        self.assertIn("chapter-sequence", self.codes(self.check_manifest()))

    def test_manifest_appendix_gap(self) -> None:
        self.seed_manifest()
        self.write("appendix-c.md", "# Appendix C — Test\n\nA short unit.\n")
        self.assertIn("appendix-sequence", self.codes(self.check_manifest()))

    def test_manifest_missing_appendix(self) -> None:
        self.write("00-introduction.md", CLEAN)
        self.write("01-chapter-1.md", CHAPTER)
        self.write_outline(
            "# Outline\n\n[Introduction](chapters/00-introduction.md)\n\n"
            "[Chapter 1](chapters/01-chapter-1.md)\n"
        )
        self.assertIn("appendix-missing", self.codes(self.check_manifest()))

    def test_chapter_prefix(self) -> None:
        self.write("00-introduction.md", CLEAN)
        self.write("1-chapter-1.md", CHAPTER)
        self.write("appendix-a.md", APPENDIX)
        self.write_outline()
        self.assertIn("chapter-prefix", self.codes(self.check_manifest()))

    def test_outline_missing_entry(self) -> None:
        self.seed_manifest()
        self.write_outline(
            "# Outline\n\n[Introduction](chapters/00-introduction.md)\n\n"
            "[Chapter 1](chapters/01-chapter-1.md)\n"
        )
        self.assertIn("outline-missing-entry", self.codes(self.check_manifest()))

    def test_outline_extra_entry(self) -> None:
        self.seed_manifest()
        self.write_outline(
            OUTLINE + "\n[Chapter 2](chapters/02-chapter-2.md)\n"
        )
        self.assertIn("outline-extra-entry", self.codes(self.check_manifest()))

    def test_status_missing_entry(self) -> None:
        self.seed_manifest()
        self.write_status(
            "# Status\n\n| File | Status |\n|---|---|\n"
            "| [`chapters/00-introduction.md`](chapters/00-introduction.md) | seeded |\n"
        )
        self.assertIn("status-missing-entry", self.codes(self.check_manifest()))

    def test_status_requires_exact_filename(self) -> None:
        self.seed_manifest()
        self.write_status(
            STATUS.replace(
                "chapters/01-chapter-1.md", "chapters/01-chapter-1.md.bak"
            )
        )
        self.assertIn("status-missing-entry", self.codes(self.check_manifest()))

    def test_outline_local_link_must_exist(self) -> None:
        self.seed_manifest()
        self.write_outline(
            OUTLINE + "\n[Missing data](data/missing/README.md)\n"
        )
        self.assertIn(
            "outline-link-missing", self.codes(self.check_manifest())
        )

    def test_metadata_genre_must_match_outline_genre_document(self) -> None:
        self.seed_manifest()
        self.write_root("docs/genres/history.md", "# History\n")
        self.write_root("metadata.yaml", 'genre: "science"\n')
        self.write_outline(
            OUTLINE + "\n[History genre](docs/genres/history.md)\n"
        )
        self.assertIn("metadata-genre", self.codes(self.check_manifest()))

    def test_metadata_genre_matching_outline_passes(self) -> None:
        self.seed_manifest()
        self.write_root("docs/genres/history.md", "# History\n")
        self.write_root("metadata.yaml", 'genre: "history"\n')
        self.write_outline(
            OUTLINE + "\n[History genre](docs/genres/history.md)\n"
        )
        self.assertNotIn("metadata-genre", self.codes(self.check_manifest()))

    def test_extra_file_warns_in_manifest_mode(self) -> None:
        self.seed_manifest()
        self.write("notes.md", "# Notes\n")
        self.assertIn("file-extra", self.codes(self.check_manifest()))

    def test_json_report(self) -> None:
        path = self.write("00-introduction.md", CLEAN)
        output = io.StringIO()
        with redirect_stdout(output):
            status = check_book.main(
                [str(path), "--root", str(self.root), "--json"]
            )
        report = json.loads(output.getvalue())
        self.assertEqual(0, status)
        self.assertTrue(report["ok"])
        self.assertEqual(1, report["stats"]["notes"])

    def test_strict_cli_exit_codes(self) -> None:
        text = """# Introduction — Test

| Position | Claim |
|---|---|
| A | B |

**Caption.** Table 1. Test table.

Table 1 is cited.
"""
        path = self.write("00-introduction.md", text)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(0, check_book.main([str(path), "--root", str(self.root)]))
            self.assertEqual(
                1,
                check_book.main(
                    [str(path), "--root", str(self.root), "--strict"]
                ),
            )


if __name__ == "__main__":
    unittest.main()
