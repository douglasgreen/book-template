#!/usr/bin/env python3
"""Scaffold a new book directory in the series.

The new directory contains the complete book-specific skeleton: metadata, the
plan, the status record, the visual register, a minimal manuscript, and the
data and image directory guides. The generated book passes the structural and
budget checkers so a series can grow without copying the demonstration book.

Usage:
    python3 tools/new_book.py book02
    python3 tools/new_book.py book02 --title "The Second Book" --author "A. Writer"
    python3 tools/new_book.py /tmp/series/book03 --genre history

The directory name must be bookNN. The script refuses to overwrite an existing
directory.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BOOK_NAME_RE = re.compile(r"^book\d{2}$")


def smart_quotes(text: str) -> str:
    """Convert straight quotation marks for the Markdown manuscript."""
    text = text.replace("'", "’")
    result: list[str] = []
    opening = True
    for character in text:
        if character == '"':
            result.append("“" if opening else "”")
            opening = not opening
        else:
            result.append(character)
    return "".join(result)


def metadata_text(title: str, author: str, genre: str, language: str) -> str:
    return f"""---
title: "{title}"
author: "{author}"
rights: "Copyright © 2026 {author}. All rights reserved."
language: "{language}"
lang: "{language}"
genre: "{genre}"
cover-image-alt: "Front cover of {title} by {author}."
# Accessibility metadata lives in tools/epub-metadata.xml and is injected into
# the EPUB package document by tools/epub_metadata.py. Update that file before
# release; do not claim accessModeSufficient="textual" if an image carries an
# argument that the alt text and prose do not convey.
# The KDP EPUB omits the cover by design; KDP adds the marketing cover
# uploaded during title setup. The epub-with-cover target sets the cover
# image on the command line for wide-distribution editions.
---
"""


def readme_text(title: str, directory: str) -> str:
    return f"""# {title}

*One book in the series. Replace this overview when the plan is ready.*

- **Title and author:** [`metadata.yaml`](metadata.yaml).
- **Book plan:** [`outline.md`](outline.md) — argument, structure, budget, and conventions.
- **Current state:** [`status.md`](status.md) — stage, file status, and blockers.
- **Visual register:** [`visuals.md`](visuals.md) — maps, figures, images, captions, alt text, rights.
- **Manuscript:** [`front/`](front/), [`body/`](body/), and [`back/`](back/) — the Introduction (a preface only if specifically requested), mandatory part divisions, appendices, and named back matter (an index only if requested).
- **Data:** [`data/`](data/) — the records behind the tables.
- **Visual assets:** [`images/`](images/) — the cover and publication images.

Build and check this book from the repository root:

```bash
make check BOOK={directory}
make budget BOOK={directory}
make epub BOOK={directory}
```

The shared writing system is in [`../docs/`](../docs/) and [`../AGENTS.md`](../AGENTS.md).
"""


def outline_text(title: str, directory: str) -> str:
    return f"""# {title} — Book Outline

**Status:** Scaffold. Replace the placeholder entries with the real plan.

**Authority.** This file is the book plan. [`status.md`](status.md) is the current state. [`visuals.md`](visuals.md) is the visual register. The invariant process is [`docs/writing-process.md`](../docs/writing-process.md).

**Contents.** [Overview](#1-book-overview) · [Structure](#2-structure-at-a-glance) · [Front matter](#3-front-matter) · [Parts and chapters](#4-parts-and-chapters) · [Back matter](#5-back-matter) · [Budget](#6-length-and-budget) · [Manifest](#7-manuscript-manifest)

---

## 1. Book overview

### 1.1 Guiding question

[What question does this book answer?]

### 1.2 Provisional thesis

[The book's answer in one or two sentences.]

### 1.3 Audience

[Who the book is for and what they already know.]

### 1.4 Scope and cutoff

- **Scope:** [What the book covers.]
- **Cutoff:** [The research cutoff date.]
- **Exclusions:** [What belongs to another project.]

### 1.5 Genre

[Name the genre document from [`docs/genres/`](../docs/genres/README.md) and update `metadata.yaml genre:` to match.]

---

## 2. Structure at a glance

| Unit | File | Purpose |
|---|---|---|
| **Introduction** | [`front/00-introduction.md`](front/00-introduction.md) | State the problem, thesis, method, and route. |
| **Chapter 1** | [`body/01-part/00-chapter-1.md`](body/01-part/00-chapter-1.md) | First chapter of Part 1. |
| **Appendix A** | [`back/00-appendix-a.md`](back/00-appendix-a.md) | Reference material. |

A real book has one to twelve parts and one to fifty chapters. Every chapter
lives in a `body/NN-part/` directory. Part introductions and conclusions are
optional; a part with neither is a silent grouping.

---

## 3. Front matter

### 3.1 Preface

**Decision:** No preface. A preface is included only when the author specifically requests one. A requested preface is `front/00-preface.md`, the Introduction becomes `front/01-introduction.md`, and the preface gets its own budget row.

### 3.2 Introduction

**File:** [`front/00-introduction.md`](front/00-introduction.md)

**Purpose.** Introduce the problem, state the thesis, explain the method and
the reader’s route, and define the vocabulary the chapters use.

**Word target:** [target].

---

## 4. Parts and chapters

### 4.1 Part 1 — [Title]

**Directory:** [`body/01-part/`](body/01-part/)

**Purpose.** [What this part does in the book's argument.]

**Chapters:** Chapter 1.

**Part argument:** [The claim that connects the chapters.]

**Part introduction:** Optional. **Word target:** [target].

**Part conclusion:** Optional. **Word target:** [target].

### 4.2 Chapter 1 — [Title]

**File:** [`body/01-part/00-chapter-1.md`](body/01-part/00-chapter-1.md)

**Guiding question:** [The question the chapter answers.]

**Provisional claim:** [The chapter's answer in one or two sentences.]

**Planned sections:**

1. **[Section title].** [Claim and evidence.]
2. **[Section title].** [Claim and evidence.]
3. **The Debate.** [What is settled, what is open, and the map of positions.]

**Visuals and tables:** [Registered IDs and table numbers, or none.]

**Required modules:** [The genre document's required modules.]

**Word target:** [target].

---

## 5. Back matter

### 5.1 Appendix A — [Title]

**File:** [`back/00-appendix-a.md`](back/00-appendix-a.md)

**Purpose.** [What reference material the appendix carries.]

**Contents:** [The documents, tables, or lists the appendix promises.]

**Word target:** [target].

At least one appendix is required. A glossary, works list, further-reading
guide, or afterword is named back matter, not an appendix. An index is not
included unless the author specifically requests one; a requested HTML index is
`back/NN-index.md` and gets its own budget row.

---

## 6. Length and budget

**Measure:** 500 words per text page. Recheck after a layout change.

| Component | Words | Text pages | Notes |
|---|---|---:|---|
| Introduction | — | — | Fill in after seeding. |
| Chapter 1 | — | — | Fill in after seeding. |
| Appendix A | — | — | Fill in after seeding. |
| Front/back matter | — | — | Generated title page, rights, contents. |
| **Total** | **—** | **—** | Scaffold only. |

Run `python3 tools/estimate_book.py --markdown` from the repository root to
generate a calibrated planning table, paste it here, and reconcile it with
`make budget BOOK={directory}`.

---

## 7. Manuscript manifest

| File | Unit | Notes |
|---|---|---|
| [`front/00-introduction.md`](front/00-introduction.md) | Introduction | Replace the scaffold. |
| [`body/01-part/00-chapter-1.md`](body/01-part/00-chapter-1.md) | Chapter 1 | Replace the scaffold. |
| [`back/00-appendix-a.md`](back/00-appendix-a.md) | Appendix A | Replace the scaffold. |

The authoritative status record is [`status.md`](status.md). This table is a
manifest only; it does not carry file status. The book has no preface and no
index unless the author specifically requests one; record either request, or
the default decisions, in this plan before seeding the files.
"""


def status_text(title: str) -> str:
    return f"""# Book Status

**Current stage:** 2 — Seeded (scaffold)

**Last updated:** [date]

**Next action:** Fill the outline, replace the scaffold manuscript, and record
the real sources.

**Authority.** This file is the current state. [`outline.md`](outline.md) is the
plan. [`visuals.md`](visuals.md) is the visual register. The status vocabulary
and stage gates are in [`docs/writing-process.md`](../docs/writing-process.md#13-status-vocabulary).

---

## 1. Stage tracker

| Stage | Status | Evidence | Next gate |
|---:|---|---|---|
| **0** Set up the book | Complete | The book directory and its metadata exist. | — |
| **1** Plan the book | Scaffold | `outline.md` has placeholder entries and a budget table. | Fill the real plan. |
| **2** Seed every manuscript file | Complete | The Introduction, Chapter 1, and Appendix A exist. | Replace the scaffold text. |
| **3** Research each unit | Not started | — | Build the evidence trail. |
| **4** Draft the prose | Not started | — | Research must be usable first. |
| **5** Build the data tables | Not started | — | Plan the tables. |
| **6** Produce the visuals | No visuals registered | `visuals.md` has an empty register. | Register the visual program. |
| **7** Check each unit | Not started | — | Draft must be complete. |
| **8** Integrate the book | Not started | — | Unit checks must be complete. |
| **9** Build and release | Not started | — | Integration must be complete. |

---

## 2. Manuscript files

| File | Title | Status | Last review | Review scope | Blockers |
|---|---|---|---|---|---|
| [`front/00-introduction.md`](front/00-introduction.md) | Introduction | `seeded` | — | Scaffold only. | Replace with the real introduction. |
| [`body/01-part/00-chapter-1.md`](body/01-part/00-chapter-1.md) | Chapter 1 | `seeded` | — | Scaffold only. | Replace with the real chapter. |
| [`back/00-appendix-a.md`](back/00-appendix-a.md) | Appendix A | `seeded` | — | Scaffold only. | Replace with the real appendix. |

The book has no preface and no index. Each is added only when specifically
requested. A requested preface is `front/00-preface.md`, and the Introduction
moves to `front/01-introduction.md`; both files need status rows. A requested
HTML index is `back/NN-index.md`.

The status vocabulary is `planned`, `seeded`, `researched`, `drafted`,
`checked`, `integrated`, `released`. A substantive later change reopens the
affected status.

---

## 3. Data production

| Dataset | Owner | Status | Printed table | Blockers |
|---|---|---|---|---|
| — | — | — | — | No data records yet. |

---

## 4. Visual production

| Visual | Owner | Status | Blockers |
|---|---|---|---|
| — | — | — | No interior visuals are registered. |

The marketing cover is not an interior visual. It is recorded in
[`images/cover.md`](images/cover.md) and is excluded from this table.

---

## 5. Open decisions and blockers

| Item | Decision or blocker | Owner | Next action |
|---|---|---|---|
| **Subject and genre** | The scaffold has a placeholder subject. | Author | Fill the overview and name the genre document. |
| **Chapter and part count** | The scaffold has one part and one chapter. | Author | Estimate the real plan with `make sizing`. |
| **Named back matter** | The scaffold has no glossary, works list, or index. | Author | Record the real back-matter set in `outline.md`. An index is added only when specifically requested. |
| **Cover** | No cover asset exists. | Author | Add `images/cover.jpg` before release. |
| **Rights** | The scaffold uses a placeholder rights line. | Author | Record the real rights basis in `metadata.yaml`. |

---

## 6. Change log

| Date | Change | Stage affected |
|---|---|---|
| [date] | Book scaffold created with `tools/new_book.py`. | 0–2 |
"""


def visuals_text() -> str:
    return """# Visual Register

**Status:** No interior visuals are registered. The marketing cover is recorded
separately in [`images/cover.md`](images/cover.md).

**Authority.** This file is the book-specific register of maps, figures, and
images. The invariant visual system is [`docs/visuals.md`](../docs/visuals.md).
The book plan is [`outline.md`](outline.md). Data tables are recorded in the
outline and in [`data/`](data/).

**Rule.** No map, figure, or image enters a part, chapter, appendix, or named
back-matter file without a row here. The marketing cover is outside this
register.

---

## 1. Register

| ID | Display | Type | Owner | Title | Claim | Coverage | Source keys | Rights | Asset | Caption | Alt | Status | Blocker |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — | — | — | — | No interior visuals registered. |

### Field guide

| Field | Meaning |
|---|---|
| `ID` | Stable planning ID, for example `ch08-map-01`. Never reuse it. |
| `Display` | Printed number, for example `Map 5`, `Figure 2`, `Image 3`. |
| `Type` | `map`, `figure`, `image`, `diagram`, `chart`, or `facsimile`. |
| `Owner` | Owning part, chapter, appendix, or named back-matter file and section. |
| `Title` | Short display title. |
| `Claim` | The argument the visual supports, in one sentence. |
| `Coverage` | Geographic extent, period, and observation dates. |
| `Source keys` | Note keys or production source keys for the data or object. |
| `Rights` | Rights basis, license, permission status, and required credit. |
| `Asset` | Publication asset path, for example `images/maps/map-05.png`. |
| `Caption` | The approved caption text. |
| `Alt` | The approved alt text, 140 characters or fewer. |
| `Status` | `planned`, `sourced`, `produced`, or `verified`. |
| `Blocker` | The next unresolved production or rights issue. |

---

## 2. Adding a visual

1. Apply the six-question test in [`docs/visuals.md`](../docs/visuals.md#2-does-the-visual-earn-its-place).
2. Add a row here with the ID, display number, owner, claim, coverage, source,
   rights, asset path, caption, alt text, status, and blocker.
3. Put the editable master in `images/source/` and the publication asset in the
   correct subfolder.
4. Add the HTML figure block to the manuscript with the caption, source line,
   credit, and alt text.
5. Test at 3.5 inches and in grayscale. Build the EPUB and PDF and inspect the
   rendered page.
6. Update the row to `verified` only when the caption, alt text, rights, source
   line, and rendered check are complete.
"""


def data_readme_text(directory: str) -> str:
    return f"""# Data Records

This directory holds the records behind the book's tables. A table in `front/`,
`body/`, or `back/` is a view of a verified record here, not a hand-typed list.

**Authority.** The data system is [`docs/data.md`](../../docs/data.md). The book
plan is [`outline.md`](../outline.md). The status of each dataset is in
[`status.md`](../status.md) and in the dataset's own README.

## Layout

```text
data/
  README.md
  <owner>/
    README.md          # purpose, status, files, how to reproduce
    contract.md        # frozen scope, rows, columns, units, display numbers
    ledger.csv         # one row per displayed row
    table-01.csv       # one row per cell, long format
    checks.md          # checks and results
    exceptions.md      # known gaps and decisions
```

An owner is a part, a chapter, an appendix, or a named back-matter file. Use
lowercase directory names: `appendix-b`, `ch12`, `glossary`.

## Adding a dataset

1. Read [`docs/data.md`](../../docs/data.md).
2. Create `data/<owner>/` with a README and a contract.
3. Add the ledger, the cell file, and the checks file.
4. Verify every printed cell against its exact locator.
5. Draft the manuscript table from the verified values.
6. Update `outline.md`, `status.md`, and the table's caption and source line,
   then run `make check-data BOOK={directory}`.
"""


def images_readme_text(directory: str) -> str:
    return f"""# Images

This directory holds the cover and the book's visual assets. The visual system
is in [`docs/visuals.md`](../../docs/visuals.md); this file is the directory
guide.

## Layout

```text
images/
  cover.jpg                 # marketing cover master (not included in the template)
  cover.md                  # cover production record
  source/                   # editable masters, source scans, chart scripts
  maps/                     # publication map assets
  figures/                  # publication chart and figure assets
  photos/                   # publication photographs and facsimiles
```

Create `source/`, `maps/`, `figures/`, and `photos/` when the first asset needs
them. Keep the editable master and the publication asset paired by name:
`source/map-05.svg` and `maps/map-05.png`.

## The cover

- The marketing cover master is `images/cover.jpg`; the production record is
  `images/cover.md`.
- The cover is not an interior visual and is not counted in `visuals.md`.
- The KDP EPUB omits the cover; KDP adds the marketing cover during title setup.
- `make epub-with-cover BOOK={directory}` embeds the cover for wide distribution.
- `make html BOOK={directory}` and `make pdf BOOK={directory}` include a cover page when `images/cover.jpg` exists.

## Adding a visual

1. Apply the six-question test in [`docs/visuals.md`](../../docs/visuals.md#2-does-the-visual-earn-its-place).
2. Add a row to [`visuals.md`](../visuals.md).
3. Put the editable master in `source/` and the publication asset in `maps/`,
   `figures/`, or `photos/`.
4. Add the HTML figure block to the manuscript with the caption, source line,
   credit, and alt text.
5. Test at 3.5 inches and in grayscale.
"""


def cover_readme_text(directory: str) -> str:
    return f"""# Cover production record

**Status:** Planned. This book ships without a cover image.

`visuals.md` records interior maps, figures, and images. This file is the
cover's production and rights record; the cover is not counted as an interior
visual.

Add `cover.jpg` to this directory and fill in this record before release.

## Master asset

- **File:** `cover.jpg`
- **Dimensions:** 1,600 × 2,560 pixels
- **Aspect ratio:** 1.6:1
- **Color:** RGB, sRGB
- **Resolution:** 300 PPI
- **Format:** JPEG
- **Rights basis:** [commission, license, public domain, or generator terms]

## Build derivative

`make cover BOOK={directory}` writes an 80% JPEG derivative to
`build/{directory}/images/cover.jpg`. The 100% master is the KDP marketing-cover
upload.

## EPUB policy

- `make epub BOOK={directory}` produces the KDP EPUB without a cover.
- `make epub-with-cover BOOK={directory}` produces a separate wide-distribution
  EPUB with the cover when `images/cover.jpg` exists.
- The cover alt text comes from `metadata.yaml` (`cover-image-alt`).
"""


def introduction_text(title: str) -> str:
    return f"""# Introduction

*This is a scaffold. Replace it with the real introduction.*

{title} begins with the problem the book answers. State the guiding question,
the provisional thesis, the method, the reader’s route, and the limits of the
evidence. Keep citations in the combined note list at the end of the file.
"""


def chapter_text() -> str:
    return """# Chapter 1 — [Title]

*This is a scaffold. Replace it with the real chapter.*

Open with a documented scene, object, document, person, or problem. State the
chapter’s guiding question and its provisional claim, then develop the planned
sections. Keep citations in the combined note list at the end of the file.

## 1. [Section Title]

[Argument, evidence, and implications.]

## 2. [Section Title]

[Argument, evidence, and implications.]

## 3. Summary

[What the chapter established and what it hands to the next unit.]
"""


def appendix_text() -> str:
    return """# Appendix A — [Title]

*This is a scaffold. Replace it with the real appendix.*

State the appendix’s purpose, the evidence standard that governs it, and the
material it contains. An appendix must contain the documents, tables, or lists
it promises, not a promise to add them later.
"""


def create_book(
    directory: Path,
    title: str | None = None,
    author: str = "Author Name",
    genre: str = "general non-fiction",
    language: str = "en-US",
) -> Path:
    """Create a book scaffold and return its path."""
    directory = directory.resolve()
    if not BOOK_NAME_RE.match(directory.name):
        raise ValueError(
            f"book directory must be named bookNN, two digits: {directory.name!r}"
        )
    if directory.exists() and not directory.is_dir():
        raise ValueError(f"book path exists and is not a directory: {directory}")
    if directory.is_dir() and any(directory.iterdir()):
        raise ValueError(f"book directory is not empty: {directory}")

    clean_title = smart_quotes(title or f"Book {directory.name[4:]}")
    clean_author = smart_quotes(author)
    clean_genre = smart_quotes(genre)
    clean_language = language

    (directory / "front").mkdir(parents=True, exist_ok=True)
    (directory / "body" / "01-part").mkdir(parents=True, exist_ok=True)
    (directory / "back").mkdir(parents=True, exist_ok=True)
    (directory / "data").mkdir(parents=True, exist_ok=True)
    (directory / "images").mkdir(parents=True, exist_ok=True)

    files = {
        "metadata.yaml": metadata_text(
            clean_title, clean_author, clean_genre, clean_language
        ),
        "README.md": readme_text(clean_title, directory.name),
        "outline.md": outline_text(clean_title, directory.name),
        "status.md": status_text(clean_title),
        "visuals.md": visuals_text(),
        "front/00-introduction.md": introduction_text(clean_title),
        "body/01-part/00-chapter-1.md": chapter_text(),
        "back/00-appendix-a.md": appendix_text(),
        "data/README.md": data_readme_text(directory.name),
        "images/README.md": images_readme_text(directory.name),
        "images/cover.md": cover_readme_text(directory.name),
    }
    for name, text in files.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return directory


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new bookNN/ directory in the series."
    )
    parser.add_argument("directory", help="new book directory, for example book02")
    parser.add_argument("--title", default=None, help="book title")
    parser.add_argument("--author", default="Author Name", help="author name")
    parser.add_argument(
        "--genre",
        default="general non-fiction",
        help="genre label for metadata.yaml",
    )
    parser.add_argument(
        "--language", default="en-US", help="BCP 47 language tag"
    )
    args = parser.parse_args(argv)
    try:
        path = create_book(
            Path(args.directory),
            title=args.title,
            author=args.author,
            genre=args.genre,
            language=args.language,
        )
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"created {path}")
    print(f"next: fill {path / 'outline.md'} and run make check BOOK={path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
