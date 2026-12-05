# The Book Series Template

_A reusable, Kindle-first system for writing, researching, and producing a series of non-fiction
books._

This repository produces a series, not a single book. Every book-specific file lives in its own
two-digit directory: [`book01/`](book01/), `book02/`, and so on. The invariant system — the process,
sizing, design rules, style, evidence standards, visual and data workflows, and Kindle requirements
— lives at the repository root in [`docs/`](docs/), [`styles/`](styles/), [`tools/`](tools/), the
[`Makefile`](Makefile), and [`AGENTS.md`](AGENTS.md).

## Books in this repository

| Book                 | Title             | State                  | Build                   |
| -------------------- | ----------------- | ---------------------- | ----------------------- |
| [`book01/`](book01/) | The Template Book | Demonstration scaffold | `make epub BOOK=book01` |

Add the next book with:

```bash
make new-book BOOK=book02 TITLE="The Second Book" AUTHOR="Author Name"
```

The command creates `book02/` with metadata, an outline, a status record, a visual register, a
minimal manuscript, and the data and image directory guides. The new book passes the structural and
budget checks as soon as it is created.

## Work on one book

`BOOK` selects the book directory. It defaults to the first `bookNN/` directory, which is `book01`
in a fresh checkout.

```bash
make check BOOK=book01       # structural checker, strict
make check-data BOOK=book01  # data records and printed-table parity
make budget BOOK=book01      # body words vs. the outline budget
make epub BOOK=book01        # KDP EPUB 3, without a cover
make pdf BOOK=book01         # PDF proof
make html BOOK=book01        # browser proof
```

`make check`, `make check-data`, `make budget`, and `make budget-check` run over every book when
`BOOK` is not set on the command line. Builds always produce one book at a time; use
`make epub-all`, `make pdf-all`, `make html-all`, or `make all-books` for the whole series.

Build outputs go to `build/<book>/`, which is not committed. The KDP EPUB deliberately omits the
cover; KDP adds the marketing cover during title setup. `make epub-with-cover BOOK=bookNN` produces
a separate edition for wide distribution when `bookNN/images/cover.jpg` exists. See
[`AGENTS.md`](AGENTS.md) for the full command reference and troubleshooting.

## Book directory layout

```text
bookNN/
  README.md         # book overview
  metadata.yaml     # title, author, rights, language, genre, cover alt text
  outline.md        # argument, structure, chapter entries, budget, conventions
  status.md         # stage, file status, production status, blockers
  visuals.md        # map, figure, and image register
  front/            # Introduction (a preface only if specifically requested)
  body/NN-part/     # mandatory part directories and chapters
  back/             # appendices first, then named back matter (index only if requested)
  data/             # the records behind the tables
  images/           # cover master and publication visual assets
```

Each book is self-contained. The shared system never reads another book's files, and a book never
stores its content outside its own directory.

## Documentation

| Document                                             | Purpose                                                                                          |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| [`AGENTS.md`](AGENTS.md)                             | Development, build, check, and repository instructions.                                          |
| [`book01/README.md`](book01/README.md)               | The demonstration book's overview.                                                               |
| [`docs/writing-process.md`](docs/writing-process.md) | The stages from setup to release, with outputs and gates.                                        |
| [`docs/book-design.md`](docs/book-design.md)         | Book structure, parts, chapter modules, length, file naming, and Kindle-first design.            |
| [`docs/sizing.md`](docs/sizing.md)                   | Calibrated part, chapter, Introduction, appendix, and back-matter size estimates.                |
| [`docs/style.md`](docs/style.md)                     | Prose, typography, titles, cross-references, table style, and code/recipe/checklist conventions. |
| [`docs/evidence.md`](docs/evidence.md)               | Source standards, citation notes, quotations, numbers, and ethics, consent, and legal risk.      |
| [`docs/visuals.md`](docs/visuals.md)                 | Visual decisions, register, numbering, production, captions, alt text, rights, and QA.           |
| [`docs/data.md`](docs/data.md)                       | Data records, ledgers, cells, verification, and table assembly.                                  |
| [`docs/kindle.md`](docs/kindle.md)                   | KDP and Kindle requirements, from format and cover to index policy and release.                  |
| [`docs/genres/`](docs/genres/README.md)              | Genre conventions for 29 academic, humanities, trade, and practical genres.                      |

## License

The template and the demonstration text are dedicated to the public domain under
[CC0 1.0 Universal](LICENSE). Third-party images, documents, and quotations keep their own rights;
see [`docs/visuals.md`](docs/visuals.md#8-rights-and-provenance) and
[`docs/evidence.md`](docs/evidence.md).
