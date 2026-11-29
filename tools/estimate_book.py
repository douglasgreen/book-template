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
each, a 20-page (10,000-word) Introduction, three 15-page (7,500-word)
appendices, and 10 front/back pages. An optional preface is outside the
default plan; add it with ``--preface-pages`` or ``--preface-words``.
Override any value on the command line.

Usage:
    python3 tools/estimate_book.py
    python3 tools/estimate_book.py --chapters 30 --appendices documents,chronology,guide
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
DEFAULT_APPENDIX_PAGES = 15.0
DEFAULT_APPENDIX_WORDS = 7500
DEFAULT_FRONT_PAGES = 10
DEFAULT_APPENDICES = "3"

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
        "Historiography / further reading",
        6750,
        True,
        "Annotated guide to interpretations and sources.",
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
    "glossary": AppendixType(
        "glossary",
        "Glossary",
        3000,
        False,
        "Term list; scale with the number of terms.",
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
    "index": AppendixType(
        "index",
        "HTML index",
        3000,
        False,
        "Entries and links; no page numbers.",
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
    "further-reading": "guide",
    "reading": "guide",
    "map": "maps",
    "gazetteer": "maps",
    "methods": "methodology",
    "method": "methodology",
    "exercise": "exercises",
    "answer-key": "exercises",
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
class Estimate:
    measure: int
    front_pages: int
    preface_words: int
    preface_pages: int
    introduction_words: int
    introduction_pages: int
    chapters: int
    chapter_words: int
    chapter_pages: int
    appendices: list[Appendix]
    target: dict | None = None

    @property
    def appendix_words(self) -> int:
        return sum(appendix.words for appendix in self.appendices)

    @property
    def appendix_pages(self) -> int:
        return sum(appendix.pages for appendix in self.appendices)

    @property
    def chapter_total_words(self) -> int:
        return self.chapters * self.chapter_words

    @property
    def chapter_total_pages(self) -> int:
        return self.chapters * self.chapter_pages

    @property
    def total_words(self) -> int:
        return (
            self.preface_words
            + self.introduction_words
            + self.chapter_total_words
            + self.appendix_words
        )

    @property
    def total_pages(self) -> int:
        return (
            self.front_pages
            + self.preface_pages
            + self.introduction_pages
            + self.chapter_total_pages
            + self.appendix_pages
        )


def pages_for(words: int, measure: int) -> int:
    """Return the text-page allowance for a word count."""
    if words <= 0:
        return 0
    return math.ceil(words / measure)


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

    if args.target_pages is not None:
        if args.chapters is not None:
            raise ValueError("use either --chapters or --target-pages, not both")
        fixed_pages = (
            args.front_matter_pages + preface_pages + introduction_pages
            + sum(appendix.pages for appendix in appendices)
        )
        if args.target_pages <= fixed_pages:
            raise ValueError(
                f"--target-pages {args.target_pages:g} is at or below the "
                f"fixed allowance of {fixed_pages} pages"
            )
        raw_chapters = (args.target_pages - fixed_pages) / chapter_pages
        chapters = half_up(raw_chapters)
        if chapters < 1:
            raise ValueError("the target allows no chapters; lower the fixed allowance")
    else:
        chapters = DEFAULT_CHAPTERS if args.chapters is None else args.chapters
        if chapters < 1:
            raise ValueError("a book needs at least one chapter")

    estimate = Estimate(
        measure=measure,
        front_pages=args.front_matter_pages,
        preface_words=preface_words,
        preface_pages=preface_pages,
        introduction_words=introduction_words,
        introduction_pages=introduction_pages,
        chapters=chapters,
        chapter_words=chapter_words,
        chapter_pages=chapter_pages,
        appendices=appendices,
    )

    if args.target_pages is not None:
        target_pages = args.target_pages
        if target_pages.is_integer():
            target_pages = int(target_pages)
        estimate.target = {
            "pages": target_pages,
            "chapters": chapters,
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
            f"  Chapters: {estimate.chapters} × {estimate.chapter_pages} "
            f"pages = {estimate.chapter_total_pages:,} pages, "
            f"{estimate.chapter_total_words:,} words",
        ]
    )
    if estimate.appendices:
        lines.append(f"  Appendices: {len(estimate.appendices)}")
        for appendix in estimate.appendices:
            lines.append(
                f"    {appendix.key:<12} {appendix.label:<34} "
                f"{appendix.pages:>3} pages, {appendix.words:>6,} words"
            )
        lines.append(
            f"    {'subtotal':<12} {'':<34} "
            f"{estimate.appendix_pages:>3} pages, "
            f"{estimate.appendix_words:>6,} words"
        )
    else:
        lines.append("  Appendices: none")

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
            "  Appendix: type-dependent; no pooled interval.",
        ]
    )
    if target:
        lines.extend(
            [
                "",
                f"Target: {target['pages']:,} pages",
                f"  {target['chapters']} chapters gives "
                f"{target['estimate_pages']:,} pages (nearest to the target).",
            ]
        )
    return "\n".join(lines)


def format_markdown(estimate: Estimate) -> str:
    chapter_label = "chapter" if estimate.chapters == 1 else "chapters"
    lines = [
        "| Component | Words | Text pages | Notes |",
        "|---|---:|---:|---|",
    ]
    if estimate.preface_pages or estimate.preface_words:
        lines.append(
            f"| Preface | {estimate.preface_words:,} | "
            f"{estimate.preface_pages} | Optional preface. |"
        )
    lines.extend(
        [
            f"| Introduction | {estimate.introduction_words:,} | "
            f"{estimate.introduction_pages} | Sizing estimate. |",
            f"| Chapters | {estimate.chapter_total_words:,} | "
            f"{estimate.chapter_total_pages} | {estimate.chapters} "
            f"{chapter_label} × {estimate.chapter_pages} pages. |",
        ]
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
        },
        "estimate": {
            "text_pages": estimate.total_pages,
            "body_words": estimate.total_words,
            "preface_pages": estimate.preface_pages,
            "introduction_pages": estimate.introduction_pages,
            "chapter_pages_each": estimate.chapter_pages,
            "chapter_total_pages": estimate.chapter_total_pages,
            "appendix_total_pages": estimate.appendix_pages,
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
        help=f"number of chapters (default: {DEFAULT_CHAPTERS})",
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
            "optional preface text-page allowance; use 0 or omit for none "
            f"(default: {DEFAULT_PREFACE_PAGES:g})"
        ),
    )
    preface_group.add_argument(
        "--preface-words",
        type=nonnegative_int,
        default=None,
        help="optional preface body words; pages are derived from the measure",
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
