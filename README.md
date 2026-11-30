# The Template Book

*A reusable, Kindle-first system for writing, researching, and producing a non-fiction book.*

This repository is a working template. The book-specific files currently contain a small demonstration; replace them with your book's title, plan, manuscript, data, and visuals when you start a new project. The invariant system — the process, sizing, design rules, style, evidence standards, visual and data workflows, and Kindle requirements — lives in [`docs/`](docs/) and [`AGENTS.md`](AGENTS.md).

## The book at a glance

- **Title and author:** in [`metadata.yaml`](metadata.yaml).
- **Book plan:** [`outline.md`](outline.md) — the argument, structure, chapter entries, appendices, budgets, and conventions.
- **Current state:** [`status.md`](status.md) — stage, file status, production status, blockers.
- **Visual register:** [`visuals.md`](visuals.md) — maps, figures, images, captions, alt text, rights.
- **Manuscript:** [`front/`](front/), [`body/`](body/), and [`back/`](back/) — the optional preface and Introduction; mandatory part divisions with chapters and optional part framing; appendices and named back matter.
- **Data:** [`data/`](data/) — the records behind the tables.
- **Visual assets:** [`images/`](images/) — the cover and the publication images.
- **Genre conventions:** [`docs/genres/`](docs/genres/README.md) indexes the 29 genre documents: 17 academic and humanities genres plus 12 trade and practical genres (biography, business, self-help, personal finance, sociology, nature, education, journalism, health, travel, cooking, and spirituality). Add `docs/genres/<genre>.md` for another genre.

## Using the template

1. Copy the repository to a new directory named for the book.
2. Update [`metadata.yaml`](metadata.yaml) and this README for the new book.
3. Choose a genre document from [`docs/genres/`](docs/genres/README.md) or write a new `docs/genres/<genre>.md`.
4. Estimate the book's length with [`docs/sizing.md`](docs/sizing.md) and `tools/estimate_book.py`, then fill [`outline.md`](outline.md) before creating manuscript files. Follow [the writing process](docs/writing-process.md).
5. Seed the Introduction in `front/`, the mandatory part directories and chapters in `body/`, and the appendices and named back matter in `back/` from the outline.
6. Build the data records in `data/` and the visuals in `images/` as the outline requires.
7. Check each unit, integrate the book, and release it with [the Kindle requirements](docs/kindle.md).

The demonstration manuscript is a scaffold, not a finished book. Replace it when the real outline is ready.

## Build and check

Requirements: Python 3, Pandoc, GNU Make, and (for the cover and PDF proof) ImageMagick 7 and WeasyPrint. EPUBCheck is optional but recommended; ACE and `lychee` are optional release checks. Kindle Previewer is a manual check on Windows or macOS, or in KDP Online Previewer.

```bash
make check       # structural checker, strict
make check-data  # data records and printed-table parity, strict
make budget      # body words vs. the outline budget, with text pages
make sizing      # calibrated chapter, Introduction, and appendix size estimate
make test        # tool unit tests
make epub        # KDP EPUB 3, without a cover
make epubcheck   # validate the KDP EPUB
make ace         # accessibility check with ACE, when installed
make pdf         # PDF proof
make html        # browser proof
make clean       # remove build/
```

The build writes to `build/`, which is not committed. The KDP EPUB deliberately omits the cover; KDP adds the marketing cover during title setup. `make epub-with-cover` produces a separate edition for wide distribution when `images/cover.jpg` exists. See [`AGENTS.md`](AGENTS.md) for the full command reference and troubleshooting.

## Documentation

| Document | Purpose |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Development, build, check, and repository instructions. |
| [`docs/writing-process.md`](docs/writing-process.md) | The stages from setup to release, with outputs and gates. |
| [`docs/book-design.md`](docs/book-design.md) | The book's structure, parts, chapter modules, length, file naming, and Kindle-first design. |
| [`docs/sizing.md`](docs/sizing.md) | Calibrated part, chapter, Introduction, appendix, and back-matter size estimates, with the `tools/estimate_book.py` workflow. |
| [`docs/style.md`](docs/style.md) | Prose, typography, titles, cross-references, table style, and code/recipe/checklist conventions. |
| [`docs/evidence.md`](docs/evidence.md) | Source standards, reading and verification, citation notes, quotations, numbers, and ethics, consent, and legal risk. |
| [`docs/visuals.md`](docs/visuals.md) | Visual decisions, register, numbering, production, captions, alt text, rights, and QA. |
| [`docs/data.md`](docs/data.md) | Data records, ledgers, cells, verification, and table assembly. |
| [`docs/kindle.md`](docs/kindle.md) | KDP and Kindle requirements, from format and cover to index policy, code and recipes, notes, tables, accessibility, and release. |
| [`docs/genres/`](docs/genres/README.md) | Genre conventions for 29 academic, humanities, trade, and practical genres, with required modules, evidence rules, and checklists. |

## License

The template and the demonstration text are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). Third-party images, documents, and quotations keep their own rights; see [`docs/visuals.md`](docs/visuals.md#8-rights-and-provenance) and [`docs/evidence.md`](docs/evidence.md).
