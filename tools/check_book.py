#!/usr/bin/env python3
"""Structural checks for the book manuscript.

This is a Markdown-level checker, not a build. It verifies the things that can
be established before rendering: the file manifest, outline correspondence,
headings, the combined footnote namespace, pipe-table shape, local links,
image references and visual-register parity, house typography, and word
counts. It does not verify that a citation supports a claim, that a scene is
documented, or that a table fits a typeset page.

Body words are prose, headings, table cells, table captions, and table
source/notes lines. Image captions, image alt text, footnote definitions,
link destinations, and fenced or inline code are excluded. Data-record
consistency is checked separately by tools/check_data.py.

The manifest is discovered from front/, body/, and back/ inside one book
directory (bookNN/):

    front/00-preface.md                  (only if specifically requested; Introduction moves to 01)
    front/00-introduction.md
    body/01-part/00-part-introduction.md (optional)
    body/01-part/01-chapter-1.md
    body/01-part/02-part-conclusion.md   (optional)
    body/02-part/01-chapter-2.md
    back/00-appendix-a.md ...            (contiguous appendix letters)
    back/02-glossary.md ...              (named back matter after appendices)

Prefixes are sequential within each directory. A chapter number is global and
need not match its local file prefix: body/02-part/01-chapter-3.md is valid.

The root may be a book directory or a series root containing bookNN/
directories. When the series root contains exactly one book, that book is
selected automatically; when it contains several, pass --root bookNN.

Usage:
    python3 tools/check_book.py
    python3 tools/check_book.py --root book02
    python3 tools/check_book.py body/01-part/01-chapter-1.md
    python3 tools/check_book.py --strict
    python3 tools/check_book.py --json

Exit status is 0 when there are no errors, 1 when there are errors (or, with
--strict, warnings), and 2 for invalid usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
FRONT = "front"
BODY = "body"
BACK = "back"
MAX_PARTS = 12
MAX_CHAPTERS = 50
BOOK_DIR_RE = re.compile(r"^book\d{2}$")
PART_DIR_RE = re.compile(r"^(\d{2})-part$")
FRONT_RE = re.compile(r"^(\d{2})-(preface|introduction)\.md$")
PART_INTRO_RE = re.compile(r"^(\d{2})-part-introduction\.md$")
PART_CONCLUSION_RE = re.compile(r"^(\d{2})-part-conclusion\.md$")
CHAPTER_RE = re.compile(r"^(\d{2})-chapter-(\d+)\.md$")
APPENDIX_RE = re.compile(r"^(\d{2})-appendix-([a-z])\.md$")
BACK_MATTER_RE = re.compile(
    r"^(\d{2})-(afterword|glossary|bibliography|references|further-reading|index)\.md$"
)
BACK_MATTER_KINDS = (
    "afterword",
    "glossary",
    "bibliography",
    "references",
    "further-reading",
    "index",
)
WORKS_LIST_KINDS = ("bibliography", "references", "further-reading")

# Raw HTML is allowed in the manuscript for figures, tables, and other
# structural markup. Blank tags and comments before typography checks so
# attribute delimiters such as alt="..." are not reported as straight quotes.
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
HTML_TAG_RE = re.compile(
    r"</?[A-Za-z][A-Za-z0-9-]*(?:\s[^<>]*)?/?>",
    re.DOTALL,
)


def book_directories(root: Path) -> list[Path]:
    """Return the bookNN/ directories under a series root."""
    if not root.is_dir():
        return []
    return sorted(
        path
        for path in root.iterdir()
        if path.is_dir() and BOOK_DIR_RE.match(path.name)
    )


def resolve_book_root(root: Path) -> Path:
    """Resolve a series root to its only book, or keep an explicit book root.

    A root that already contains a manuscript directory is treated as a book
    directory. A series root with exactly one bookNN/ directory resolves to
    that book. With several books the caller must choose one with --root.
    """
    if any((root / name).is_dir() for name in (FRONT, BODY, BACK)):
        return root
    books = book_directories(root)
    if len(books) == 1:
        return books[0]
    if len(books) > 1:
        names = ", ".join(path.name for path in books)
        raise ValueError(
            f"multiple book directories found ({names}); "
            "choose one with --root bookNN"
        )
    return root


# ---------------------------------------------------------------------------
# Data structures


@dataclass
class Issue:
    level: str  # "error", "warning", or "info"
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


@dataclass
class Heading:
    level: int
    text: str
    line: int
    number: tuple[int, ...] | None = None


@dataclass
class Table:
    start: int
    end: int
    columns: int
    rows: list[tuple[int, list[str]]] = field(default_factory=list)
    caption: str | None = None
    caption_line: int | None = None
    number: int | None = None


@dataclass
class Doc:
    path: Path
    text: str
    lines: list[str]
    masked: list[str]
    defs: dict[str, int] = field(default_factory=dict)
    refs: dict[str, list[int]] = field(default_factory=dict)
    headings: list[Heading] = field(default_factory=list)
    tables: list[Table] = field(default_factory=list)
    words: int = 0


@dataclass
class Stats:
    files: int = 0
    words: int = 0
    notes: int = 0
    tables: int = 0
    links: int = 0


# ---------------------------------------------------------------------------
# Manifest discovery


def manuscript_paths(root: Path) -> list[Path]:
    """Return every Markdown file in the three manuscript directories."""
    paths: list[Path] = []
    front = root / FRONT
    if front.is_dir():
        paths.extend(sorted(front.glob("*.md")))
    body = root / BODY
    if body.is_dir():
        for part in sorted(
            path
            for path in body.iterdir()
            if path.is_dir() and PART_DIR_RE.match(path.name)
        ):
            paths.extend(sorted(part.glob("*.md")))
    back = root / BACK
    if back.is_dir():
        paths.extend(sorted(back.glob("*.md")))
    return paths


def check_sequence(
    add,
    entries: list[tuple[str, str, Path]],
    directory: Path,
    label: str,
) -> None:
    """Require two-digit prefixes 00, 01, 02, ... within one directory."""
    if not entries:
        return
    prefixes = [prefix for prefix, _, _ in entries]
    expected = [f"{number:02d}" for number in range(len(entries))]
    if prefixes != expected:
        add(
            "error",
            "file-sequence",
            directory,
            1,
            f"{label} file prefixes are {prefixes}, expected {expected}",
        )


def discover_manifest(root: Path) -> tuple[list[Path], list[Issue]]:
    """Discover the stable manuscript manifest and report naming problems.

    Front matter is a requested Preface followed by the required Introduction. Body
    matter is one or more part directories, each containing chapters and
    optional part framing. Back matter is at least one appendix followed by
    optional named files such as a glossary or bibliography. The function does
    not require the outline; a separate check compares the manifest to
    outline.md.
    """
    paths: list[Path] = []
    issues: list[Issue] = []
    known: set[Path] = set()

    def add(level: str, code: str, path: Path, line: int, message: str) -> None:
        issues.append(Issue(level, code, path, line, message))

    def unknown(path: Path, expected: str) -> None:
        add(
            "warning",
            "file-name",
            path,
            1,
            f"file name does not match the manuscript convention: {expected}",
        )
        known.add(path.resolve())

    # -- front matter ------------------------------------------------------
    front_dir = root / FRONT
    front_entries: list[tuple[str, str, Path]] = []
    if not front_dir.is_dir():
        add(
            "error",
            "front-missing",
            front_dir,
            1,
            "front/ directory is missing; it must contain the Introduction",
        )
    else:
        for path in sorted(front_dir.glob("*.md")):
            match = FRONT_RE.match(path.name)
            if not match:
                unknown(path, "NN-preface.md or NN-introduction.md")
                continue
            front_entries.append((match.group(1), match.group(2), path))
            known.add(path.resolve())
        front_entries.sort(key=lambda item: item[0])
        check_sequence(add, front_entries, front_dir, "front")
        kinds = [kind for _, kind, _ in front_entries]
        if "introduction" not in kinds:
            add(
                "error",
                "file-missing",
                front_dir / "00-introduction.md",
                1,
                "introduction file is missing from front/",
            )
        if kinds not in (["introduction"], ["preface", "introduction"]):
            add(
                "error",
                "front-order",
                front_dir,
                1,
                "front matter must be a requested Preface followed by the "
                f"Introduction; found {kinds}",
            )
        paths.extend(path for _, _, path in front_entries)

    # -- body parts --------------------------------------------------------
    body_dir = root / BODY
    part_dirs: list[tuple[int, Path]] = []
    all_chapters: list[tuple[int, Path]] = []
    if not body_dir.is_dir():
        add(
            "error",
            "body-missing",
            body_dir,
            1,
            "body/ directory is missing; part divisions are required",
        )
    else:
        for path in sorted(body_dir.iterdir()):
            if not path.is_dir():
                continue
            match = PART_DIR_RE.match(path.name)
            if not match:
                add(
                    "warning",
                    "part-name",
                    path,
                    1,
                    "part directory should be named NN-part, for example 01-part",
                )
                continue
            part_dirs.append((int(match.group(1)), path))
        part_dirs.sort(key=lambda item: item[0])
        part_numbers = [number for number, _ in part_dirs]
        if not part_dirs:
            add(
                "error",
                "part-missing",
                body_dir,
                1,
                "at least one body/NN-part/ directory is required",
            )
        else:
            expected = list(range(1, len(part_dirs) + 1))
            if part_numbers != expected:
                add(
                    "error",
                    "part-sequence",
                    body_dir,
                    1,
                    f"part numbers are {part_numbers}, expected {expected}",
                )
            if len(part_dirs) > MAX_PARTS:
                add(
                    "error",
                    "part-limit",
                    body_dir,
                    1,
                    f"{len(part_dirs)} parts found; the maximum is {MAX_PARTS}",
                )

    for part_number, part_dir in part_dirs:
        entries: list[tuple[str, str, Path]] = []
        chapter_entries: list[tuple[int, Path]] = []
        introductions: list[tuple[str, str, Path]] = []
        conclusions: list[tuple[str, str, Path]] = []
        for path in sorted(part_dir.glob("*.md")):
            match = PART_INTRO_RE.match(path.name)
            if match:
                entry = (match.group(1), "introduction", path)
                entries.append(entry)
                introductions.append(entry)
                known.add(path.resolve())
                continue
            match = PART_CONCLUSION_RE.match(path.name)
            if match:
                entry = (match.group(1), "conclusion", path)
                entries.append(entry)
                conclusions.append(entry)
                known.add(path.resolve())
                continue
            match = CHAPTER_RE.match(path.name)
            if match:
                number = int(match.group(2))
                entries.append((match.group(1), f"chapter:{number}", path))
                chapter_entries.append((number, path))
                all_chapters.append((number, path))
                known.add(path.resolve())
                continue
            unknown(
                path,
                "NN-part-introduction.md, NN-chapter-N.md, or "
                "NN-part-conclusion.md",
            )
        entries.sort(key=lambda item: item[0])
        check_sequence(add, entries, part_dir, "part")
        if not chapter_entries:
            add(
                "error",
                "part-chapter-missing",
                part_dir,
                1,
                "each part must contain at least one chapter file",
            )
        if len(introductions) > 1:
            add(
                "error",
                "part-introduction-count",
                part_dir,
                1,
                "a part may have at most one part-introduction file",
            )
        if len(conclusions) > 1:
            add(
                "error",
                "part-conclusion-count",
                part_dir,
                1,
                "a part may have at most one part-conclusion file",
            )
        if introductions and entries[0][1] != "introduction":
            add(
                "error",
                "part-introduction-order",
                part_dir,
                1,
                "the part introduction must be the first file in the part",
            )
        if conclusions and entries[-1][1] != "conclusion":
            add(
                "error",
                "part-conclusion-order",
                part_dir,
                1,
                "the part conclusion must be the last file in the part",
            )
        if chapter_entries:
            local_numbers = [number for number, _ in chapter_entries]
            if local_numbers != sorted(local_numbers):
                add(
                    "error",
                    "chapter-order",
                    part_dir,
                    1,
                    f"chapter files are out of order: {local_numbers}",
                )
        paths.extend(path for _, _, path in entries)

    chapter_numbers = [number for number, _ in all_chapters]
    if not all_chapters:
        add(
            "error",
            "chapter-missing",
            body_dir,
            1,
            "at least one chapter file is required",
        )
    else:
        if len(all_chapters) > MAX_CHAPTERS:
            add(
                "error",
                "chapter-limit",
                body_dir,
                1,
                f"{len(all_chapters)} chapters found; the maximum is "
                f"{MAX_CHAPTERS}",
            )
        expected = list(range(1, len(all_chapters) + 1))
        if chapter_numbers != expected:
            add(
                "error",
                "chapter-sequence",
                body_dir,
                1,
                f"chapter numbers in reading order are {chapter_numbers}, "
                f"expected {expected}",
            )
        if chapter_numbers != sorted(chapter_numbers):
            add(
                "error",
                "chapter-order",
                body_dir,
                1,
                "chapters must appear in ascending chapter-number order",
            )

    # -- back matter -------------------------------------------------------
    back_dir = root / BACK
    back_entries: list[tuple[str, str, Path]] = []
    appendix_entries: list[tuple[str, str, Path]] = []
    back_matter_entries: list[tuple[str, str, Path]] = []
    if not back_dir.is_dir():
        add(
            "error",
            "back-missing",
            back_dir,
            1,
            "back/ directory is missing; it must contain at least one appendix",
        )
    else:
        for path in sorted(back_dir.glob("*.md")):
            match = APPENDIX_RE.match(path.name)
            if match:
                entry = (match.group(1), f"appendix:{match.group(2)}", path)
                back_entries.append(entry)
                appendix_entries.append(entry)
                known.add(path.resolve())
                continue
            match = BACK_MATTER_RE.match(path.name)
            if match:
                entry = (match.group(1), match.group(2), path)
                back_entries.append(entry)
                back_matter_entries.append(entry)
                known.add(path.resolve())
                continue
            unknown(
                path,
                "NN-appendix-a.md or NN-afterword.md, NN-glossary.md, "
                "NN-bibliography.md, NN-references.md, NN-further-reading.md, "
                "or NN-index.md",
            )
        back_entries.sort(key=lambda item: item[0])
        check_sequence(add, back_entries, back_dir, "back")

        appendix_letters = [
            kind.split(":", 1)[1] for _, kind, _ in appendix_entries
        ]
        if not appendix_entries:
            add(
                "error",
                "appendix-missing",
                back_dir,
                1,
                "at least one appendix file is required in back/",
            )
        else:
            expected = [
                chr(ord("a") + i) for i in range(len(appendix_entries))
            ]
            if appendix_letters != expected:
                add(
                    "error",
                    "appendix-sequence",
                    back_dir,
                    1,
                    f"appendix letters are {appendix_letters}, expected "
                    f"{expected}",
                )

        kind_counts = Counter(kind for _, kind, _ in back_matter_entries)
        for kind, count in sorted(kind_counts.items()):
            if count > 1:
                add(
                    "error",
                    "back-matter-duplicate",
                    back_dir,
                    1,
                    f"{count} {kind} files found; at most one is allowed",
                )
        works = [kind for kind in WORKS_LIST_KINDS if kind in kind_counts]
        if len(works) > 1:
            add(
                "error",
                "back-matter-duplicate",
                back_dir,
                1,
                "choose one works list: bibliography, references, or "
                f"further-reading; found {works}",
            )

        if appendix_entries:
            first_appendix = back_entries.index(appendix_entries[0])
            last_appendix = back_entries.index(appendix_entries[-1])
            for index, (_, kind, path) in enumerate(back_entries):
                if kind == "afterword" and index > first_appendix:
                    add(
                        "error",
                        "back-matter-order",
                        path,
                        1,
                        "the afterword must precede the appendices",
                    )
                if kind in ("glossary", *WORKS_LIST_KINDS, "index"):
                    if index < last_appendix:
                        add(
                            "error",
                            "back-matter-order",
                            path,
                            1,
                            f"{kind} must follow the appendices",
                        )
        paths.extend(path for _, _, path in back_entries)

    for path in manuscript_paths(root):
        if path.resolve() not in known:
            add(
                "warning",
                "file-extra",
                path,
                1,
                "file is not part of the stable manuscript manifest",
            )

    return paths, issues


def expected_prefix(path: Path) -> str | None:
    name = path.name
    parent = path.parent
    if parent.name == FRONT:
        match = FRONT_RE.match(name)
        if match:
            return "preface-" if match.group(2) == "preface" else "intro-"
        return None
    if parent.name == BACK:
        match = APPENDIX_RE.match(name)
        if match:
            return f"app-{match.group(2)}-"
        match = BACK_MATTER_RE.match(name)
        if match:
            return f"{match.group(2)}-"
        return None
    if parent.parent.name == BODY:
        part_match = PART_DIR_RE.match(parent.name)
        if not part_match:
            return None
        if PART_INTRO_RE.match(name) or PART_CONCLUSION_RE.match(name):
            return f"part{int(part_match.group(1)):02d}-"
        match = CHAPTER_RE.match(name)
        if match:
            return f"ch{int(match.group(2)):02d}-"
    return None


# ---------------------------------------------------------------------------
# Masking and parsing


def blank_preserving_newlines(match: re.Match[str]) -> str:
    """Replace matched text with spaces, preserving newlines and length."""
    return re.sub(r"[^\n]", " ", match.group(0))


def mask_document(text: str) -> list[str]:
    """Return lines with code spans, raw HTML, link targets, and URLs blanked.

    Length is preserved so column positions and line numbers remain valid.
    Raw HTML tags are blanked as a unit, including multi-line tags, so an
    attribute delimiter such as alt="..." is not mistaken for prose typography.
    """
    text = HTML_COMMENT_RE.sub(blank_preserving_newlines, text)
    text = HTML_TAG_RE.sub(blank_preserving_newlines, text)
    lines = text.splitlines()
    out: list[str] = []
    in_fence = False
    fence = ""
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence, fence = True, marker
                out.append(" " * len(line))
                continue
            if marker == fence:
                in_fence = False
                out.append(" " * len(line))
                continue
        if in_fence:
            out.append(" " * len(line))
            continue
        masked = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)
        masked = re.sub(
            r"\]\([^)]*\)",
            lambda m: "](" + " " * (len(m.group(0)) - 3) + ")",
            masked,
        )
        masked = re.sub(r"https?://\S+", lambda m: " " * len(m.group(0)), masked)
        out.append(masked)
    return out


DEF_RE = re.compile(r"^\[\^([^\]\s]+)\]:")
REF_RE = re.compile(r"\[\^([^\]\s]+)\](?!:)")


def parse_document(path: Path) -> Doc:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    masked = mask_document(text)
    doc = Doc(path=path, text=text, lines=lines, masked=masked)

    for i, line in enumerate(masked, start=1):
        match = DEF_RE.match(line)
        if match:
            doc.defs[match.group(1)] = i
        for ref in REF_RE.finditer(line):
            doc.refs.setdefault(ref.group(1), []).append(i)

    doc.headings = parse_headings(masked)
    doc.tables = parse_tables(lines, masked)
    doc.words = count_words(text, doc.defs)
    return doc


def parse_headings(masked: list[str]) -> list[Heading]:
    headings: list[Heading] = []
    for i, line in enumerate(masked, start=1):
        match = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if not match:
            continue
        level = len(match.group(1))
        text = match.group(2).strip()
        number = None
        numbered = re.match(r"^(\d+(?:\.\d+)+)\.?\s+", text)
        if not numbered:
            numbered = re.match(r"^(\d+)\.\s+", text)
        if numbered:
            number = tuple(int(part) for part in numbered.group(1).split("."))
        headings.append(Heading(level=level, text=text, line=i, number=number))
    return headings


def split_row(line: str) -> list[str]:
    value = line.strip()
    while value.startswith(">"):
        value = value[1:].lstrip()
    if value.startswith("|"):
        value = value[1:]
    if value.endswith("|"):
        value = value[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", value)]


def is_separator(cells: list[str]) -> bool:
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells)


def parse_tables(lines: list[str], masked: list[str]) -> list[Table]:
    tables: list[Table] = []
    i = 0
    while i < len(lines) - 1:
        if "|" not in masked[i] or "|" not in masked[i + 1]:
            i += 1
            continue
        header = split_row(masked[i])
        separator = split_row(masked[i + 1])
        if is_separator(header) or not is_separator(separator):
            i += 1
            continue
        columns = len(header)
        table = Table(start=i + 1, end=i + 2, columns=columns)
        j = i + 2
        while j < len(lines) and "|" in masked[j] and masked[j].strip():
            if masked[j].lstrip().startswith("#"):
                break
            table.rows.append((j + 1, split_row(masked[j])))
            table.end = j + 1
            j += 1
        tables.append(table)
        i = max(j, i + 2)
    return tables


def count_words(text: str, defs: dict[str, int]) -> int:
    """Count body words for the text-page budget.

    Body words are prose, headings, table cells, table captions, and table
    source/notes lines. Image captions, image alt text, footnote definitions,
    link destinations, and fenced or inline code are excluded.
    """
    text = HTML_COMMENT_RE.sub(blank_preserving_newlines, text)
    text = re.sub(
        r"<figcaption\b[^>]*>.*?</figcaption>",
        blank_preserving_newlines,
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    text = re.sub(
        r"!\[[^\]]*\]\([^)]*\)", blank_preserving_newlines, text
    )
    text = HTML_TAG_RE.sub(blank_preserving_newlines, text)
    text = re.sub(
        r"\]\([^)]*\)",
        lambda m: "](" + " " * (len(m.group(0)) - 3) + ")",
        text,
    )
    text = re.sub(r"https?://\S+", blank_preserving_newlines, text)
    text = re.sub(r"`[^`]*`", blank_preserving_newlines, text)
    lines = text.splitlines()

    text_lines: list[str] = []
    in_fence = False
    fence = ""
    def_lines = set()
    for key, start in defs.items():
        def_lines.add(start)
        n = start
        while n < len(lines):
            line = lines[n]
            if line.strip() and not line.startswith((" ", "\t")):
                break
            if line.strip():
                def_lines.add(n + 1)
            n += 1
    for i, line in enumerate(lines, start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence, fence = True, marker
                continue
            if marker == fence:
                in_fence = False
                continue
        if in_fence or i in def_lines:
            continue
        if "|" in line and is_separator(split_row(line)):
            continue
        line = REF_RE.sub("", line)
        text_lines.append(line)
    words = re.findall(r"[\w’'-]+", "\n".join(text_lines), re.UNICODE)
    return len(words)


def strip_code_for_links(text: str) -> str:
    """Remove fenced code blocks and inline code spans before link discovery."""
    lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            lines.append("")
            continue
        if in_fence:
            lines.append("")
        else:
            lines.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(lines)


LINK_TARGET_RE = re.compile(
    r"\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\s*\)"
)
MARKDOWN_IMAGE_RE = re.compile(
    r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)"
)
HTML_IMAGE_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE | re.DOTALL)
HTML_ATTR_RE = re.compile(
    r"""\b(src|alt)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""",
    re.IGNORECASE,
)
VISUAL_ID_RE = re.compile(
    r"\b(?:ch\d+|app-[a-z]|part\d+|afterword|glossary|bibliography|"
    r"references|further-reading|index)-"
    r"(?:map|figure|image|diagram|chart|facsimile)-\d+\b"
)


@dataclass
class ImageRef:
    line: int
    src: str
    alt: str | None
    html: bool


def local_links(text: str) -> list[tuple[int, str]]:
    """Return (line, target) for local Markdown links, excluding anchors."""
    found: list[tuple[int, str]] = []
    for i, line in enumerate(strip_code_for_links(text).splitlines(), start=1):
        for match in LINK_TARGET_RE.finditer(line):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if not target or target.startswith(
                ("http://", "https://", "mailto:", "tel:", "#")
            ):
                continue
            found.append((i, target))
    return found


def mentions_path(text: str, path: Path, root: Path) -> bool:
    """Return True when a status/plan record names this exact file."""
    names = [path.name]
    try:
        names.append(path.relative_to(root).as_posix())
    except ValueError:
        names.append(str(path))
    for name in names:
        pattern = rf"(?<![\w.-]){re.escape(name)}(?![\w.-])"
        if re.search(pattern, text):
            return True
    for _, target in local_links(text):
        target_path = (root / target.partition("#")[0]).resolve()
        if target_path == path.resolve():
            return True
    return False


def html_attributes(tag: str) -> dict[str, str]:
    attributes: dict[str, str] = {}
    for match in HTML_ATTR_RE.finditer(tag):
        value = next(
            (group for group in match.groups()[1:] if group is not None), ""
        )
        attributes[match.group(1).lower()] = value
    return attributes


def image_references(text: str) -> list[ImageRef]:
    references: list[ImageRef] = []
    for match in MARKDOWN_IMAGE_RE.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        references.append(
            ImageRef(
                line=line,
                src=match.group(2).strip(),
                alt=match.group(1),
                html=False,
            )
        )
    for match in HTML_IMAGE_RE.finditer(text):
        attributes = html_attributes(match.group(0))
        src = attributes.get("src")
        if src is None:
            continue
        line = text.count("\n", 0, match.start()) + 1
        references.append(
            ImageRef(line=line, src=src.strip(), alt=attributes.get("alt"), html=True)
        )
    return references


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


# ---------------------------------------------------------------------------
# Checks


class Checker:
    def __init__(self, root: Path):
        self.root = root
        self.issues: list[Issue] = []
        self.stats = Stats()
        self._visual_register: dict[str, dict[str, str]] | None = None
        self._visual_rows: list[dict[str, str]] | None = None

    def add(self, level: str, code: str, path: Path, line: int, message: str) -> None:
        self.issues.append(Issue(level, code, path, line, message))

    # -- per-file checks ---------------------------------------------------

    def check_doc(self, doc: Doc) -> None:
        self.stats.files += 1
        self.stats.words += doc.words
        self.stats.notes += len(doc.defs)
        self.stats.tables += len(doc.tables)
        self.check_title(doc)
        self.check_headings(doc)
        self.check_tables(doc)
        self.check_typography(doc)
        self.check_definitions(doc)
        self.check_links(doc)
        self.check_images(doc)

    def check_title(self, doc: Doc) -> None:
        first = next((i for i, line in enumerate(doc.lines) if line.strip()), None)
        if first is None:
            self.add("error", "file-empty", doc.path, 1, "file is empty")
            return
        line = doc.lines[first]
        if not re.match(r"^#\s+\S", line):
            self.add(
                "error",
                "title-missing",
                doc.path,
                first + 1,
                "first nonblank line must be a level-one heading",
            )
        h1s = [h for h in doc.headings if h.level == 1]
        if len(h1s) != 1:
            self.add(
                "error",
                "title-count",
                doc.path,
                h1s[1].line if len(h1s) > 1 else 1,
                f"expected exactly one level-one heading, found {len(h1s)}",
            )

    def check_headings(self, doc: Doc) -> None:
        previous = 0
        numbered_h2: list[Heading] = []
        current_h2: Heading | None = None
        for heading in doc.headings:
            if previous and heading.level > previous + 1:
                self.add(
                    "error",
                    "heading-skip",
                    doc.path,
                    heading.line,
                    f"heading level jumps from {previous} to {heading.level}",
                )
            previous = heading.level
            if heading.level == 1:
                current_h2 = None
            elif heading.level == 2:
                current_h2 = heading
                if heading.number and len(heading.number) == 1:
                    numbered_h2.append(heading)
            if heading.level == 3 and heading.number and len(heading.number) == 2:
                if current_h2 is None:
                    self.add(
                        "error",
                        "subsection-orphan",
                        doc.path,
                        heading.line,
                        "numbered subsection has no level-two section heading",
                    )
                elif not current_h2.number or len(current_h2.number) != 1:
                    self.add(
                        "error",
                        "subsection-parent",
                        doc.path,
                        heading.line,
                        f"numbered subsection {heading.number[0]}.{heading.number[1]} "
                        f"is under unnumbered section {current_h2.text!r}",
                    )
                elif heading.number[0] != current_h2.number[0]:
                    self.add(
                        "error",
                        "subsection-parent",
                        doc.path,
                        heading.line,
                        f"subsection {heading.number[0]}.{heading.number[1]} "
                        f"is under section {current_h2.number[0]}",
                    )
        if numbered_h2:
            expected = list(range(1, len(numbered_h2) + 1))
            actual = [h.number[0] for h in numbered_h2]
            if actual != expected:
                first_bad = next(
                    (h for h, want in zip(numbered_h2, expected) if h.number[0] != want),
                    numbered_h2[-1],
                )
                self.add(
                    "error",
                    "section-sequence",
                    doc.path,
                    first_bad.line,
                    f"numbered sections are {actual}, expected {expected}",
                )
            current = None
            seen: Counter[int] = Counter()
            for heading in [
                h
                for h in doc.headings
                if h.level == 3 and h.number and len(h.number) == 2
            ]:
                parent = heading.number[0]
                if parent != current:
                    current = parent
                    seen = Counter()
                expected_sub = seen[parent] + 1
                if heading.number[1] != expected_sub:
                    self.add(
                        "error",
                        "subsection-sequence",
                        doc.path,
                        heading.line,
                        f"subsection {parent}.{heading.number[1]} is out of order; "
                        f"expected {parent}.{expected_sub}",
                    )
                seen[parent] = heading.number[1]

    def check_tables(self, doc: Doc) -> None:
        for table in doc.tables:
            header = split_row(doc.masked[table.start - 1])
            separator = split_row(doc.masked[table.start])
            if len(header) != len(separator):
                self.add(
                    "error",
                    "table-header",
                    doc.path,
                    table.start,
                    f"header has {len(header)} cells but separator has {len(separator)}",
                )
            for line, cells in table.rows:
                if len(cells) != table.columns:
                    self.add(
                        "error",
                        "table-ragged",
                        doc.path,
                        line,
                        f"row has {len(cells)} cells; expected {table.columns}",
                    )
            if not table.rows:
                self.add(
                    "warning",
                    "table-empty",
                    doc.path,
                    table.start,
                    "table has no body rows",
                )
            self.find_caption(doc, table)
            if table.caption is None:
                self.add(
                    "info",
                    "table-uncaptioned",
                    doc.path,
                    table.start,
                    "table has no caption; treated as a planning table, not a registered manuscript table",
                )
                continue
            self.check_table_reference(doc, table)
            self.check_table_bold(doc, table)

    def find_caption(self, doc: Doc, table: Table) -> None:
        index = table.end
        limit = min(len(doc.lines), table.end + 12)
        while index < limit:
            line = doc.lines[index].strip()
            if not line:
                index += 1
                continue
            match = re.match(r"^\*\*Caption\.\*\*", line)
            if match:
                number_match = re.search(r"Table\s+(\d+)", line)
                table.caption = line
                table.caption_line = index + 1
                if number_match:
                    table.number = int(number_match.group(1))
                return
            if re.match(r"^\*\*(?:Source|Notes?)\.\*\*", line, re.IGNORECASE):
                index += 1
                while index < limit and doc.lines[index].strip():
                    index += 1
                continue
            break

    def check_table_reference(self, doc: Doc, table: Table) -> None:
        if table.number is None:
            return
        pattern = re.compile(rf"\bTable\s+{table.number}\b")
        exclude = set(range(table.start, table.end + 1))
        if table.caption_line:
            exclude.add(table.caption_line)
        for i, line in enumerate(doc.masked, start=1):
            if i in exclude:
                continue
            if pattern.search(line):
                return
        self.add(
            "warning",
            "table-reference",
            doc.path,
            table.start,
            f"Table {table.number} is never cited in the surrounding text",
        )

    def check_table_bold(self, doc: Doc, table: Table) -> None:
        for line, cells in table.rows:
            if not cells:
                continue
            if not re.fullmatch(r"\*\*.+\*\*", cells[0]):
                self.add(
                    "warning",
                    "table-leading-cell",
                    doc.path,
                    line,
                    "leading cell is not bold",
                )

    def check_typography(self, doc: Doc) -> None:
        for i, line in enumerate(doc.masked, start=1):
            if '"' in line:
                self.add(
                    "error",
                    "straight-double-quote",
                    doc.path,
                    i,
                    "use curly quotation marks",
                )
            if "'" in line:
                self.add(
                    "error",
                    "straight-apostrophe",
                    doc.path,
                    i,
                    "use curly apostrophes",
                )
            if "..." in line:
                self.add(
                    "error",
                    "three-periods",
                    doc.path,
                    i,
                    "use the ellipsis character …",
                )
            if "\u00a0" in line:
                self.add(
                    "error",
                    "nonbreaking-space",
                    doc.path,
                    i,
                    "use an ordinary space",
                )
            original = doc.lines[i - 1]
            if original.strip() and original.rstrip("\n").endswith("  "):
                self.add(
                    "warning",
                    "hard-break",
                    doc.path,
                    i,
                    "paragraph ends with a Markdown hard break",
                )
            if re.search(r"\t", line):
                self.add("warning", "tab", doc.path, i, "line contains a tab")
            if re.search(r"\b(?:Chs?\.|pp?\.|pages?)\s*\d+-\d+", line):
                self.add(
                    "error",
                    "hyphen-range",
                    doc.path,
                    i,
                    "use an en dash in a range",
                )
            for match in re.finditer(r"(?<![\w-])(\d{4})-(\d{1,4})(?![\w-])", line):
                tail = line[match.start() : match.end() + 1]
                if re.match(r"\d{4}-\d{2}-\d{2}", tail):
                    continue
                self.add(
                    "error",
                    "hyphen-range",
                    doc.path,
                    i,
                    f"use an en dash in the range {match.group(0)}",
                )
            if re.search(r"(?<!-)--(?!-)", line):
                self.add(
                    "warning",
                    "double-hyphen",
                    doc.path,
                    i,
                    "use an em dash or en dash, not --",
                )

    def check_definitions(self, doc: Doc) -> None:
        if not doc.defs:
            return
        first_def = min(doc.defs.values())
        for i, line in enumerate(doc.lines, start=1):
            if i <= first_def or not line.strip():
                continue
            if DEF_RE.match(line):
                continue
            if line.startswith((" ", "\t")):
                continue
            self.add(
                "error",
                "content-after-notes",
                doc.path,
                i,
                "content appears after the footnote definitions",
            )
            break

        for key, start in doc.defs.items():
            if re.fullmatch(r"\d+", key):
                self.add(
                    "error",
                    "note-numeric-key",
                    doc.path,
                    start,
                    f"footnote key {key!r} is numeric; use a descriptive key",
                )
            prefix = expected_prefix(doc.path)
            if prefix and not key.startswith(prefix):
                self.add(
                    "warning",
                    "note-prefix",
                    doc.path,
                    start,
                    f"footnote key {key!r} does not start with {prefix!r}",
                )
            block = definition_block(doc.lines, start)
            body = block.split("]:", 1)[-1].lstrip()
            if re.search(r"\bibid\.?\b", block, re.IGNORECASE):
                self.add(
                    "error",
                    "note-ibid",
                    doc.path,
                    start,
                    "do not use ibid.; give the short citation",
                )
            for ref in REF_RE.finditer(block):
                self.add(
                    "error",
                    "note-nested-reference",
                    doc.path,
                    start,
                    f"definition for {key!r} contains a footnote reference",
                )
            if not body.startswith("Editorial check") and (
                "http" in block or "doi:" in block
            ):
                if "Used for:" not in block:
                    self.add(
                        "warning",
                        "note-used-for",
                        doc.path,
                        start,
                        f"citation note {key!r} has no 'Used for:' annotation",
                    )
                if re.search(
                    r"https?://(?:www\.)?example\.(?:com|org|net)\b",
                    block,
                    re.IGNORECASE,
                ):
                    self.add(
                        "warning",
                        "note-placeholder-url",
                        doc.path,
                        start,
                        f"citation note {key!r} uses an example URL",
                    )
            if re.search(
                r"\bAccessed\s+\[[^\]]*date[^\]]*\]", block, re.IGNORECASE
            ):
                self.add(
                    "warning",
                    "note-placeholder-date",
                    doc.path,
                    start,
                    f"citation note {key!r} has a placeholder access date",
                )

        common = set(doc.defs) & set(doc.refs)
        if not common:
            return
        # Rendered note numbering follows first reference; Pandoc controls that
        # order. Source-file definition order is not a requirement.

    def check_links(self, doc: Doc) -> None:
        for i, line in enumerate(doc.lines, start=1):
            if not line.strip() or doc.masked[i - 1].strip() == "":
                continue
            for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", line):
                if match.start() > 0 and line[match.start() - 1] == "!":
                    continue
                target = match.group(1).strip()
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                target = target.split()[0] if target else ""
                if not target or target.startswith(
                    ("http://", "https://", "mailto:", "tel:", "#")
                ):
                    continue
                self.stats.links += 1
                path_part, _, anchor = target.partition("#")
                path_part = unquote(path_part)
                if not path_part:
                    target_path = doc.path
                else:
                    target_path = (doc.path.parent / path_part).resolve()
                if not target_path.exists():
                    self.add(
                        "error",
                        "link-missing",
                        doc.path,
                        i,
                        f"link target does not exist: {target}",
                    )
                    continue
                if anchor:
                    self.check_anchor(doc, i, target_path, anchor, target)

    def check_anchor(
        self, doc: Doc, line: int, target_path: Path, anchor: str, target: str
    ) -> None:
        try:
            text = target_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return
        slugs = set()
        for heading_line in mask_document(text):
            match = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", heading_line)
            if match:
                slugs.add(slugify(match.group(1)))
        if anchor not in slugs:
            self.add(
                "warning",
                "link-anchor",
                doc.path,
                line,
                f"link anchor not found in target: {target}",
            )

    def visual_rows(self) -> list[dict[str, str]]:
        """Return the interior-visual register rows from visuals.md."""
        if self._visual_rows is not None:
            return self._visual_rows
        self._visual_rows = []
        path = self.root / "visuals.md"
        if not path.exists():
            return self._visual_rows
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        masked = mask_document(text)
        for table in parse_tables(lines, masked):
            header = [cell.lower() for cell in split_row(masked[table.start - 1])]
            try:
                id_index = header.index("id")
                asset_index = header.index("asset")
                status_index = header.index("status")
                alt_index = header.index("alt")
            except ValueError:
                continue
            for line, cells in table.rows:
                if len(cells) <= max(id_index, asset_index, status_index, alt_index):
                    continue
                self._visual_rows.append(
                    {
                        "id": cells[id_index].strip().strip("`"),
                        "asset": cells[asset_index].strip().strip("`"),
                        "status": cells[status_index].strip().strip("`"),
                        "alt": normalize_text(cells[alt_index]),
                        "line": str(line),
                    }
                )
        return self._visual_rows

    def load_visual_register(self) -> dict[str, dict[str, str]]:
        """Return asset path -> register fields from visuals.md."""
        if self._visual_register is not None:
            return self._visual_register
        self._visual_register = {}
        for row in self.visual_rows():
            asset = row.get("asset", "")
            if not asset or asset in ("—", "–", "-"):
                continue
            self._visual_register[asset] = row
        return self._visual_register

    def check_visual_promises(self, outline_text: str) -> None:
        """Compare visual IDs promised in the outline with the register."""
        rows = self.visual_rows()
        if not rows and not VISUAL_ID_RE.search(outline_text):
            return
        register_ids = {
            row.get("id", "")
            for row in rows
            if row.get("id", "") not in ("", "—", "–", "-")
        }
        outline_ids = set(VISUAL_ID_RE.findall(strip_code_for_links(outline_text)))
        outline = self.root / "outline.md"
        for visual_id in sorted(outline_ids - register_ids):
            line = next(
                (
                    i
                    for i, text_line in enumerate(outline_text.splitlines(), start=1)
                    if visual_id in text_line
                ),
                1,
            )
            self.add(
                "warning",
                "visual-promise-missing",
                outline,
                line,
                f"outline promises visual {visual_id!r} but visuals.md has no row",
            )
        for visual_id in sorted(register_ids - outline_ids):
            row = next(row for row in rows if row.get("id") == visual_id)
            self.add(
                "warning",
                "visual-not-in-outline",
                self.root / "visuals.md",
                int(row.get("line", "1")),
                f"visuals.md registers {visual_id!r} but the outline does not "
                "name it",
            )

    def check_images(self, doc: Doc) -> None:
        references = image_references(strip_code_for_links(doc.text))
        if not references:
            return
        register = self.load_visual_register()
        for reference in references:
            source = reference.src
            if source.startswith(("http://", "https://", "data:", "#")):
                continue
            local_source = source.split("#", 1)[0].split("?", 1)[0]
            target_path = (doc.path.parent / local_source).resolve()
            try:
                shown = target_path.relative_to(self.root).as_posix()
            except ValueError:
                shown = local_source
            if target_path.name == "cover.jpg" and target_path.parent.name == "images":
                self.add(
                    "error",
                    "cover-in-manuscript",
                    doc.path,
                    reference.line,
                    "the marketing cover must not be included in the manuscript",
                )
            if not target_path.exists():
                self.add(
                    "error",
                    "image-missing",
                    doc.path,
                    reference.line,
                    f"image target does not exist: {source}",
                )
            if reference.alt is None:
                self.add(
                    "warning",
                    "image-alt-missing",
                    doc.path,
                    reference.line,
                    "image has no alt attribute; use alt=\"\" only if decorative",
                )
                continue
            alt = normalize_text(reference.alt)
            if len(alt) > 140:
                self.add(
                    "warning",
                    "image-alt-length",
                    doc.path,
                    reference.line,
                    f"alt text is {len(alt)} characters; keep it to 140 or fewer",
                )
            if not alt:
                continue
            entry = register.get(shown) or register.get(local_source)
            if entry is None:
                self.add(
                    "warning",
                    "visual-not-registered",
                    doc.path,
                    reference.line,
                    f"image {shown} has no row in visuals.md",
                )
            else:
                registered_alt = normalize_text(entry.get("alt", ""))
                if registered_alt and registered_alt not in ("—", "–", "-"):
                    if registered_alt != alt:
                        self.add(
                            "warning",
                            "visual-alt-mismatch",
                            doc.path,
                            reference.line,
                            "manuscript alt text differs from the visual register",
                        )

    def check_visual_register(self) -> None:
        register = self.load_visual_register()
        if not register:
            return
        path = self.root / "visuals.md"
        for asset, entry in sorted(register.items()):
            status = entry.get("status", "").strip("`")
            if status not in ("produced", "verified"):
                continue
            target_path = (self.root / asset).resolve()
            if not target_path.exists():
                self.add(
                    "error",
                    "visual-asset-missing",
                    path,
                    int(entry.get("line", "1")),
                    f"register status is {status!r} but the asset does not exist: {asset}",
                )

    # -- cross-file checks -------------------------------------------------

    def check_notes(self, docs: list[Doc]) -> None:
        definitions: dict[str, list[tuple[Path, int]]] = defaultdict(list)
        references: dict[str, list[tuple[Path, int]]] = defaultdict(list)
        for doc in docs:
            for key, line in doc.defs.items():
                definitions[key].append((doc.path, line))
            for key, lines in doc.refs.items():
                for line in lines:
                    references[key].append((doc.path, line))
        for key, places in definitions.items():
            if len(places) > 1:
                path, line = places[1]
                first = places[0]
                self.add(
                    "error",
                    "note-duplicate-definition",
                    path,
                    line,
                    f"footnote {key!r} is already defined at "
                    f"{first[0].name}:{first[1]}",
                )
        for key, places in references.items():
            if key not in definitions:
                path, line = places[0]
                self.add(
                    "error",
                    "note-missing-definition",
                    path,
                    line,
                    f"footnote {key!r} has no definition",
                )
        for key, places in definitions.items():
            if key not in references:
                path, line = places[0]
                self.add(
                    "error",
                    "note-unused-definition",
                    path,
                    line,
                    f"footnote {key!r} is defined but never referenced",
                )

    def check_sources_heading(self, doc: Doc) -> None:
        # A dedicated back-matter works list is legitimate. The combined note
        # list rule applies to manuscript units that carry claim citations.
        if doc.path.parent.name == BACK and BACK_MATTER_RE.match(doc.path.name):
            kind = BACK_MATTER_RE.match(doc.path.name).group(2)
            if kind in WORKS_LIST_KINDS:
                return
        for i, line in enumerate(doc.masked, start=1):
            if re.match(
                r"^#{1,6}\s+(?:Sources|References|Bibliography|Works Cited)\s*$",
                line,
                re.IGNORECASE,
            ):
                self.add(
                    "error",
                    "separate-sources",
                    doc.path,
                    i,
                    "citations belong in the combined footnote list, not a separate list",
                )

    def check_outline(self, manifest: list[Path]) -> None:
        outline = self.root / "outline.md"
        if not outline.exists():
            self.add(
                "warning",
                "outline-missing",
                outline,
                1,
                "outline.md is missing; the book plan is required",
            )
            return
        text = outline.read_text(encoding="utf-8")
        links: dict[Path, int] = {}
        for line, target in local_links(text):
            path_part = unquote(target.partition("#")[0])
            if not path_part:
                continue
            target_path = (self.root / path_part).resolve()
            if path_part.startswith(
                (f"{FRONT}/", f"{BODY}/", f"{BACK}/")
            ) and target_path.suffix == ".md":
                links.setdefault(target_path, line)
            if not target_path.exists():
                self.add(
                    "warning",
                    "outline-link-missing",
                    outline,
                    line,
                    f"outline link target does not exist: {target}",
                )
        manifest_set = {path.resolve() for path in manifest}
        for path in manifest:
            if path.resolve() not in links:
                self.add(
                    "warning",
                    "outline-missing-entry",
                    path,
                    1,
                    "manuscript file is not linked from outline.md",
                )
        for target, line in sorted(links.items(), key=lambda item: str(item[0])):
            if target not in manifest_set:
                self.add(
                    "warning",
                    "outline-extra-entry",
                    outline,
                    line,
                    f"outline links to a file that is not in the manifest: "
                    f"{target.name}",
                )
        self.check_metadata_genre(text)
        self.check_visual_promises(text)

    def check_metadata_genre(self, outline_text: str) -> None:
        metadata = self.root / "metadata.yaml"
        if not metadata.exists():
            return
        text = metadata.read_text(encoding="utf-8")
        match = re.search(r"^genre:\s*(.+?)\s*$", text, re.MULTILINE)
        if not match:
            return
        genre = match.group(1).strip().strip("\"'")
        genre_slug = re.sub(r"[^a-z0-9]+", "-", genre.lower()).strip("-")
        references = [
            name
            for name in re.findall(
                r"docs/genres/([a-z0-9-]+)\.md",
                strip_code_for_links(outline_text),
            )
            if name != "readme"
        ]
        if not references or genre_slug in references:
            return
        line = text.count("\n", 0, match.start()) + 1
        self.add(
            "warning",
            "metadata-genre",
            metadata,
            line,
            f"genre {genre!r} does not match the outline genre document(s): "
            f"{', '.join(references)}",
        )

    def check_status(self, manifest: list[Path]) -> None:
        status = self.root / "status.md"
        if not status.exists():
            self.add(
                "warning",
                "status-missing",
                status,
                1,
                "status.md is missing; the current state record is required",
            )
            return
        text = status.read_text(encoding="utf-8")
        for line, target in local_links(text):
            path_part = unquote(target.partition("#")[0])
            if not path_part:
                continue
            if not (self.root / path_part).exists():
                self.add(
                    "warning",
                    "status-link-missing",
                    status,
                    line,
                    f"status link target does not exist: {target}",
                )
        for path in manifest:
            if not mentions_path(text, path, self.root):
                self.add(
                    "warning",
                    "status-missing-entry",
                    path,
                    1,
                    "manuscript file is not listed in status.md",
                )


def definition_block(lines: list[str], start: int) -> str:
    selected = [lines[start - 1]]
    n = start
    while n < len(lines):
        line = lines[n]
        if line.strip() and not line.startswith((" ", "\t")):
            break
        selected.append(line)
        n += 1
    return "\n".join(selected)


def slugify(text: str) -> str:
    text = re.sub(r"[`*_~\[\]()]", "", text)
    text = unicodedata.normalize("NFKD", text)
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s]+", "-", text).strip("-")
    return text


# ---------------------------------------------------------------------------
# Runner


def run(
    paths: list[Path] | None, root: Path, full_manifest: bool = False
) -> Checker:
    """Run the checker over explicit paths or the discovered manifest."""
    checker = Checker(root)
    discovered = paths is None
    if discovered:
        paths, manifest_issues = discover_manifest(root)
        for issue in manifest_issues:
            checker.add(issue.level, issue.code, issue.path, issue.line, issue.message)
        full_manifest = True

    docs: list[Doc] = []
    for path in paths or []:
        if not path.exists():
            checker.add("error", "file-missing", path, 1, "manuscript file is missing")
            continue
        docs.append(parse_document(path))
    for doc in docs:
        checker.check_doc(doc)
        checker.check_sources_heading(doc)
    checker.check_notes(docs)

    if full_manifest:
        if not discovered:
            found = {path.resolve() for path in paths or []}
            for path in manuscript_paths(root):
                if path.resolve() not in found:
                    checker.add(
                        "warning",
                        "file-extra",
                        path,
                        1,
                        "file is not part of the checked manifest",
                    )
        checker.check_outline(paths or [])
        checker.check_status(paths or [])
        checker.check_visual_register()
    return checker


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check the manuscript for structural, citation, table, link, and style problems.",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="manuscript files to check; default is the discovered manifest",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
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
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="print only errors and the summary",
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    try:
        root = resolve_book_root(root)
    except ValueError as error:
        parser.error(str(error))
    if args.paths:
        paths = [
            Path(p) if Path(p).is_absolute() else (root / p) for p in args.paths
        ]
        full_manifest = False
    else:
        paths = None
        full_manifest = True

    checker = run(paths, root, full_manifest)
    errors = [issue for issue in checker.issues if issue.level == "error"]
    warnings = [issue for issue in checker.issues if issue.level == "warning"]
    infos = [issue for issue in checker.issues if issue.level == "info"]
    failed = bool(errors) or (args.strict and bool(warnings))

    if args.json:
        payload = {
            "ok": not failed,
            "root": str(root),
            "stats": {
                "files": checker.stats.files,
                "words": checker.stats.words,
                "notes": checker.stats.notes,
                "tables": checker.stats.tables,
                "links": checker.stats.links,
            },
            "counts": {
                "errors": len(errors),
                "warnings": len(warnings),
                "info": len(infos),
            },
            "issues": [issue.as_dict(root) for issue in checker.issues],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        if not args.quiet:
            for issue in checker.issues:
                if issue.level == "info":
                    continue
                try:
                    shown = issue.path.relative_to(root)
                except ValueError:
                    shown = issue.path
                print(
                    f"{issue.level.upper()} {shown}:{issue.line}: "
                    f"[{issue.code}] {issue.message}"
                )
        if errors and not args.quiet:
            print()
        for issue in infos:
            if args.quiet:
                break
            try:
                shown = issue.path.relative_to(root)
            except ValueError:
                shown = issue.path
            print(f"INFO {shown}:{issue.line}: [{issue.code}] {issue.message}")
        print(
            f"{checker.stats.files} file{'s' if checker.stats.files != 1 else ''}, "
            f"{checker.stats.words:,} words, "
            f"{checker.stats.notes} notes, {checker.stats.tables} tables, "
            f"{checker.stats.links} local links; "
            f"{len(errors)} errors, {len(warnings)} warnings"
        )
        if failed:
            print("check_book: FAIL")
        else:
            print("check_book: OK")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
