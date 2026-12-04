#!/usr/bin/env python3
"""Tests for tools/check_book.py.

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
import check_book  # noqa: E402


CLEAN = """# Introduction — Test

A claim.[^intro-one]

Table 1 compares the positions.

| Position | Claim |
|---|---|
| **A** | B |

**Caption.** Table 1. Test table.

[^intro-one]: Author, *Title* (2020), 1. [Consulted text](https://pandoc.org/MANUAL.html). Accessed October 29, 2026. Used for: the claim.
"""

PART_INTRO = """# Part 1 — Test Part

The part frames the chapter.[^part01-route]

[^part01-route]: A note. Used for: the part framing.
"""

CHAPTER = """# Chapter 1 — Test

A claim.[^ch01-one]

[^ch01-one]: A note. Used for: the claim.
"""

PART_CONCLUSION = """# Part 1 Conclusion — Test

The part closes.
"""

APPENDIX = """# Appendix A — Test

A short reference unit.
"""

GLOSSARY = """# Glossary

A term.
"""

PRELUDE = """# Preface

A note.[^preface-one]

[^preface-one]: A note. Used for: the preface.
"""


def outline_text(preface: bool = False) -> str:
    intro = "front/01-introduction.md" if preface else "front/00-introduction.md"
    lines = ["# Outline", ""]
    if preface:
        lines.extend(["[Preface](front/00-preface.md)", ""])
    lines.extend(
        [
            f"[Introduction]({intro})",
            "",
            "[Part 1](body/01-part/00-part-introduction.md)",
            "",
            "[Chapter 1](body/01-part/01-chapter-1.md)",
            "",
            "[Part 1 conclusion](body/01-part/02-part-conclusion.md)",
            "",
            "[Appendix A](back/00-appendix-a.md)",
            "",
            "[Glossary](back/01-glossary.md)",
            "",
        ]
    )
    return "\n".join(lines)


def status_text(preface: bool = False) -> str:
    intro = "front/01-introduction.md" if preface else "front/00-introduction.md"
    lines = ["# Status", "", "| File | Status |", "|---|---|"]
    if preface:
        lines.append("| [`front/00-preface.md`](front/00-preface.md) | seeded |")
    lines.extend(
        [
            f"| [`{intro}`]({intro}) | seeded |",
            "| [`body/01-part/00-part-introduction.md`](body/01-part/00-part-introduction.md) | seeded |",
            "| [`body/01-part/01-chapter-1.md`](body/01-part/01-chapter-1.md) | seeded |",
            "| [`body/01-part/02-part-conclusion.md`](body/01-part/02-part-conclusion.md) | seeded |",
            "| [`back/00-appendix-a.md`](back/00-appendix-a.md) | seeded |",
            "| [`back/01-glossary.md`](back/01-glossary.md) | seeded |",
            "",
        ]
    )
    return "\n".join(lines)


class CheckBookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def write_outline(self, text: str | None = None) -> Path:
        return self.write("outline.md", text if text is not None else outline_text())

    def write_status(self, text: str | None = None) -> Path:
        return self.write("status.md", text if text is not None else status_text())

    def write_root(self, name: str, text: str = "") -> Path:
        return self.write(name, text)

    def seed_manifest(self, preface: bool = False) -> None:
        if preface:
            self.write("front/00-preface.md", PRELUDE)
            self.write("front/01-introduction.md", CLEAN)
        else:
            self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-part-introduction.md", PART_INTRO)
        self.write("body/01-part/01-chapter-1.md", CHAPTER)
        self.write("body/01-part/02-part-conclusion.md", PART_CONCLUSION)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.write("back/01-glossary.md", GLOSSARY)
        self.write_outline(outline_text(preface))
        self.write_status(status_text(preface))

    def check(self, *paths: Path) -> check_book.Checker:
        return check_book.run(list(paths), self.root)

    def check_manifest(self) -> check_book.Checker:
        return check_book.run(None, self.root)

    def codes(self, checker: check_book.Checker) -> set[str]:
        return {issue.code for issue in checker.issues}

    def test_clean_document(self) -> None:
        path = self.write("front/00-introduction.md", CLEAN)
        checker = self.check(path)
        self.assertEqual([], checker.issues)
        self.assertEqual(1, checker.stats.notes)
        self.assertEqual(1, checker.stats.tables)

    def test_missing_definition(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nA claim.[^intro-gone]\n",
        )
        self.assertIn("note-missing-definition", self.codes(self.check(path)))

    def test_duplicate_definition_across_files(self) -> None:
        text = "# Chapter — Test\n\nA claim.[^dup]\n\n[^dup]: A note. Used for: the claim.\n"
        first = self.write("front/a.md", text)
        second = self.write("front/b.md", text)
        self.assertIn(
            "note-duplicate-definition", self.codes(self.check(first, second))
        )

    def test_unused_definition(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\n[^intro-unused]: A note. Used for: nothing.\n",
        )
        self.assertIn("note-unused-definition", self.codes(self.check(path)))

    def test_placeholder_access_date(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nA claim.[^intro-one]\n\n"
            "[^intro-one]: Author. [Consulted text](https://pandoc.org/MANUAL.html). "
            "Accessed [actual date]. Used for: the claim.\n",
        )
        self.assertIn(
            "note-placeholder-date", self.codes(self.check(path))
        )

    def test_placeholder_example_url(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nA claim.[^intro-one]\n\n"
            "[^intro-one]: Author. [Consulted text](https://example.org/replace-with-source). "
            "Accessed October 29, 2026. Used for: the claim.\n",
        )
        self.assertIn(
            "note-placeholder-url", self.codes(self.check(path))
        )

    def test_ragged_table(self) -> None:
        path = self.write(
            "front/00-introduction.md",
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
        path = self.write("front/00-introduction.md", text)
        found = self.codes(self.check(path))
        self.assertIn("table-reference", found)
        self.assertIn("table-leading-cell", found)

    def test_caption_after_source_line(self) -> None:
        text = """# Introduction — Test

Table 1 compares the positions.

| Position | Claim |
|---|---|
| **A** | B |

**Source.** Test source.

**Caption.** Table 1. Test table.
"""
        path = self.write("front/00-introduction.md", text)
        found = self.codes(self.check(path))
        self.assertNotIn("table-uncaptioned", found)
        self.assertNotIn("table-reference", found)

    def test_typography(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            '# Introduction — Test\n\nHe said "hello" in 1861-65.\n',
        )
        found = self.codes(self.check(path))
        self.assertIn("straight-double-quote", found)
        self.assertIn("hyphen-range", found)

    def test_html_attribute_quotes_are_not_typography_errors(self) -> None:
        path = self.write(
            "front/00-introduction.md",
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
            "front/00-introduction.md",
            '# Introduction — Test\n\n<em>He said "hello".</em>\n',
        )
        self.assertIn("straight-double-quote", self.codes(self.check(path)))

    def test_markdown_hard_break_still_warns(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nA line with a hard break.  \nNext line.\n",
        )
        self.assertIn("hard-break", self.codes(self.check(path)))

    def test_short_year_range(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nThe period 2026-3 is a range.\n",
        )
        self.assertIn("hyphen-range", self.codes(self.check(path)))

    def test_word_count_excludes_image_caption_and_notes(self) -> None:
        path = self.write(
            "front/00-introduction.md",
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
        path = self.write("front/00-introduction.md", text)
        self.assertIn("subsection-parent", self.codes(self.check(path)))

    def test_content_after_notes(self) -> None:
        text = """# Introduction — Test

A claim.[^intro-one]

[^intro-one]: A note. Used for: the claim.

Trailing prose.
"""
        path = self.write("front/00-introduction.md", text)
        self.assertIn("content-after-notes", self.codes(self.check(path)))

    def test_separate_sources_heading(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\n## Sources\n\nA list.\n",
        )
        self.assertIn("separate-sources", self.codes(self.check(path)))

    def test_back_matter_bibliography_heading_is_allowed(self) -> None:
        path = self.write(
            "back/01-bibliography.md",
            "# Bibliography\n\n## References\n\nA list.\n",
        )
        self.assertNotIn("separate-sources", self.codes(self.check(path)))

    def test_missing_link_target(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            "# Introduction — Test\n\nSee [the missing file](nope.md).\n",
        )
        self.assertIn("link-missing", self.codes(self.check(path)))

    def test_missing_image_and_alt(self) -> None:
        path = self.write(
            "front/00-introduction.md",
            '# Introduction — Test\n\n<img src="../images/maps/map-05.png">\n',
        )
        found = self.codes(self.check(path))
        self.assertIn("image-missing", found)
        self.assertIn("image-alt-missing", found)

    def test_image_alt_too_long(self) -> None:
        path = self.write(
            "front/00-introduction.md",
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
            "front/00-introduction.md",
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
            "front/00-introduction.md",
            '# Introduction — Test\n\n'
            '<img src="../images/maps/map-05.png" alt="Map of the valley.">\n',
        )
        self.assertIn("visual-alt-mismatch", self.codes(self.check(path)))

    def test_visual_promise_must_be_registered(self) -> None:
        self.seed_manifest()
        self.write_outline(outline_text() + "\nVisual: ch01-map-01\n")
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
        self.write_outline(outline_text() + "\nVisual: ch01-map-01\n")
        found = self.codes(self.check_manifest())
        self.assertNotIn("visual-promise-missing", found)
        self.assertNotIn("visual-not-in-outline", found)

    def test_editorial_check_exempt_from_used_for(self) -> None:
        text = """# Introduction — Test

A question.[^intro-check]

[^intro-check]: Editorial check — see [the source](https://example.org).
"""
        path = self.write("front/00-introduction.md", text)
        self.assertNotIn("note-used-for", self.codes(self.check(path)))

    def test_missing_file(self) -> None:
        path = self.root / "front" / "00-introduction.md"
        self.assertIn("file-missing", self.codes(self.check(path)))

    def test_manifest_discovery_ok(self) -> None:
        self.seed_manifest()
        self.assertEqual([], self.check_manifest().issues)

    def test_preface_is_optional_and_first(self) -> None:
        self.seed_manifest(preface=True)
        paths, issues = check_book.discover_manifest(self.root)
        self.assertEqual([], issues)
        self.assertEqual("00-preface.md", paths[0].name)
        self.assertEqual("01-introduction.md", paths[1].name)
        self.assertEqual([], self.check_manifest().issues)

    def test_front_requires_introduction(self) -> None:
        self.write("front/00-preface.md", PRELUDE)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("file-missing", codes)

    def test_front_order(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("front/01-preface.md", PRELUDE)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("front-order", codes)

    def test_preface_note_prefix(self) -> None:
        path = self.write(
            "front/00-preface.md",
            "# Preface\n\nA note.[^intro-wrong]\n\n"
            "[^intro-wrong]: A note. Used for: the preface.\n",
        )
        self.assertIn("note-prefix", self.codes(self.check(path)))

    def test_part_note_prefix_uses_part_number(self) -> None:
        path = self.write(
            "body/01-part/00-part-introduction.md",
            "# Part 1 — Test\n\nA note.[^ch01-wrong]\n\n"
            "[^ch01-wrong]: A note. Used for: the part.\n",
        )
        self.assertIn("note-prefix", self.codes(self.check(path)))

    def test_chapter_prefix_is_local_and_chapter_number_is_global(self) -> None:
        self.seed_manifest()
        self.write(
            "body/02-part/00-part-introduction.md",
            "# Part 2 — Test Part\n\nA second part.\n",
        )
        self.write(
            "body/02-part/01-chapter-2.md",
            "# Chapter 2 — Test\n\nA second chapter.\n",
        )
        paths, issues = check_book.discover_manifest(self.root)
        self.assertEqual([], issues)
        self.assertIn(
            Path("body/02-part/01-chapter-2.md"),
            [path.relative_to(self.root) for path in paths],
        )

    def test_part_sequence_gap(self) -> None:
        self.seed_manifest()
        self.write(
            "body/03-part/00-chapter-2.md",
            "# Chapter 2 — Test\n\nA second chapter.\n",
        )
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("part-sequence", codes)

    def test_part_empty(self) -> None:
        self.seed_manifest()
        (self.root / "body" / "02-part").mkdir()
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("part-chapter-missing", codes)

    def test_part_chapter_missing(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-part-introduction.md", PART_INTRO)
        self.write("back/00-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("part-chapter-missing", codes)
        self.assertIn("chapter-missing", codes)

    def test_part_introduction_order(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("body/01-part/01-part-introduction.md", PART_INTRO)
        self.write("back/00-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("part-introduction-order", codes)

    def test_part_without_framing(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.assertEqual(
            [],
            check_book.discover_manifest(self.root)[1],
        )

    def test_part_with_conclusion_but_no_introduction(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("body/01-part/01-part-conclusion.md", PART_CONCLUSION)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.assertEqual(
            [],
            check_book.discover_manifest(self.root)[1],
        )

    def test_part_conclusion_order(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("body/01-part/01-part-conclusion.md", PART_CONCLUSION)
        self.write("body/01-part/02-chapter-2.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("part-conclusion-order", codes)

    def test_file_sequence_gap(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("body/01-part/02-chapter-2.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("file-sequence", codes)

    def test_chapter_sequence_gap(self) -> None:
        self.seed_manifest()
        self.write(
            "body/01-part/03-chapter-3.md",
            "# Chapter 3 — Test\n\nA third chapter.\n",
        )
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("chapter-sequence", codes)

    def test_appendix_sequence_gap(self) -> None:
        self.seed_manifest()
        self.write(
            "back/02-appendix-c.md",
            "# Appendix C — Test\n\nA third appendix.\n",
        )
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("appendix-sequence", codes)

    def test_manifest_missing_appendix(self) -> None:
        self.seed_manifest()
        (self.root / "back" / "00-appendix-a.md").unlink()
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("appendix-missing", codes)

    def test_afterword_precedes_appendices(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-afterword.md", "# Afterword\n\nA close.\n")
        self.write("back/01-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertNotIn("back-matter-order", codes)

    def test_afterword_after_appendices_is_an_error(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.write("back/01-afterword.md", "# Afterword\n\nA close.\n")
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("back-matter-order", codes)

    def test_glossary_follows_appendices(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.write("back/01-glossary.md", GLOSSARY)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertNotIn("back-matter-order", codes)

    def test_glossary_before_appendices_is_an_error(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-glossary.md", GLOSSARY)
        self.write("back/01-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("back-matter-order", codes)

    def test_only_one_works_list(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        self.write("body/01-part/00-chapter-1.md", CHAPTER)
        self.write("back/00-appendix-a.md", APPENDIX)
        self.write("back/01-bibliography.md", "# Bibliography\n")
        self.write("back/02-references.md", "# References\n")
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("back-matter-duplicate", codes)

    def test_chapter_limit(self) -> None:
        self.write("front/00-introduction.md", CLEAN)
        for number in range(1, 52):
            self.write(
                f"body/01-part/{number - 1:02d}-chapter-{number}.md",
                f"# Chapter {number} — Test\n\nA chapter.\n",
            )
        self.write("back/00-appendix-a.md", APPENDIX)
        codes = {issue.code for issue in check_book.discover_manifest(self.root)[1]}
        self.assertIn("chapter-limit", codes)

    def test_outline_missing_entry(self) -> None:
        self.seed_manifest()
        self.write_outline(
            "# Outline\n\n[Introduction](front/00-introduction.md)\n\n"
            "[Chapter 1](body/01-part/01-chapter-1.md)\n"
        )
        self.assertIn("outline-missing-entry", self.codes(self.check_manifest()))

    def test_outline_extra_entry(self) -> None:
        self.seed_manifest()
        self.write_outline(
            outline_text()
            + "\n[Chapter 2](body/01-part/02-chapter-2.md)\n"
        )
        self.assertIn("outline-extra-entry", self.codes(self.check_manifest()))

    def test_status_missing_entry(self) -> None:
        self.seed_manifest()
        self.write_status(
            "# Status\n\n| File | Status |\n|---|---|\n"
            "| [`front/00-introduction.md`](front/00-introduction.md) | seeded |\n"
        )
        self.assertIn("status-missing-entry", self.codes(self.check_manifest()))

    def test_status_requires_exact_filename(self) -> None:
        self.seed_manifest()
        self.write_status(
            status_text().replace(
                "body/01-part/01-chapter-1.md",
                "body/01-part/01-chapter-1.md.bak",
            )
        )
        self.assertIn("status-missing-entry", self.codes(self.check_manifest()))

    def test_outline_local_link_must_exist(self) -> None:
        self.seed_manifest()
        self.write_outline(
            outline_text() + "\n[Missing data](data/missing/README.md)\n"
        )
        self.assertIn(
            "outline-link-missing", self.codes(self.check_manifest())
        )

    def test_metadata_genre_must_match_outline_genre_document(self) -> None:
        self.seed_manifest()
        self.write_root("docs/genres/history.md", "# History\n")
        self.write_root("metadata.yaml", 'genre: "science"\n')
        self.write_outline(
            outline_text() + "\n[History genre](docs/genres/history.md)\n"
        )
        self.assertIn("metadata-genre", self.codes(self.check_manifest()))

    def test_metadata_genre_matching_outline_passes(self) -> None:
        self.seed_manifest()
        self.write_root("docs/genres/history.md", "# History\n")
        self.write_root("metadata.yaml", 'genre: "history"\n')
        self.write_outline(
            outline_text() + "\n[History genre](docs/genres/history.md)\n"
        )
        self.assertNotIn("metadata-genre", self.codes(self.check_manifest()))

    def test_extra_file_warns_in_manifest_mode(self) -> None:
        self.seed_manifest()
        self.write("front/02-notes.md", "# Notes\n")
        self.assertIn("file-name", self.codes(self.check_manifest()))

    def test_json_report(self) -> None:
        path = self.write("front/00-introduction.md", CLEAN)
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
        path = self.write("front/00-introduction.md", text)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(0, check_book.main([str(path), "--root", str(self.root)]))
            self.assertEqual(
                1,
                check_book.main(
                    [str(path), "--root", str(self.root), "--strict"]
                ),
            )


    def test_resolve_single_book_root(self) -> None:
        (self.root / "book02" / "front").mkdir(parents=True)
        self.assertEqual(
            (self.root / "book02").resolve(),
            check_book.resolve_book_root(self.root),
        )

    def test_resolve_multiple_book_roots_requires_a_choice(self) -> None:
        (self.root / "book02" / "front").mkdir(parents=True)
        (self.root / "book03" / "front").mkdir(parents=True)
        with self.assertRaises(ValueError):
            check_book.resolve_book_root(self.root)

    def test_resolve_explicit_book_root(self) -> None:
        (self.root / "book02" / "front").mkdir(parents=True)
        self.assertEqual(
            (self.root / "book02").resolve(),
            check_book.resolve_book_root(self.root / "book02"),
        )


if __name__ == "__main__":
    unittest.main()
