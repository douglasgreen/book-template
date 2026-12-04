#!/usr/bin/env python3
"""Estimate a book's body words and text pages from its unit plan.

The estimate is a planning allowance, not a measured page count. It is
calibrated from one finished 50-chapter book and uses the same conventions as
the structural and budget checkers:

* **Body words** are prose, headings, table cells, table captions, and table
  source/notes lines. Image captions, image alt text, footnote definitions,
  link destinations, and fenced or inline code are excluded.
* **Text pages** are ``ceil(body words / words per page)`` per unit, plus a
  fixed front/back-matter allowance. Notes, images, image captions, and code
  are outside the measure.

The default plan is a mid-size book: 20 chapters at 18 pages (9,000 words)
each in five parts, a 1,000-word part introduction and a 500-word part
conclusion for each part, a 20-page (10,000-word) Introduction, three
15-page (7,500-word) appendices, and 10 front/back pages. A preface is outside
the default plan; add it only when specifically requested, with
``--preface-pages`` or ``--preface-words``. Named back matter such as a glossary
or bibliography is added with ``--back-matter``; an index is added only when
specifically requested.

Usage:
    python3 tools/estimate_book.py
    python3 tools/estimate_book.py --chapters 30 --parts 6 --appendices documents,chronology,guide
    python3 tools/estimate_book.py --back-matter glossary,bibliography
    python3 tools/estimate_book.py --target-pages 600 --appendices documents,chronology,guide
    python3 tools/estimate_book.py --json
    python3 tools/estimate_book.py --markdown
    python3 tools/estimate_book.py --types

Exit status is 0 for a successful estimate, 2 for invalid usage.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass

DEFAULT_MEASURE = 500
DEFAULT_CHAPTERS = 20
DEFAULT_CHAPTER_PAGES = 18.0
DEFAULT_INTRODUCTION_PAGES = 20.0
DEFAULT_PREFACE_PAGES = 0.0
DEFAULT_PART_INTRODUCTION_PAGES = 2.0
DEFAULT_PART_CONCLUSION_PAGES = 1.0
DEFAULT_APPENDIX_PAGES = 15.0
DEFAULT_APPENDIX_WORDS = 7500
DEFAULT_BACK_MATTER_PAGES = 4.0
DEFAULT_BACK_MATTER_WORDS = 2000
DEFAULT_FRONT_PAGES = 10
DEFAULT_APPENDICES = "3"
DEFAULT_BACK_MATTER = "none"
MAX_CHAPTERS = 50
MAX_PARTS = 12
CHAPTERS_PER_PART = 4

RANGES = {
    "chapter_words": (7100, 10800),
    "introduction_words": (7900, 11800),
}


@dataclass(frozen=True)
class AppendixType:
    key: str
    label: str
    words: int
    calibrated: bool
    note: str


# Calibrated types come from the source book's finished or outlined appendices.
# The other types are planning defaults, not empirical estimates. Words are the
# primary value; pages are derived from the current words-per-page measure.
APPENDIX_TYPES: dict[str, AppendixType] = {
    "documents": AppendixType(
        "documents",
        "Documents anthology",
        15200,
        True,
        "Excerpts with headnotes and source notes.",
    ),
    "tables": AppendixType(
        "tables",
        "Data tables",
        11700,
        True,
        "Dense tables; a typeset proof may exceed the 500-word allowance.",
    ),
    "guide": AppendixType(
        "guide",
        "Historiography",
        6750,
        True,
        "Annotated essay on interpretations and sources.",
    ),
    "chronology": AppendixType(
        "chronology",
        "Chronology",
        3500,
        True,
        "Dated entries with event, place, and source.",
    ),
    "maps": AppendixType(
        "maps",
        "Maps and gazetteer",
        2750,
        True,
        "Gazetteer text; map plates are outside the text-page count.",
    ),
    "methodology": AppendixType(
        "methodology",
        "Methodology",
        6000,
        False,
        "Inclusion rules, transformations, and checks.",
    ),
    "exercises": AppendixType(
        "exercises",
        "Exercises and answer key",
        6000,
        False,
        "Scale with the exercise count; an answer key can double the space.",
    ),
    "generic": AppendixType(
        "generic",
        "Generic appendix",
        DEFAULT_APPENDIX_WORDS,
        False,
        "The formula default when the type is unknown.",
    ),
}

ALIASES = {
    "docs": "documents",
    "document": "documents",
    "table": "tables",
    "data": "tables",
    "data-tables": "tables",
    "datatables": "tables",
    "historiography": "guide",
    "map": "maps",
    "gazetteer": "maps",
    "methods": "methodology",
    "method": "methodology",
    "exercise": "exercises",
    "answer-key": "exercises",
    "other": "generic",
    "default": "generic",
}


@dataclass(frozen=True)
class BackMatterType:
    key: str
    label: str
    words: int
    note: str


BACK_MATTER_TYPES: dict[str, BackMatterType] = {
    "afterword": BackMatterType(
        "afterword",
        "Afterword",
        1000,
        "A short closing essay after the main text.",
    ),
    "glossary": BackMatterType(
        "glossary",
        "Glossary",
        3000,
        "Term list; scale with the number of terms.",
    ),
    "bibliography": BackMatterType(
        "bibliography",
        "Bibliography",
        2000,
        "Works list; scale with the number of entries.",
    ),
    "references": BackMatterType(
        "references",
        "References",
        2000,
        "Works list; scale with the number of entries.",
    ),
    "further-reading": BackMatterType(
        "further-reading",
        "Further reading",
        3000,
        "Annotated works list; scale with the number of entries.",
    ),
    "index": BackMatterType(
        "index",
        "HTML index",
        3000,
        "Curated entries and links; no page numbers.",
    ),
    "generic": BackMatterType(
        "generic",
        "Generic back matter",
        DEFAULT_BACK_MATTER_WORDS,
        "The default for an unqualified named back-matter file.",
    ),
}

BACK_MATTER_ALIASES = {
    "afterwards": "afterword",
    "terms": "glossary",
    "works-cited": "bibliography",
    "works": "bibliography",
    "reading": "further-reading",
    "furtherreading": "further-reading",
    "html-index": "index",
    "other": "generic",
    "default": "generic",
}


@dataclass
class Appendix:
    key: str
    label: str
    words: int
    pages: int
    calibrated: bool
    note: str


@dataclass
class BackMatter:
    key: str
    label: str
    words: int
    pages: int
    note: str


@dataclass
class Estimate:
    measure: int
    front_pages: int
    preface_words: int
    preface_pages: int
    introduction_words: int
    introduction_pages: int
    parts: int
    part_introduction_words: int
    part_introduction_pages: int
    part_conclusion_words: int
    part_conclusion_pages: int
    chapters: int
    chapter_words: int
    chapter_pages: int
    appendices: list[Appendix]
    back_matter: list[BackMatter]
    target: dict | None = None

    @property
    def appendix_words(self) -> int:
        return sum(appendix.words for appendix in self.appendices)

    @property
    def appendix_pages(self) -> int:
        return sum(appendix.pages for appendix in self.appendices)

    @property
    def part_introduction_total_words(self) -> int:
        return self.parts * self.part_introduction_words

    @property
    def part_introduction_total_pages(self) -> int:
        return self.parts * self.part_introduction_pages

    @property
    def part_conclusion_total_words(self) -> int:
        return self.parts * self.part_conclusion_words

    @property
    def part_conclusion_total_pages(self) -> int:
        return self.parts * self.part_conclusion_pages

    @property
    def chapter_total_words(self) -> int:
        return self.chapters * self.chapter_words

    @property
    def chapter_total_pages(self) -> int:
        return self.chapters * self.chapter_pages

    @property
    def back_matter_words(self) -> int:
        return sum(item.words for item in self.back_matter)

    @property
    def back_matter_pages(self) -> int:
        return sum(item.pages for item in self.back_matter)

    @property
    def total_words(self) -> int:
        return (
            self.preface_words
            + self.introduction_words
            + self.part_introduction_total_words
            + self.part_conclusion_total_words
            + self.chapter_total_words
            + self.appendix_words
            + self.back_matter_words
        )

    @property
    def total_pages(self) -> int:
        return (
            self.front_pages
            + self.preface_pages
            + self.introduction_pages
            + self.part_introduction_total_pages
            + self.part_conclusion_total_pages
            + self.chapter_total_pages
            + self.appendix_pages
            + self.back_matter_pages
        )


def pages_for(words: int, measure: int) -> int:
    """Return the text-page allowance for a word count."""
    if words <= 0:
        return 0
    return math.ceil(words / measure)


def page_label(count: int) -> str:
    """Return 'page' or 'pages' for display."""
    return "page" if count == 1 else "pages"


def words_for_pages(pages: float, measure: int) -> int:
    """Return the body words represented by a page allowance."""
    return math.floor(pages * measure + 0.5)


def half_up(value: float) -> int:
    """Round a positive value to the nearest whole number, half up."""
    return math.floor(value + 0.5)


def page_range(words_range: tuple[int, int], measure: int) -> tuple[int, int]:
    """Convert a word range to a page range at the current measure."""
    return (
        half_up(words_range[0] / measure),
        half_up(words_range[1] / measure),
    )


def positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def nonnegative_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be zero or greater")
    return parsed


def positive_float(value: str) -> float:
    try:
        parsed = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a number") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def nonnegative_float(value: str) -> float:
    try:
        parsed = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a number") from exc
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be zero or greater")
    return parsed


def normalize_type_name(name: str) -> str:
    return re.sub(r"[\s_]+", "-", name.strip().lower())


def resolve_type(name: str) -> AppendixType | None:
    key = normalize_type_name(name)
    key = ALIASES.get(key, key)
    return APPENDIX_TYPES.get(key)


def make_appendix(key: str, words: int, measure: int) -> Appendix:
    template = APPENDIX_TYPES[key]
    return Appendix(
        key=template.key,
        label=template.label,
        words=words,
        pages=pages_for(words, measure),
        calibrated=template.calibrated,
        note=template.note,
    )


def build_appendix_list(
    spec: str,
    measure: int,
    page_override: float | None,
    word_override: int | None,
) -> list[Appendix]:
    """Build the appendix list from a comma-separated type or count spec.

    Accepted forms:
      ``3``                              three generic appendices
      ``documents,chronology,guide``     one appendix of each type
      ``documents:31,chronology:7``      explicit page allowances
      ``none`` or ``0``                  no appendices
    """
    items = [item.strip() for item in spec.split(",") if item.strip()]
    if not items or (len(items) == 1 and items[0].lower() in {"none", "0"}):
        return []

    if len(items) == 1 and items[0].isdigit():
        count = int(items[0])
        if count == 0:
            return []
        if word_override is not None:
            words = word_override
        elif page_override is not None:
            words = words_for_pages(page_override, measure)
        else:
            words = APPENDIX_TYPES["generic"].words
        return [make_appendix("generic", words, measure) for _ in range(count)]

    appendices: list[Appendix] = []
    for item in items:
        name, separator, page_text = item.partition(":")
        template = resolve_type(name)
        if template is None:
            known = ", ".join(sorted(APPENDIX_TYPES))
            raise ValueError(
                f"unknown appendix type {name!r}; choose from {known}"
            )
        if separator:
            if word_override is not None:
                raise ValueError(
                    "use either --appendix-words or an explicit "
                    "'type:pages' value, not both"
                )
            try:
                pages = positive_float(page_text)
            except argparse.ArgumentTypeError as exc:
                raise ValueError(
                    f"invalid page allowance for {name!r}: {exc}"
                ) from exc
            words = words_for_pages(pages, measure)
        elif word_override is not None:
            words = word_override
        elif page_override is not None:
            words = words_for_pages(page_override, measure)
        else:
            words = template.words
        appendices.append(make_appendix(template.key, words, measure))
    return appendices


def resolve_back_matter_type(name: str) -> BackMatterType | None:
    key = normalize_type_name(name)
    key = BACK_MATTER_ALIASES.get(key, key)
    return BACK_MATTER_TYPES.get(key)


def make_back_matter(key: str, words: int, measure: int) -> BackMatter:
    template = BACK_MATTER_TYPES[key]
    return BackMatter(
        key=template.key,
        label=template.label,
        words=words,
        pages=pages_for(words, measure),
        note=template.note,
    )


def build_back_matter_list(
    spec: str,
    measure: int,
    page_override: float | None,
    word_override: int | None,
) -> list[BackMatter]:
    """Build the named back-matter list from a comma-separated type spec."""
    items = [item.strip() for item in spec.split(",") if item.strip()]
    if not items or (len(items) == 1 and items[0].lower() in {"none", "0"}):
        return []

    if len(items) == 1 and items[0].isdigit():
        count = int(items[0])
        if count == 0:
            return []
        if word_override is not None:
            words = word_override
        elif page_override is not None:
            words = words_for_pages(page_override, measure)
        else:
            words = BACK_MATTER_TYPES["generic"].words
        return [make_back_matter("generic", words, measure) for _ in range(count)]

    result: list[BackMatter] = []
    seen_works_list: str | None = None
    works_lists = {"bibliography", "references", "further-reading"}
    for item in items:
        name, separator, page_text = item.partition(":")
        template = resolve_back_matter_type(name)
        if template is None:
            known = ", ".join(sorted(BACK_MATTER_TYPES))
            raise ValueError(
                f"unknown back-matter type {name!r}; choose from {known}"
            )
        if template.key in works_lists:
            if seen_works_list is not None:
                raise ValueError(
                    "choose one works list: bibliography, references, or "
                    f"further-reading; found {seen_works_list} and "
                    f"{template.key}"
                )
            seen_works_list = template.key
        if separator:
            if word_override is not None:
                raise ValueError(
                    "use either --back-matter-words or an explicit "
                    "'type:pages' value, not both"
                )
            try:
                pages = positive_float(page_text)
            except argparse.ArgumentTypeError as exc:
                raise ValueError(
                    f"invalid page allowance for {name!r}: {exc}"
                ) from exc
            words = words_for_pages(pages, measure)
        elif word_override is not None:
            words = word_override
        elif page_override is not None:
            words = words_for_pages(page_override, measure)
        else:
            words = template.words
        result.append(make_back_matter(template.key, words, measure))
    return result


def auto_parts(chapters: int) -> int:
    """Return a balanced part count for a chapter count."""
    if chapters <= 0:
        return 1
    return min(MAX_PARTS, max(1, math.ceil(chapters / CHAPTERS_PER_PART)))


def resolve_unit(
    pages: float | None,
    words: int | None,
    measure: int,
    default_pages: float,
) -> tuple[int, int]:
    """Return (words, pages) for the Introduction or a chapter."""
    if words is not None:
        return words, pages_for(words, measure)
    chosen_pages = default_pages if pages is None else pages
    chosen_words = words_for_pages(chosen_pages, measure)
    return chosen_words, pages_for(chosen_words, measure)


def build_estimate(args: argparse.Namespace) -> Estimate:
    measure = args.words_per_page
    preface_words, preface_pages = resolve_unit(
        args.preface_pages,
        args.preface_words,
        measure,
        DEFAULT_PREFACE_PAGES,
    )
    introduction_words, introduction_pages = resolve_unit(
        args.introduction_pages,
        args.introduction_words,
        measure,
        DEFAULT_INTRODUCTION_PAGES,
    )
    part_introduction_words, part_introduction_pages = resolve_unit(
        args.part_introduction_pages,
        args.part_introduction_words,
        measure,
        DEFAULT_PART_INTRODUCTION_PAGES,
    )
    part_conclusion_words, part_conclusion_pages = resolve_unit(
        args.part_conclusion_pages,
        args.part_conclusion_words,
        measure,
        DEFAULT_PART_CONCLUSION_PAGES,
    )
    chapter_words, chapter_pages = resolve_unit(
        args.chapter_pages,
        args.chapter_words,
        measure,
        DEFAULT_CHAPTER_PAGES,
    )
    appendices = build_appendix_list(
        args.appendices,
        measure,
        args.appendix_pages,
        args.appendix_words,
    )
    back_matter = build_back_matter_list(
        args.back_matter,
        measure,
        args.back_matter_pages,
        args.back_matter_words,
    )

    fixed_pages = (
        args.front_matter_pages
        + preface_pages
        + introduction_pages
        + sum(appendix.pages for appendix in appendices)
        + sum(item.pages for item in back_matter)
    )
    framing_per_part = part_introduction_pages + part_conclusion_pages

    def total_for(chapter_count: int, part_count: int) -> int:
        return (
            fixed_pages
            + framing_per_part * part_count
            + chapter_pages * chapter_count
        )

    if args.target_pages is not None:
        if args.chapters is not None:
            raise ValueError("use either --chapters or --target-pages, not both")
        if args.parts is not None:
            fixed_with_parts = fixed_pages + framing_per_part * args.parts
            if args.target_pages <= fixed_with_parts:
                raise ValueError(
                    f"--target-pages {args.target_pages:g} is at or below the "
                    f"fixed allowance of {fixed_with_parts} pages"
                )
            raw_chapters = (
                args.target_pages - fixed_with_parts
            ) / chapter_pages
            chapters = half_up(raw_chapters)
            parts = args.parts
        else:
            minimum_pages = total_for(1, 1)
            if args.target_pages < minimum_pages:
                raise ValueError(
                    f"--target-pages {args.target_pages:g} is below the "
                    f"minimum allowance of {minimum_pages} pages for one "
                    "chapter in one part"
                )
            candidates = []
            for chapter_count in range(1, MAX_CHAPTERS + 1):
                part_count = auto_parts(chapter_count)
                pages = total_for(chapter_count, part_count)
                candidates.append(
                    (abs(pages - args.target_pages), chapter_count, part_count)
                )
            _, chapters, parts = min(candidates)
            raw_chapters = (
                args.target_pages - fixed_pages - framing_per_part * parts
            ) / chapter_pages
        if chapters < 1:
            raise ValueError(
                "the target allows no chapters; lower the fixed allowance"
            )
    else:
        chapters = DEFAULT_CHAPTERS if args.chapters is None else args.chapters
        if chapters < 1:
            raise ValueError("a book needs at least one chapter")
        if chapters > MAX_CHAPTERS:
            raise ValueError(
                f"--chapters {chapters} exceeds the maximum of {MAX_CHAPTERS}"
            )
        parts = auto_parts(chapters) if args.parts is None else args.parts

    if chapters < 1 or chapters > MAX_CHAPTERS:
        raise ValueError(
            f"chapter count {chapters} is outside the supported range "
            f"1–{MAX_CHAPTERS}"
        )
    if parts < 1 or parts > MAX_PARTS:
        raise ValueError(
            f"part count {parts} is outside the supported range 1–{MAX_PARTS}"
        )
    if parts > chapters:
        raise ValueError(
            f"{parts} parts cannot contain {chapters} chapters; each part "
            "needs at least one chapter"
        )

    estimate = Estimate(
        measure=measure,
        front_pages=args.front_matter_pages,
        preface_words=preface_words,
        preface_pages=preface_pages,
        introduction_words=introduction_words,
        introduction_pages=introduction_pages,
        parts=parts,
        part_introduction_words=part_introduction_words,
        part_introduction_pages=part_introduction_pages,
        part_conclusion_words=part_conclusion_words,
        part_conclusion_pages=part_conclusion_pages,
        chapters=chapters,
        chapter_words=chapter_words,
        chapter_pages=chapter_pages,
        appendices=appendices,
        back_matter=back_matter,
    )

    if args.target_pages is not None:
        target_pages = args.target_pages
        if target_pages.is_integer():
            target_pages = int(target_pages)
        estimate.target = {
            "pages": target_pages,
            "chapters": chapters,
            "parts": parts,
            "estimate_pages": estimate.total_pages,
            "raw_chapters": round(raw_chapters, 3),
        }
    return estimate


def format_types(measure: int) -> str:
    lines = [
        f"Appendix type menu (pages at {measure:,} words per text page)",
        "",
        "Calibrated from the source book",
    ]
    for template in APPENDIX_TYPES.values():
        if template.calibrated:
            lines.append(
                f"  {template.key:<12} {template.label:<34} "
                f"{pages_for(template.words, measure):>3} pages  "
                f"{template.words:>6,} words"
            )
    lines.extend(["", "Planning defaults, not calibrated"])
    for template in APPENDIX_TYPES.values():
        if not template.calibrated:
            lines.append(
                f"  {template.key:<12} {template.label:<34} "
                f"{pages_for(template.words, measure):>3} pages  "
                f"{template.words:>6,} words"
            )
    lines.extend(
        [
            "",
            "Use --appendices documents,chronology,guide for typed appendices,",
            "or --appendices 3 for three generic appendices. Add :pages to a",
            "type for a custom allowance, for example documents:25.",
            "",
            "Tables: budget by rows, cells, and a layout proof, not by words alone.",
            "Maps: the allowance is gazetteer text; map plates are outside it.",
            "",
            f"Named back matter (pages at {measure:,} words per text page)",
            "",
        ]
    )
    for template in BACK_MATTER_TYPES.values():
        lines.append(
            f"  {template.key:<16} {template.label:<28} "
            f"{pages_for(template.words, measure):>3} pages  "
            f"{template.words:>6,} words"
        )
    lines.extend(
        [
            "",
            "Use --back-matter glossary,bibliography for named back matter,",
            "or --back-matter none. Choose at most one of bibliography,",
            "references, and further-reading.",
        ]
    )
    return "\n".join(lines)


def format_text(estimate: Estimate) -> str:
    target = estimate.target
    chapter_low, chapter_high = page_range(
        RANGES["chapter_words"], estimate.measure
    )
    intro_low, intro_high = page_range(
        RANGES["introduction_words"], estimate.measure
    )
    lines = [
        "Book sizing estimate",
        "====================",
        "",
        "Assumptions",
        f"  Measure: {estimate.measure:,} body words per text page",
        f"  Front/back matter: {estimate.front_pages} pages (no body words)",
    ]
    if estimate.preface_pages or estimate.preface_words:
        lines.append(
            f"  Preface: {estimate.preface_pages} pages, "
            f"{estimate.preface_words:,} words"
        )
    lines.extend(
        [
            f"  Introduction: {estimate.introduction_pages} pages, "
            f"{estimate.introduction_words:,} words",
            f"  Parts: {estimate.parts}",
            f"    introductions: {estimate.part_introduction_total_pages} "
            f"{page_label(estimate.part_introduction_total_pages)}, "
            f"{estimate.part_introduction_total_words:,} words",
            f"    conclusions: {estimate.part_conclusion_total_pages} "
            f"{page_label(estimate.part_conclusion_total_pages)}, "
            f"{estimate.part_conclusion_total_words:,} words",
            f"  Chapters: {estimate.chapters} × {estimate.chapter_pages} "
            f"{page_label(estimate.chapter_pages)} = "
            f"{estimate.chapter_total_pages:,} pages, "
            f"{estimate.chapter_total_words:,} words",
        ]
    )
    if estimate.appendices:
        lines.append(f"  Appendices: {len(estimate.appendices)}")
        for appendix in estimate.appendices:
            lines.append(
                f"    {appendix.key:<12} {appendix.label:<34} "
                f"{appendix.pages:>3} {page_label(appendix.pages)}, "
                f"{appendix.words:>6,} words"
            )
        lines.append(
            f"    {'subtotal':<12} {'':<34} "
            f"{estimate.appendix_pages:>3} "
            f"{page_label(estimate.appendix_pages)}, "
            f"{estimate.appendix_words:>6,} words"
        )
    else:
        lines.append("  Appendices: none")
    if estimate.back_matter:
        lines.append(f"  Named back matter: {len(estimate.back_matter)}")
        for item in estimate.back_matter:
            lines.append(
                f"    {item.key:<16} {item.label:<28} "
                f"{item.pages:>3} {page_label(item.pages)}, "
                f"{item.words:>6,} words"
            )
        lines.append(
            f"    {'subtotal':<16} {'':<28} "
            f"{estimate.back_matter_pages:>3} "
            f"{page_label(estimate.back_matter_pages)}, "
            f"{estimate.back_matter_words:>6,} words"
        )
    else:
        lines.append("  Named back matter: none")

    lines.extend(
        [
            "",
            "Estimate",
            f"  Text pages: {estimate.total_pages:,}",
            f"  Body words: {estimate.total_words:,}",
            "  Text pages exclude notes, images, image captions, and code.",
            "",
            "Planning ranges from the source book",
            f"  Chapter: 7,100–10,800 words ({chapter_low}–{chapter_high} pages) each; 95% prediction interval.",
            "  Chapter target: actual output was 0.971 ± 0.016 of a fixed target; add about 3% to meet the allowance.",
            f"  Introduction: 7,900–11,800 words ({intro_low}–{intro_high} pages); one observation, planning assumption.",
            "  Part introduction: 500–1,500 words; 1,000-word planning default.",
            "  Part conclusion: 300–800 words; 500-word planning default.",
            "  Appendix: type-dependent; no pooled interval.",
        ]
    )
    if target:
        lines.extend(
            [
                "",
                f"Target: {target['pages']:,} pages",
                f"  {target['chapters']} chapters in {target['parts']} parts gives "
                f"{target['estimate_pages']:,} pages (nearest to the target).",
            ]
        )
    return "\n".join(lines)


def format_markdown(estimate: Estimate) -> str:
    chapter_label = "chapter" if estimate.chapters == 1 else "chapters"
    part_label = "part" if estimate.parts == 1 else "parts"
    lines = [
        "| Component | Words | Text pages | Notes |",
        "|---|---:|---:|---|",
    ]
    if estimate.preface_pages or estimate.preface_words:
        lines.append(
            f"| Preface | {estimate.preface_words:,} | "
            f"{estimate.preface_pages} | Only if specifically requested. |"
        )
    lines.extend(
        [
            f"| Introduction | {estimate.introduction_words:,} | "
            f"{estimate.introduction_pages} | Sizing estimate. |",
        ]
    )
    if estimate.part_introduction_pages or estimate.part_introduction_words:
        lines.append(
            f"| Part introductions | {estimate.part_introduction_total_words:,} | "
            f"{estimate.part_introduction_total_pages} | "
            f"{estimate.parts} {part_label} × "
            f"{estimate.part_introduction_pages} "
            f"{page_label(estimate.part_introduction_pages)}. |"
        )
    if estimate.part_conclusion_pages or estimate.part_conclusion_words:
        lines.append(
            f"| Part conclusions | {estimate.part_conclusion_total_words:,} | "
            f"{estimate.part_conclusion_total_pages} | "
            f"{estimate.parts} {part_label} × "
            f"{estimate.part_conclusion_pages} "
            f"{page_label(estimate.part_conclusion_pages)}. |"
        )
    lines.append(
        f"| Chapters | {estimate.chapter_total_words:,} | "
        f"{estimate.chapter_total_pages} | {estimate.chapters} "
        f"{chapter_label} × {estimate.chapter_pages} "
        f"{page_label(estimate.chapter_pages)}. |"
    )
    if estimate.appendices:
        detail = ", ".join(
            f"{appendix.key} ({appendix.pages})"
            for appendix in estimate.appendices
        )
        lines.append(
            f"| Appendices | {estimate.appendix_words:,} | "
            f"{estimate.appendix_pages} | {detail}. |"
        )
    if estimate.back_matter:
        detail = ", ".join(
            f"{item.key} ({item.pages})" for item in estimate.back_matter
        )
        lines.append(
            f"| Back matter | {estimate.back_matter_words:,} | "
            f"{estimate.back_matter_pages} | {detail}. |"
        )
    lines.append(
        f"| Front/back matter | — | {estimate.front_pages} | "
        "Fixed allowance; generated pages. |"
    )
    lines.append(
        f"| **Total** | **{estimate.total_words:,}** | "
        f"**{estimate.total_pages:,}** | "
        "Text pages exclude notes, images, and captions. |"
    )
    return "\n".join(lines)


def as_dict(estimate: Estimate) -> dict:
    target = estimate.target
    return {
        "ok": True,
        "measure": estimate.measure,
        "assumptions": {
            "words_per_page": estimate.measure,
            "front_matter_pages": estimate.front_pages,
            "preface": {
                "words": estimate.preface_words,
                "pages": estimate.preface_pages,
            },
            "introduction": {
                "words": estimate.introduction_words,
                "pages": estimate.introduction_pages,
            },
            "parts": {
                "count": estimate.parts,
                "introduction": {
                    "words": estimate.part_introduction_words,
                    "pages": estimate.part_introduction_pages,
                },
                "conclusion": {
                    "words": estimate.part_conclusion_words,
                    "pages": estimate.part_conclusion_pages,
                },
            },
            "chapter": {
                "count": estimate.chapters,
                "pages": estimate.chapter_pages,
                "words": estimate.chapter_words,
            },
            "appendices": [
                {
                    "type": appendix.key,
                    "label": appendix.label,
                    "words": appendix.words,
                    "pages": appendix.pages,
                    "calibrated": appendix.calibrated,
                    "note": appendix.note,
                }
                for appendix in estimate.appendices
            ],
            "appendix_total": {
                "words": estimate.appendix_words,
                "pages": estimate.appendix_pages,
            },
            "back_matter": [
                {
                    "type": item.key,
                    "label": item.label,
                    "words": item.words,
                    "pages": item.pages,
                    "note": item.note,
                }
                for item in estimate.back_matter
            ],
            "back_matter_total": {
                "words": estimate.back_matter_words,
                "pages": estimate.back_matter_pages,
            },
        },
        "estimate": {
            "text_pages": estimate.total_pages,
            "body_words": estimate.total_words,
            "preface_pages": estimate.preface_pages,
            "introduction_pages": estimate.introduction_pages,
            "part_introduction_pages": estimate.part_introduction_total_pages,
            "part_conclusion_pages": estimate.part_conclusion_total_pages,
            "chapter_pages_each": estimate.chapter_pages,
            "chapter_total_pages": estimate.chapter_total_pages,
            "appendix_total_pages": estimate.appendix_pages,
            "back_matter_total_pages": estimate.back_matter_pages,
            "front_matter_pages": estimate.front_pages,
        },
        "ranges": {
            "chapter_words": list(RANGES["chapter_words"]),
            "chapter_pages": list(
                page_range(RANGES["chapter_words"], estimate.measure)
            ),
            "introduction_words": list(RANGES["introduction_words"]),
            "introduction_pages": list(
                page_range(RANGES["introduction_words"], estimate.measure)
            ),
            "chapter_target_ratio": {"mean": 0.971, "sd": 0.016},
            "appendix": "type-dependent; no pooled interval",
        },
        "target": target,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Estimate body words and text pages from a chapter and appendix plan."
        )
    )
    parser.add_argument(
        "--chapters",
        type=nonnegative_int,
        default=None,
        help=(
            f"number of chapters, 1–{MAX_CHAPTERS} "
            f"(default: {DEFAULT_CHAPTERS})"
        ),
    )
    parser.add_argument(
        "--parts",
        type=positive_int,
        default=None,
        help=(
            "number of body parts, 1–12 (default: about one part per four "
            "chapters)"
        ),
    )
    chapter_group = parser.add_mutually_exclusive_group()
    chapter_group.add_argument(
        "--chapter-pages",
        type=positive_float,
        default=None,
        help=(
            "text-page allowance per chapter "
            f"(default: {DEFAULT_CHAPTER_PAGES:g})"
        ),
    )
    chapter_group.add_argument(
        "--chapter-words",
        type=positive_int,
        default=None,
        help="body words per chapter; pages are derived from the measure",
    )
    preface_group = parser.add_mutually_exclusive_group()
    preface_group.add_argument(
        "--preface-pages",
        type=nonnegative_float,
        default=None,
        help=(
            "requested preface text-page allowance; use 0 or omit for none "
            f"(default: {DEFAULT_PREFACE_PAGES:g})"
        ),
    )
    preface_group.add_argument(
        "--preface-words",
        type=nonnegative_int,
        default=None,
        help="requested preface body words; pages are derived from the measure",
    )
    part_introduction_group = parser.add_mutually_exclusive_group()
    part_introduction_group.add_argument(
        "--part-introduction-pages",
        type=nonnegative_float,
        default=None,
        help=(
            "text-page allowance per part introduction; use 0 for none "
            f"(default: {DEFAULT_PART_INTRODUCTION_PAGES:g})"
        ),
    )
    part_introduction_group.add_argument(
        "--part-introduction-words",
        type=nonnegative_int,
        default=None,
        help="body words per part introduction; pages are derived",
    )
    part_conclusion_group = parser.add_mutually_exclusive_group()
    part_conclusion_group.add_argument(
        "--part-conclusion-pages",
        type=nonnegative_float,
        default=None,
        help=(
            "text-page allowance per part conclusion; use 0 for none "
            f"(default: {DEFAULT_PART_CONCLUSION_PAGES:g})"
        ),
    )
    part_conclusion_group.add_argument(
        "--part-conclusion-words",
        type=nonnegative_int,
        default=None,
        help="body words per part conclusion; pages are derived",
    )
    introduction_group = parser.add_mutually_exclusive_group()
    introduction_group.add_argument(
        "--introduction-pages",
        type=positive_float,
        default=None,
        help=(
            "text-page allowance for the Introduction "
            f"(default: {DEFAULT_INTRODUCTION_PAGES:g})"
        ),
    )
    introduction_group.add_argument(
        "--introduction-words",
        type=positive_int,
        default=None,
        help="body words for the Introduction; pages are derived from the measure",
    )
    parser.add_argument(
        "--appendices",
        default=DEFAULT_APPENDICES,
        help=(
            "comma-separated appendix types, a count, or 'none' "
            f"(default: {DEFAULT_APPENDICES} generic appendices); "
            "types may carry an explicit page allowance, such as documents:25"
        ),
    )
    appendix_group = parser.add_mutually_exclusive_group()
    appendix_group.add_argument(
        "--appendix-pages",
        type=positive_float,
        default=None,
        help=(
            "uniform text-page allowance for unqualified appendix types "
            f"(generic: {DEFAULT_APPENDIX_PAGES:g} pages at "
            f"{DEFAULT_MEASURE} words/page)"
        ),
    )
    appendix_group.add_argument(
        "--appendix-words",
        type=positive_int,
        default=None,
        help=(
            "uniform body words for unqualified appendix types "
            f"(generic default: {DEFAULT_APPENDIX_WORDS:,})"
        ),
    )
    parser.add_argument(
        "--back-matter",
        default=DEFAULT_BACK_MATTER,
        help=(
            "comma-separated named back-matter types, a count, or 'none' "
            f"(default: {DEFAULT_BACK_MATTER}); types may carry an explicit "
            "page allowance, such as glossary:8"
        ),
    )
    back_matter_group = parser.add_mutually_exclusive_group()
    back_matter_group.add_argument(
        "--back-matter-pages",
        type=positive_float,
        default=None,
        help=(
            "uniform text-page allowance for unqualified back-matter types "
            f"(generic: {DEFAULT_BACK_MATTER_PAGES:g} pages at "
            f"{DEFAULT_MEASURE} words/page)"
        ),
    )
    back_matter_group.add_argument(
        "--back-matter-words",
        type=positive_int,
        default=None,
        help=(
            "uniform body words for unqualified back-matter types "
            f"(generic default: {DEFAULT_BACK_MATTER_WORDS:,})"
        ),
    )
    parser.add_argument(
        "--front-matter-pages",
        type=nonnegative_int,
        default=DEFAULT_FRONT_PAGES,
        help=(
            "fixed front/back-matter allowance with no body words "
            f"(default: {DEFAULT_FRONT_PAGES})"
        ),
    )
    parser.add_argument(
        "--words-per-page",
        type=positive_int,
        default=DEFAULT_MEASURE,
        help=f"body words per text page (default: {DEFAULT_MEASURE})",
    )
    parser.add_argument(
        "--target-pages",
        type=positive_float,
        default=None,
        help="solve for the chapter count that comes nearest this page target",
    )
    output_group = parser.add_mutually_exclusive_group()
    output_group.add_argument(
        "--json",
        action="store_true",
        help="emit a machine-readable report",
    )
    output_group.add_argument(
        "--markdown",
        action="store_true",
        help="emit an outline-ready Component/Words/Text pages table",
    )
    parser.add_argument(
        "--types",
        action="store_true",
        help="print the appendix type menu and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.types:
        print(format_types(args.words_per_page))
        return 0
    try:
        estimate = build_estimate(args)
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(as_dict(estimate), indent=2, ensure_ascii=False))
    elif args.markdown:
        print(format_markdown(estimate))
    else:
        print(format_text(estimate))
    return 0


if __name__ == "__main__":
    sys.exit(main())
