# The Template Book

_A demonstration of the non-fiction book system in this series._

This is the first book in the repository. Its files are a working scaffold: they exercise the build,
the structural checker, the data checker, and the budget checker. Replace the demonstration text
with a real book, or use this directory as a model for `book02/`.

## The book at a glance

- **Title and author:** [`metadata.yaml`](metadata.yaml).
- **Book plan:** [`outline.md`](outline.md) — the argument, structure, chapter entries, appendices,
  budget, and conventions.
- **Current state:** [`status.md`](status.md) — stage, file status, production status, blockers.
- **Visual register:** [`visuals.md`](visuals.md) — maps, figures, images, captions, alt text,
  rights.
- **Manuscript:** [`front/`](front/), [`body/`](body/), and [`back/`](back/) — the Introduction (a
  preface only if specifically requested); mandatory part divisions; appendices and named back
  matter (an index only if requested).
- **Data:** [`data/`](data/) — the records behind the tables.
- **Visual assets:** [`images/`](images/) — the cover and the publication images.

## Working on this book

Run commands from the repository root and name the book directory:

```bash
make check BOOK=book01
make check-data BOOK=book01
make budget BOOK=book01
make epub BOOK=book01
make pdf BOOK=book01
```

The shared writing system is in [`../docs/`](../docs/) and [`../AGENTS.md`](../AGENTS.md). The
repository-level overview is [`../README.md`](../README.md).

## Using this book as a model

1. Read [`../docs/writing-process.md`](../docs/writing-process.md) and
   [`../docs/book-design.md`](../docs/book-design.md).
2. Choose a genre document from [`../docs/genres/`](../docs/genres/README.md) or write a new one.
3. Estimate the length with [`../docs/sizing.md`](../docs/sizing.md) and
   `python3 tools/estimate_book.py`, then replace [`outline.md`](outline.md).
4. Replace the demonstration manuscript in `front/`, `body/`, and `back/`.
5. Build the data records in `data/` and the visuals in `images/` as the outline requires.
6. Check each unit, integrate the book, and release it with
   [`../docs/kindle.md`](../docs/kindle.md).

The demonstration manuscript is a scaffold, not a finished book.

## License

The template and the demonstration text are dedicated to the public domain under
[CC0 1.0 Universal](../LICENSE). Third-party images, documents, and quotations keep their own
rights; see [`../docs/visuals.md`](../docs/visuals.md#8-rights-and-provenance) and
[`../docs/evidence.md`](../docs/evidence.md).
