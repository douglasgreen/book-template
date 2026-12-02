# Working in This Repository

**Purpose.** Development, build, and repository instructions for agents and developers. The writing system itself is in [`docs/`](docs/); this file explains how to run it, check it, and change it without breaking the template.

**Audience.** An AI agent or developer working on the repository. Authors should start with [`README.md`](README.md) and [`docs/writing-process.md`](docs/writing-process.md).

**Rule of thumb.** Book-specific content lives in the repository root, `front/`, `body/`, `back/`, `data/`, and `images/`. The invariant system lives in `docs/`, `styles/`, `tools/`, `Makefile`, and this file. Do not edit the invariant system to fit one book unless the system itself needs to change.

---

## 1. Document map

| Document | Varies per book? | Read it when | Purpose |
|---|---|---|---|
| [`README.md`](README.md) | Yes | Starting or introducing the book | Brief book overview and links. Replace the demonstration when you start a real book. |
| [`outline.md`](outline.md) | Yes | Planning, seeding, or checking scope | The book plan: argument, structure, part, chapter, appendix, and back-matter entries, budgets, conventions. |
| [`status.md`](status.md) | Yes | Resuming work or reporting progress | The current stage, file status, production status, and blockers. Update it frequently. |
| [`visuals.md`](visuals.md) | Yes | Planning or checking a map, figure, or image | The visual register: IDs, display numbers, owners, claims, sources, rights, captions, alt text, status. |
| [`metadata.yaml`](metadata.yaml) | Yes | Building or uploading | Title, author, rights, language, cover alt text. |
| [`docs/writing-process.md`](docs/writing-process.md) | No | Deciding what to do next | The stages from setup to release, with outputs and gates. The index to the rest of the system. |
| [`docs/book-design.md`](docs/book-design.md) | No | Planning the architecture | Book structure, mandatory parts, chapter modules, length, file naming, and Kindle-first design decisions. |
| [`docs/sizing.md`](docs/sizing.md) | No | Choosing a length, part count, or chapter count | Calibrated part, chapter, Introduction, appendix, and back-matter estimates; the type menus; the genre planning defaults; the `tools/estimate_book.py` workflow. |
| [`docs/style.md`](docs/style.md) | No | Drafting or editing | Prose, tense, typography, titles, italics, bold labels, cross-references, and table style. |
| [`docs/evidence.md`](docs/evidence.md) | No | Researching or checking a claim | Source hierarchy, reading and verification, citation notes, quotations, numbers, editorial notes, and ethics, consent, and legal risk. |
| [`docs/visuals.md`](docs/visuals.md) | No | Producing a visual | Visual decisions, register fields, numbering, file layout, production, captions, alt text, rights, and QA. |
| [`docs/data.md`](docs/data.md) | No | Building a table | Data records, contracts, ledgers, cells, statuses, source keys, verification, and table assembly. |
| [`docs/kindle.md`](docs/kindle.md) | No | Designing for Kindle or releasing | KDP rules for format, cover, metadata, navigation, HTML/CSS, code and recipes, images, tables, notes, accessibility, QA, and royalties. |
| [`docs/genres/`](docs/genres/README.md) | No | Choosing a genre document | Index of 29 genre conventions: 17 academic and humanities genres plus biography, business, self-help, personal finance, sociology, nature, education, journalism, health, travel, cooking, and spirituality. |
| [`docs/genres/history.md`](docs/genres/history.md) | No | Writing a history book | History genre conventions and the worked model for the academic genre documents. |
| [`AGENTS.md`](AGENTS.md) | No | Working on the build or checker | This file. |

**Start here by task:**

- **New book:** `README.md`, `outline.md`, `docs/writing-process.md`, [`docs/sizing.md`](docs/sizing.md), the [genre document](docs/genres/README.md).
- **Drafting:** `docs/book-design.md`, `docs/style.md`, `docs/evidence.md`.
- **Web research:** `python3 scripts/url_cache.py fetch "<url>"` before TinyFish; see §17.
- **Tables:** `docs/data.md`, `docs/kindle.md` §8.
- **Visuals:** `docs/visuals.md`, `docs/kindle.md` §7.
- **Release:** `docs/kindle.md`, `docs/writing-process.md` Stage 9.

---

## 2. Repository map

```text
.
├── README.md                 # book-specific overview
├── AGENTS.md                 # this file: development and build
├── outline.md                # book-specific plan
├── status.md                 # book-specific state
├── visuals.md                # book-specific visual register
├── metadata.yaml             # book-specific metadata
├── Makefile                  # build entry points
├── LICENSE                   # CC0 template license
├── front/
│   ├── 00-preface.md       # optional; Introduction then becomes 01
│   └── 00-introduction.md
├── body/
│   ├── 01-part/
│   │   ├── 00-part-introduction.md   # optional
│   │   ├── 01-chapter-1.md
│   │   ├── 02-chapter-2.md
│   │   └── NN-part-conclusion.md     # optional
│   └── 02-part/ ...
├── back/
│   ├── 00-appendix-a.md
│   ├── 01-appendix-b.md
│   ├── 02-glossary.md
│   └── NN-bibliography.md ...        # optional named back matter
├── data/
│   ├── README.md
│   └── appendix-b/ ...
├── docs/                     # invariant writing system
├── images/
│   ├── README.md
│   ├── cover.md
│   ├── source/               # editable masters (created when needed)
│   ├── maps/
│   ├── figures/
│   └── photos/
├── scripts/
│   └── url_cache.py          # local URL-to-Markdown cache (see §17)
├── styles/
│   ├── epub.css
│   ├── html.css
│   └── pdf.css
├── tools/
│   ├── check_book.py
│   ├── check_budget.py
│   ├── check_data.py
│   ├── estimate_book.py
│   ├── test_check_book.py
│   ├── test_check_budget.py
│   ├── test_check_data.py
│   ├── test_dedupe_notes.py
│   ├── test_estimate_book.py
│   ├── test_epub_metadata.py
│   ├── cover.template
│   ├── dedupe-notes.lua
│   ├── epub-links.lua
│   ├── epub-metadata.xml
│   ├── epub_metadata.py
│   └── table-accessibility.lua
├── var/cache/urls/           # generated URL cache, gitignored
└── build/                    # generated, not committed
```

The directories `images/source/`, `images/maps/`, `images/figures/`, and `images/photos/` are created when the first asset needs them. They are documented in [`docs/visuals.md`](docs/visuals.md#4-numbering-and-file-layout).

---

## 3. Commands

| Command | What it does |
|---|---|
| `make check` | Runs `python3 tools/check_book.py --strict` over the manuscript. |
| `make check-data` | Runs `python3 tools/check_data.py --strict` over the CSV records and their manuscript tables. |
| `make budget` | Compares the checker's body-word count with the outline budget and computes text pages. |
| `make budget-check` | The same comparison; warnings fail. |
| `make sizing` | Runs the calibrated chapter, Introduction, and appendix estimator with the default plan. Pass options with `SIZING_ARGS`, for example `make sizing SIZING_ARGS="--chapters 30 --appendices documents,chronology,guide"`. |
| `make test` | Runs the checker, data-checker, budget, sizing, and EPUB metadata tests. |
| `make epub` | Builds the KDP EPUB 3 without a cover. |
| `make epub-with-cover` | Builds a wide-distribution EPUB with the cover. Requires `images/cover.jpg`. |
| `make epubcheck` | Validates the KDP EPUB with EPUBCheck. |
| `make epubcheck-with-cover` | Validates the with-cover EPUB. |
| `make ace` | Runs the DAISY ACE accessibility checker on the KDP EPUB. Requires `ace`. |
| `make linkcheck` | Runs an external-link checker over `front/`, `body/`, and `back/`. Requires `lychee` by default. |
| `make imagecheck` | Probes publication images with ImageMagick, reports file size and effective PPI at 3.5 inches, and runs `pngcheck` on PNGs when installed. |
| `make cover` | Builds an 80% JPEG derivative from `images/cover.jpg`. Requires ImageMagick 7. |
| `make pdf` | Builds a US Letter PDF proof. Includes the cover when it exists. |
| `make html` | Builds a standalone browser proof. Includes the cover when it exists. |
| `make clean` | Removes `build/`. |
| `make all` | Builds EPUB, validates it with EPUBCheck, and builds PDF and HTML. If EPUBCheck is not installed, run `make epub pdf html`. |
| `python3 scripts/url_cache.py fetch <url>` | Returns cached Markdown/text for a URL, or downloads, converts, caches, and returns it. See §17. |

The output slug defaults to the repository directory name, slugified. Override it with `make BOOK=my-book epub`. The metadata title is separate; the slug is only the output file name.

Build outputs go to `build/`, which is gitignored. The URL cache writes to `var/cache/urls/`, also gitignored. Do not commit generated files.

---

## 4. Toolchain

| Tool | Required? | Use |
|---|---|---|
| **Python 3.9+** | Yes | Checker, sizing estimator, tests, cover-template helper if needed. |
| **Pandoc 3.x** | Yes | EPUB, HTML, and print HTML. |
| **GNU Make** | Yes | Build entry points. |
| **ImageMagick 7 (`magick`)** | For cover | Cover derivative. |
| **WeasyPrint** | For PDF | Print HTML to PDF. |
| **EPUBCheck** | Recommended | EPUB package validation. |
| **ACE (`ace`)** | Recommended | EPUB accessibility check. |
| **`lychee`** | Optional | External-link checking (`make linkcheck`). |
| **`pdftotext` (poppler-utils)** | For URL cache | PDF text extraction for `scripts/url_cache.py`. |
| **`antiword`** | Optional | Legacy `.doc` extraction for the URL cache; `catdoc` and LibreOffice are fallbacks. |
| **`TINYFISH_API_KEY`** | Optional | TinyFish Fetch fallback for blocked or JavaScript-heavy pages. |
| **Kindle Previewer 4** | Manual | Kindle conversion and visual checks. Windows/macOS, or use KDP Online Previewer. |
| **`xmllint`, `pngcheck`** | Optional | Visual asset checks. |

Pandoc's Lua filters run from `tools/`; no separate Lua installation is needed.

---

## 5. The checkers and estimator

`tools/check_book.py` is a Markdown-level checker, not a build. It verifies the things that can be established before rendering.

### What it checks

- **Manifest:** `front/` with a required Introduction and an optional Preface; at least one `body/NN-part/` directory with at least one chapter; contiguous global chapter numbers from 1 to 50 and at most 12 parts; optional part introductions and conclusions with the required first and last position; `back/` with at least one `NN-appendix-a.md` and contiguous appendix letters; optional named back matter (`afterword`, `glossary`, `bibliography`, `references`, `further-reading`, `index`) in the required order; sequential two-digit prefixes within every front, part, and back directory.
- **Outline correspondence:** every manuscript file is linked from `outline.md`; every local outline link resolves; a specific `docs/genres/<genre>.md` link agrees with `metadata.yaml genre:`. These are warnings, so `--strict` fails until the plan and files agree.
- **Status correspondence:** every manuscript file is named exactly and every local status link resolves. This is a warning, so `--strict` fails until the status record covers the manifest.
- **Headings:** exactly one level-one heading; no skipped heading levels; numbered `##` sections are sequential from 1; numbered `###` subsections are sequential within their immediate numbered section; a numbered subsection under an unnumbered section is an error.
- **Notes:** one combined namespace; descriptive keys with the correct prefix; missing, duplicate, and unused definitions; numeric keys; `ibid.`; nested references; citation notes without a “Used for:” annotation; placeholder access dates or example URLs; content after the definitions; a separate Sources or References heading inside a chapter or appendix. A dedicated back-matter works list is exempt.
- **Tables:** header and separator widths; row widths; empty tables; captions, including after a source or notes paragraph; textual references; bold leading cells.
- **Typography:** straight quotation marks and apostrophes in prose; three periods instead of an ellipsis; non-breaking spaces; hard breaks; tabs; hyphenated number ranges; double hyphens. Raw HTML tags are blanked first, so attribute delimiters such as `alt="..."` are not reported.
- **Links:** local Markdown links resolve; heading anchors exist.
- **Images and visuals:** local image targets exist; alt text is present, 140 characters or fewer, and marked decorative with `alt=""`; a meaningful image appears in `visuals.md`; manuscript alt text matches the register; produced/verified register assets exist; the cover is not embedded in the manuscript; visual IDs promised in the outline appear in the register and vice versa.
- **Word count:** body words: prose, headings, table cells, table captions, and table source/notes lines; excludes image captions, image alt text, footnote definitions, link destinations, and fenced or inline code. This is the count `make budget` uses; text pages are a separate planning allowance.

### What it does not check

- Whether evidence supports a claim.
- Whether a quotation matches its edition.
- Whether a scene is documented.
- Whether a table fits a typeset page or a Kindle screen.
- Whether a genre's required modules are present; module names are prose, and legitimate omissions are recorded in the outline.
- Whether the outline budget is realistic; `make budget` checks the arithmetic and the current word count, not the plan, and `estimate_book.py` produces a calibrated allowance rather than a measured length.
- Whether a register caption, source line, or credit matches the asset's actual content.
- Whether rendered note links and return links work.
- Whether the data in a verified CSV is true; `check_data.py` checks record consistency, not the source.
- Whether the book is ready to publish.

Those are Stage 7 and Stage 9 checks in [`docs/writing-process.md`](docs/writing-process.md). A passing checker means the Markdown is structurally sound, not that the book is checked.

### Commands

```bash
python3 tools/check_book.py                  # full manifest, errors fail
python3 tools/check_book.py --strict         # warnings also fail
python3 tools/check_book.py --json           # machine-readable report
python3 tools/check_book.py --quiet          # only findings and summary
python3 tools/check_book.py body/01-part/01-chapter-1.md
```

Exit status is 0 when the check passes, 1 when it fails, and 2 for invalid usage. `make check` runs the strict full-manifest check.

Report codes such as `note-missing-definition`, `table-ragged`, `outline-missing-entry`, and `status-missing-entry` are stable identifiers and may be cited in review notes. `INFO` findings, such as a table without a caption, are reported but never fail the run.

### Tests

Run the tool tests with:

```bash
make test
# or
python3 -m unittest discover -s tools -p 'test_*.py'
```

Add a failing test before changing a check. Keep the checker's report codes stable; they are referenced by the docs and by review notes.

### The data checker

`tools/check_data.py` validates each `data/<owner>/` record:

- the required README, contract, ledger, cell, checks, and exceptions files;
- CSV headers, non-empty values, unique `(row_id, column_id)` pairs, status vocabulary, and ledger/cell cross-references;
- `panel = —` when the table has no panels;
- ledger row count, cell column count, and row labels against the captioned manuscript table;
- a link from `status.md` to every `data/<owner>/` record.

```bash
make check-data                              # strict full check
python3 tools/check_data.py                  # errors fail
python3 tools/check_data.py --strict         # warnings also fail
python3 tools/check_data.py --json           # machine-readable report
```

`make check` stays Markdown-focused; `make check-data` is the Stage 5/8 data gate. A passing data check does not prove that a value is true, only that the record and the printed table agree.

### The budget checker

`tools/check_budget.py` reads the `Component | Words | Text pages` table in `outline.md` and the measure stated there (for example, “500 words per text page”). It counts body words with the same function as the structural checker, maps `Preface`, `Introduction`, `Part N Introduction`, `Part N Conclusion`, `Chapter N`, `Appendix X`, and named back-matter rows to manuscript files, and computes text pages as `ceil(words ÷ measure)` per line. Aggregate rows are accepted for `Chapters`, `Appendices`, `Part introductions`, `Part conclusions`, and `Back matter` when no individual rows for that group are present; if both appear, the aggregate is ignored with a warning. Every manuscript file must have an individual row or belong to an aggregate group, or the checker reports `budget-file-unmapped`. The total is the sum of the rounded lines plus fixed front/back-matter allowances.

```bash
make budget                                  # report drift, warnings do not fail
make budget-check                            # warnings fail
python3 tools/check_budget.py --json         # machine-readable report
```

The tool checks arithmetic and agreement with the current draft; it does not prove that the budget is realistic. The measured PDF at release is still the final check.

### The sizing estimator

`tools/estimate_book.py` produces the planning allowance that seeds the outline budget. It is calibrated from one finished 50-chapter book and uses the same body-word definition and, by default, the same 500-words-per-text-page measure as `check_book.py` and `check_budget.py`; `--words-per-page` changes the measure.

Defaults: 20 chapters at 18 pages (9,000 words) in five parts, a 1,000-word part introduction and a 500-word part conclusion per part, a 20-page (10,000-word) Introduction, three 15-page (7,500-word) appendices, and 10 front/back pages. An optional preface is excluded by default; add it with `--preface-pages` or `--preface-words`. Named back matter is added with `--back-matter`. The formula is `pages ≈ 30 + 3p + 18k + 15m + b` and `body words ≈ 10,000 + 1,500p + 9,000k + 7,500m + back-matter words`, where `p` is the part count and `b` is the named back-matter allowance. The 30 pages are 10 front/back pages plus the 20-page Introduction. The word formula excludes generated front/back matter and an optional preface, because the checker does not count generated pages.

```bash
make sizing
python3 tools/estimate_book.py --chapters 30 --parts 6 --appendices documents,chronology,guide
python3 tools/estimate_book.py --back-matter glossary,bibliography
python3 tools/estimate_book.py --target-pages 600 --appendices documents,chronology,guide
python3 tools/estimate_book.py --markdown      # outline-ready budget table
python3 tools/estimate_book.py --json          # machine-readable report
python3 tools/estimate_book.py --types         # appendix and back-matter menus
```

`--appendices` takes types (`documents,chronology,guide`), a count (`3`), or `none`; a type may carry an explicit page allowance (`documents:25`). `--back-matter` takes named types (`glossary,bibliography`), a count, or `none`; choose at most one of bibliography, references, and further-reading. A glossary, works list, further-reading guide, or index is not an appendix. The menus, genre planning defaults, and calibration caveats are in [`docs/sizing.md`](docs/sizing.md). The estimator does not read `outline.md`; paste its `--markdown` table into the outline and let `make budget` compare the draft with the plan.

---

## 6. Build pipeline

### Source order

The Makefile reads:

1. `front/` files, sorted by two-digit prefix (optional Preface, then Introduction)
2. `body/` part directories, sorted by two-digit part number
3. Within each part, files sorted by two-digit prefix (part introduction, chapters, part conclusion)
4. `back/` files, sorted by two-digit prefix (afterword, appendices, named back matter)

Do not rely on directory listing order. If a file is missing or misnamed, the build will omit it or the checker will fail.

### Pandoc

The common flags are:

```make
PANDOC_FLAGS := --metadata-file=metadata.yaml --toc --toc-depth=1
```

The EPUB target adds:

```make
--split-level=1
--lua-filter=tools/epub-links.lua
--lua-filter=tools/table-accessibility.lua
--css=styles/epub.css
```

`DEDUPE_NOTES=1` adds `--lua-filter=tools/dedupe-notes.lua` before the table filter. The default is off.

- `--split-level=1` makes each level-one heading its own spine item.
- `epub-links.lua` strips parent-relative repository links such as `../README.md` from the EPUB. Those links are for editorial navigation, not the reader.
- `table-accessibility.lua` moves a following `**Caption.**` paragraph into the table caption and promotes a bold leading body cell to `<th scope="row">`. It runs after the other filters and applies to HTML, PDF, and EPUB.
- `dedupe-notes.lua` is opt-in. It prints each distinct note once and replaces later references with a link to the first note. It has a backlink limitation and a cross-chapter body-text collision risk described in [`docs/kindle.md`](docs/kindle.md#93-the-repeated-note-problem). Test repeated notes in Kindle Previewer before enabling it.
- `tools/epub_metadata.py` injects the accessibility metadata from `tools/epub-metadata.xml` into the EPUB package document, adds the package `xml:lang`, and adds the DPUB ARIA roles that Pandoc omits for the TOC, note references, and notes. Pandoc 3.1.11 does not emit arbitrary `schema:` metadata itself. EPUBCheck and ACE verify the resulting package.
- `styles/epub.css` deliberately leaves body typography to the reader. Do not add a body font, size, line height, color, background, or justification.

The build reads two-digit-prefixed files from `front/`, each `body/NN-part/`, and `back/`. A file such as `my-chapter-notes.md` has no valid two-digit prefix and is not included; the checker warns about it as an extra file. Do not loosen the Makefile glob to make a stray file build.

### Cover policy

- `make epub` builds the KDP EPUB **without** a cover. KDP adds the marketing cover uploaded during title setup.
- `make epub-with-cover` builds a separate wide-distribution EPUB with `--epub-cover-image`. It requires `images/cover.jpg`.
- `make pdf` and `make html` include a cover page when `images/cover.jpg` exists. The cover HTML is generated from `tools/cover.template` and `metadata.yaml`, so the alt text comes from `cover-image-alt`.
- `make cover` builds an 80% JPEG derivative in `build/images/cover.jpg` for proofs and the with-cover edition.
- If no cover exists, the EPUB still builds, and the PDF/HTML proofs build without a cover. Do not add a placeholder cover to the manuscript.

### Styles

| File | Use |
|---|---|
| `styles/epub.css` | Reflowable Kindle EPUB. Minimal, reader-controlled body typography. |
| `styles/html.css` | Browser proof. Expressive, with a masthead, TOC, zebra tables, and highlighted notes. |
| `styles/pdf.css` | US Letter PDF proof. About 500 words per page at the default settings. |

Keep the EPUB sheet stricter than the proof sheets. A style that looks good in the browser may violate KDP's body-text rules.

### Build outputs

| Output | Path |
|---|---|
| KDP EPUB | `build/$(BOOK).epub` |
| With-cover EPUB | `build/$(BOOK)-with-cover.epub` |
| PDF | `build/$(BOOK).pdf` |
| Browser proof | `build/$(BOOK).html` |
| Print HTML | `build/$(BOOK)-print.html` |
| Cover derivative | `build/images/cover.jpg` |

`build/` is gitignored. Do not edit a file in `build/` and expect the change to survive; edit the source.

---

## 7. Repository rules

1. **Keep the invariant system generic.** Do not add a book-specific chapter title, author, visual, or dataset to `docs/`, `styles/`, `tools/`, or `Makefile`. Put it in the root, `front/`, `body/`, `back/`, `data/`, or `images/`.
2. **One H1 per manuscript file.** The H1 carries the unit number or letter and the title; the preface, glossary, and other named back matter carry their title only.
3. **Stable file names.** Do not rename or renumber a file to repair a citation. Repair the citation and the planning records.
4. **Stable note keys.** Use the unit prefix (`preface-`, `intro-`, `partNN-`, `chNN-`, `app-a-`, `glossary-`) and descriptive names. Do not use numeric keys.
5. **One combined note list.** No separate `## Sources`, `## References`, or bibliography heading inside a chapter or appendix. A dedicated back-matter works list (`back/NN-bibliography.md`, `NN-references.md`, or `NN-further-reading.md`) is the one exception; it is a reader's guide, not an evidence ledger for a chapter's claims.
6. **Update coupled records together.** When scope, structure, a visual, or a table changes, update `outline.md`, the affected part, chapter, appendix, or back-matter file, `status.md`, and `visuals.md` or `data/` in the same change.
7. **Do not claim a check you did not run.** A passing `make check` is not a fact-check. An EPUB build is not a Kindle Previewer pass.
8. **Do not commit restricted data.** Follow [`docs/data.md`](docs/data.md), [`docs/visuals.md`](docs/visuals.md#8-rights-and-provenance), and [`docs/evidence.md`](docs/evidence.md#10-ethics-consent-and-legal-risk). Consent forms, identifying keys, and restricted source files stay outside the repository.
9. **Keep the template runnable.** `make check`, `make check-data`, `make budget-check`, `make test`, and `make epub` should pass on a clean checkout; `make sizing` should produce the default estimate. If you add a required file or tool, update the docs and the checker.
10. **Prefer the dedicated tools.** Read and edit repository files with the file tools, not shell redirection, unless a shell command is the right tool for the job.
11. **Treat sizing as a planning hypothesis.** The estimator and `docs/sizing.md` produce an allowance, not a measured page count. Record the assumptions in `outline.md`, reconcile with `make budget` as the draft grows, and measure the PDF at release. Do not present the estimate as a guarantee or as a Kindle Previewer result.

---

## 8. Adding a part

Part divisions are mandatory. A book has one to twelve parts, and every chapter lives inside a part.

1. Decide the part number. Append the new part as the next number unless the outline reserves the slot. Inserting a part in the middle renumbers the part directories and the local file prefixes; this is a coordinated change and should be avoided after drafting.
2. Add the part entry to `outline.md` with its directory, purpose, chapters, part argument, framing plan, and word targets.
3. Create `body/NN-part/` with a two-digit part number.
4. Add a part introduction (`00-part-introduction.md`) if the part needs a visible opening, and a part conclusion (`NN-part-conclusion.md`) if it needs a closing synthesis. Both are optional; a part with neither is a silent grouping and does not appear in the book's TOC.
5. Add a row for each part file to `status.md` with status `seeded` and the initial blocker.
6. Use the note prefix `partNN-` for both framing files.
7. Run `python3 tools/estimate_book.py` with the new part count and update the budget table in `outline.md` §8.
8. Run `make check`. Resolve missing outline entries, prefix sequence errors, and part-order findings.

A part with no chapter, a part introduction that is not first, or a part conclusion that is not last is an incomplete change.

### Part length

At the calibrated 9,000-word chapter, a part of three to six chapters is about 27,000–54,000 words. A part introduction is normally 500–1,500 words; a part conclusion is normally 300–800 words and should be shorter than the introduction. Do not let a part conclusion become an unplanned chapter. A book's length band is a planning decision: Short is 8–15 chapters, Medium is 16–30, Long is 31–50.

---

## 9. Adding a chapter

1. Decide the chapter number. Append the new chapter as the next number unless the outline already reserves the slot. Inserting a chapter in the middle renumbers every later chapter and is a coordinated change; avoid it after drafting.
2. Add the chapter entry to `outline.md` with its file link, title, claim, sections, visuals, data, bridge, and word target.
3. Choose the part that owns the chapter. The chapter file's two-digit prefix is its position inside that part; the chapter number in the file name is global and need not match the prefix. `body/02-part/01-chapter-3.md` is valid.
4. If the chapter count or part count changes, rerun `python3 tools/estimate_book.py` with the new counts and back-matter program, and update the budget table in `outline.md` §8.
5. Create the chapter file inside its part with one H1 and the architecture headings selected in the outline.
6. Add a row to `status.md` with status `seeded` and the initial blocker.
7. Use the note prefix `chNN-`, where `NN` is the global chapter number.
8. Run `make check`. Resolve missing outline entries, prefix sequence errors, chapter sequence errors, and note warnings.
9. Do not rename the appendices; they use letter names and stay in place.

A chapter file that is added without an outline entry and a status row is an incomplete change. The checker requires global chapter numbers 1–50 in reading order and at most 50 chapters.

## 10. Adding a preface

A preface is optional. When absent, the Introduction is `front/00-introduction.md`. When present, the Preface is `front/00-preface.md` and the Introduction moves to `front/01-introduction.md`.

1. Add a preface entry to `outline.md` with its purpose and word target.
2. If the Introduction is currently `front/00-introduction.md`, rename it to `front/01-introduction.md`; update every link in `outline.md`, `status.md`, and any chapter cross-reference in the same change.
3. Create `front/00-preface.md` with one H1 and no chapter number.
4. Add a `Preface` row to the budget table, or run `python3 tools/estimate_book.py --preface-pages ...` and paste its row; the 10-page front/back allowance does not include the preface.
5. Add a row to `status.md`.
6. Use the note prefix `preface-`.
7. Run `make check`. The preface is built before the Introduction and appears at TOC depth 1. Do not raise `--toc-depth` to manufacture entries.

---

## 11. Adding an appendix

1. Add the appendix entry to `outline.md` with its file link, purpose, contents, data or visual dependencies, and page target. Name its [sizing key](docs/sizing.md#4-appendix-type-menu) and rerun `python3 tools/estimate_book.py` if the appendix set or type changes.
2. Create `back/NN-appendix-<next-letter>.md` with one H1. `NN` is the next two-digit file position in `back/`; the letter is the contiguous appendix letter.
3. Add a row to `status.md`.
4. Use the note prefix `app-<letter>-`.
5. If the appendix contains data tables, create `data/appendix-<letter>/` following [`docs/data.md`](docs/data.md).
6. If it contains visuals, add register rows to `visuals.md` following [`docs/visuals.md`](docs/visuals.md).
7. Run `make check` and, when the appendix contains a data table, `make check-data`. The checker requires contiguous appendix letters starting at `a`.

Appendices are lettered, not numbered. Adding an appendix does not renumber the chapters, the parts, or the other appendices. A glossary, bibliography, references list, further-reading guide, or index is not an appendix; see below.

---

## 12. Adding named back matter

Named back matter is any reader-facing file in `back/` that is not an appendix. The supported names are:

| Name | File | Use |
|---|---|---|
| Afterword | `NN-afterword.md` | A short closing essay after the main text. Must precede the appendices. |
| Glossary | `NN-glossary.md` | Terms the book uses in a specialized way. Must follow the appendices. |
| Bibliography | `NN-bibliography.md` | A works list. Must follow the appendices. |
| References | `NN-references.md` | A works list. Choose this or Bibliography or Further reading, not more than one. |
| Further reading | `NN-further-reading.md` | An annotated reader's guide. Choose this or Bibliography or References. |
| Index | `NN-index.md` | A curated HTML index of links to headings or anchors. |

1. Add the entry to `outline.md` with its file link, purpose, contents, and word target.
2. Put the file after the appendices in `back/` (except an afterword, which goes before them) and give it the next two-digit prefix.
3. Add a row to `status.md`.
4. Use the name as the note prefix: `glossary-`, `bibliography-`, `references-`, `further-reading-`, `afterword-`, or `index-`.
5. Run `python3 tools/estimate_book.py --back-matter glossary,bibliography` (or the relevant types) and update the budget row.
6. Run `make check`. The checker enforces at most one works list, one file per named type, and the back-matter order.

A glossary is not an appendix. A works list is not a second note list: keep claim citations in the combined notes at the end of each chapter or appendix.

---

## 13. Adding a genre document

1. Choose the closest existing document in `docs/genres/`. For an academic or humanities book, copy the closest academic document, with `docs/genres/history.md` as the worked model. For a trade or practical book, copy the closest trade document, such as `self-help.md`, `business.md`, or `cooking.md`.
2. Replace the genre-specific commitments, required modules, evidence rules, narrative conventions, terminology, numbers, and pitfalls. Keep the nine-section structure and the links to `../book-design.md`, `../sizing.md`, `../evidence.md`, `../style.md`, `../visuals.md`, `../writing-process.md`, and the genre index.
3. Add the new document to the correct table in `docs/genres/README.md`, to the genre list in the document map row in this file, and to the documentation table in `README.md`.
4. Link it from `docs/book-design.md` §10 if it expands the available list.
5. Name the genre document in `outline.md` and record any module exceptions. For a practical genre, use the practical chapter template in `outline.md` §4.3 rather than the academic debate and study-question modules.
6. Do not edit an existing genre document to serve a different genre.

The genre document should answer: which modules are required, what counts as evidence, what voice and tense are conventional, which appendices the genre commonly needs and with which sizing keys, what the characteristic failures are, and what a finished unit looks like.

---

## 14. Adding a visual or a table

### Visual

1. Apply the six-question test in [`docs/visuals.md`](docs/visuals.md#2-does-the-visual-earn-its-place).
2. Add a register row to `visuals.md`.
3. Put the editable master in `images/source/` and the publication asset in `images/maps/`, `images/figures/`, or `images/photos/`.
4. Add the caption, source line, credit, and alt text to the manuscript as HTML.
5. Test at 3.5 inches and in grayscale.
6. Run `make check`, `make imagecheck`, and build the EPUB/PDF to verify the image path.

### Table

1. Write the table's claim and contract in `data/<owner>/contract.md`.
2. Create the ledger and cell files following [`docs/data.md`](docs/data.md).
3. Verify every cell, including every row-label cell, and record the checks.
4. Draft the Markdown table from the verified data, with a caption, source line, and textual reference.
5. Test at the Kindle font size and split it if it fails.
6. Run `make check-data`; update `outline.md` and `status.md`.

---

## 15. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `make check` reports `file-missing` | The Introduction, a chapter, or an appendix is not seeded. | Create the missing file or remove it from the outline. |
| `part-missing` / `part-sequence` | `body/` has no part directory, or the part numbers have a gap. | Create contiguous `body/01-part/`, `body/02-part/`, … directories. |
| `part-chapter-missing` | A part has framing but no chapter. | Add a chapter to the part or merge the framing into a neighboring part. |
| `part-introduction-order` / `part-conclusion-order` | The framing file is not first or last in the part. | Renumber the files so the introduction is `00` and the conclusion is last. |
| `file-sequence` | A directory's two-digit prefixes skip a number. | Renumber the files contiguously from `00`. |
| `chapter-sequence` / `chapter-order` | Global chapter numbers are not 1–N in reading order. | Renumber the chapter suffix and move the file to the correct part position. |
| `chapter-limit` / `part-limit` | The manuscript exceeds 50 chapters or 12 parts. | Merge or split chapters, or split the project; do not raise the cap casually. |
| `back-matter-order` | A glossary or works list precedes the appendices, or an afterword follows them. | Move the file: afterword before appendices; glossary and works lists after them. |
| `back-matter-duplicate` | More than one works list, or more than one file of the same named type. | Keep one of bibliography, references, or further-reading, and one of each other named type. |
| `outline-missing-entry` | A manuscript file is not linked from `outline.md`. | Add the file link to the outline. |
| `status-missing-entry` | A manuscript file is not listed in `status.md`. | Add a status row for the file. |
| `data-status-missing` | A `data/<owner>/` record is not linked from `status.md`. | Add a row to §3 of `status.md` with the dataset link and status. |
| `note-used-for` | A citation note has a URL but no `Used for:` annotation. | Add a concise “Used for:” description. |
| `note-placeholder-date` / `note-placeholder-url` | A citation note still contains a template placeholder. | Fill in the access date or replace the example URL with the consulted source. |
| `separate-sources` | A `## Sources` or `## References` heading exists. | Move the details into the combined note list and remove the heading. |
| `note-numeric-key` | A note key is numeric. | Rename it to a descriptive key with the unit prefix. |
| `note-duplicate-definition` | The same key is defined twice. | Keep one definition; use a distinct key for a different passage or qualification. |
| `straight-double-quote` / `straight-apostrophe` | Typographic quotes were not converted. | Use curly quotation marks and apostrophes. |
| `hyphen-range` | A number range uses a hyphen. | Use an en dash: 1861–65. |
| `table-reference` | A captioned table is never cited in the text. | Cite it by number before or after the table. |
| `table-leading-cell` | A body row's first cell is not bold. | Bold the leading cell. |
| `outline-link-missing` | A local link in `outline.md` does not resolve. | Repair the path or remove the promise. |
| `status-link-missing` / `status-missing-entry` | A status link is broken or a manuscript file is not named exactly. | Use the exact `front/...`, `body/.../...`, or `back/...` path. |
| `metadata-genre` | `metadata.yaml genre:` does not match the specific genre document named in the outline. | Set the field to the document stem, such as `history`. |
| `image-missing` / `image-alt-missing` / `image-alt-length` | The image path is wrong, alt text is absent, or alt text exceeds 140 characters. | Fix the path and alt text; use `alt=""` only for decorative images. |
| `visual-not-registered` / `visual-promise-missing` / `visual-not-in-outline` / `visual-alt-mismatch` / `visual-asset-missing` | The manuscript image and `visuals.md` disagree, a promised visual is missing, or a produced asset is absent. | Add or correct the register row, the outline promise, and the asset. |
| `cover-in-manuscript` | The marketing cover appears in a chapter. | Remove it; KDP adds the cover during title setup. |
| `data-row-count` / `data-column-count` / `data-row-label` | The ledger or cell file disagrees with the printed table. | Rebuild the table from the record or correct the record; run `make check-data`. |
| `budget-table-missing` / `budget-measure-missing` | The outline has no budget table or no words-per-page measure. | Add the Component / Words / Text pages table and a measure such as “500 words per text page.” |
| `budget-words` / `budget-pages` / `budget-total-*` | The outline budget and the checker count disagree. | Update the outline, or reconcile the draft; run `make budget`. |
| `budget-aggregate-duplicate` | The budget lists both an aggregate row and individual rows for the same group. | Keep one form so the total is not counted twice. |
| `budget-aggregate-empty` | An aggregate row has no manuscript files to compare yet. | Seed the files, or leave the row as the planning estimate until the manifest exists. |
| `budget-file-unmapped` | A manuscript file has no individual budget row and is not in an aggregate group. | Add a row for the file, or use the matching aggregate row. |
| `budget-row-unmapped` | A budget row has pages but names no manuscript file or aggregate group. | Correct the component name, or use the `Front/back matter` row for generated pages. |
| `estimate_book.py` says the target is below the fixed allowance | The page target cannot cover the Introduction, part framing, appendices, and front/back matter. | Lower the fixed allowance, add chapters to the target, or choose an earlier chapter-count plan. |
| `estimate_book.py` says an appendix or back-matter type is unknown | The type is not in the menu and is not an alias. | Run `python3 tools/estimate_book.py --types`; use a listed key or `generic`. A glossary is `--back-matter`, not `--appendices`. |
| The sizing estimate and the PDF differ by a lot | Text pages exclude notes, images, captions, and code; the PDF includes them, and dense tables may typeset differently. | Compare like with like, record the difference, and budget the missing space separately. Do not edit the estimate to match the PDF. |
| `make epub-with-cover` fails | `images/cover.jpg` is missing. | Add the cover master or use `make epub`. |
| `make pdf` or `make html` has no cover | No `images/cover.jpg`. | Add the cover; the proof builders then include it. |
| Pandoc cannot find an image | The path is wrong relative to the manuscript file. | From `front/` or `back/`, use `../images/...`; from `body/NN-part/`, use `../../images/...`. Verify in EPUB and PDF. |
| EPUBCheck reports a missing resource | A local link points outside the EPUB package. | Use the EPUB links filter for repository links; keep reader-facing links internal. |
| Kindle Previewer is unavailable | It runs on Windows/macOS. | Use KDP Online Previewer or a supported machine. |
| WeasyPrint fails on fonts | A font is missing. | Install the font or change the PDF stylesheet to an available family. |
| WeasyPrint warns about `gap` and `overflow-x` | Pandoc's default HTML template includes a small CSS block for multi-column layouts that WeasyPrint does not support. `styles/html.css` also has a screen-only `overflow-x` rule, but the PDF build links `styles/pdf.css`, not `html.css`. | No action; the rules are ignored and do not affect the PDF. |
| Output file has the wrong name | The directory name is not the desired slug. | Run `make BOOK=my-book epub`. |

---

## 16. What not to do

- Do not edit `build/` outputs; edit the source and rebuild.
- Do not add a second outline, status table, or visual register. Keep one authoritative file of each kind.
- Do not use `README.md` as the plan; the plan is `outline.md`.
- Do not put book-specific content in `docs/`. Use a genre document or a root book-specific file.
- Do not add a cover to the KDP EPUB; KDP adds the marketing cover.
- Do not label a glossary, bibliography, references list, further-reading guide, or index as an appendix. Use named back matter.
- Do not create a chapter outside a `body/NN-part/` directory or a prose part without a part directory.
- Do not use fixed body typography in `styles/epub.css`.
- Do not use an image of a table. Use HTML.
- Do not hand-edit the generated EPUB to add table captions or row headers; fix the Markdown and let `tools/table-accessibility.lua` run.
- Do not claim the KDP source pages were rechecked when only the template's source snapshot was updated.
- Do not claim that EPUBCheck proves the Kindle conversion will pass.
- Do not present the sizing estimate as a measured page count or use it to overrule `make budget` and the PDF proof.
- Do not delete a citation or a scholarly caveat to make the book look finished.
- Do not commit secrets, restricted datasets, or third-party assets without a recorded rights basis.

---

## 17. Web research cache

`scripts/url_cache.py` is a local URL cache for research. It converts HTML, PDF, DOC, DOCX, ODT, RTF, and EPUB into Markdown or plain text, stores the result under `var/cache/urls/pages/`, and indexes it in `var/cache/urls/manifest.json`. Manifest updates take an exclusive file lock and replace the JSON atomically, so parallel fetches do not corrupt the index. `var/cache/` is gitignored. The script uses only the Python standard library and Debian command-line converters.

The cache saves repeated page hits and tokens. It is a working aid, not a source of truth: verify quotations, numbers, and time-sensitive claims against the live source, and record the access date in the note.

### Setup

```bash
sudo apt update
sudo apt install -y pandoc poppler-utils antiword
# Optional legacy .doc fallbacks:
sudo apt install -y catdoc libreoffice-writer-nogui
export TINYFISH_API_KEY="..."
```

`pandoc` handles HTML, DOCX, ODT, RTF, and EPUB; `pdftotext` (`poppler-utils`) handles PDF; `antiword` handles legacy DOC. `catdoc` and LibreOffice are optional fallbacks. The TinyFish key is optional and is used only when direct HTTP or conversion fails, or when `--tinyfish` is passed.

### Commands

| Command | What it does |
|---|---|
| `python3 scripts/url_cache.py fetch "<url>"` | Return the cached file path, or download, convert, cache, and return it. |
| `python3 scripts/url_cache.py get "<url>"` | Cache-only lookup. Exits 0 on a hit and 1 on a miss. |
| `python3 scripts/url_cache.py put "<url>"` | Save Markdown/text from stdin (or `--file`) as the cache entry. |
| `python3 scripts/url_cache.py list` | List cached URLs. |
| `python3 scripts/url_cache.py rm "<url>"` | Remove one entry. |

Useful flags: `--content` prints the cached text, `--json` prints the manifest entry, `--max-age HOURS` rejects stale entries, `--refresh` re-fetches, and `--tinyfish` uses the TinyFish Fetch API directly. Set `URL_CACHE_DIR` to put the cache somewhere other than `var/cache/urls/`.

URLs are normalized by lowercasing the scheme and host, adding a trailing slash when the path is empty, and dropping the fragment. Query strings are kept, so `?page=1` and `?page=2` are separate entries. Only `http` and `https` are accepted.

### Web URL caching policy

Before calling TinyFish `fetch_content` or browser tools on a specific URL:

1. Run `python3 scripts/url_cache.py fetch "<url>"` through the shell.
   - If it succeeds, read the returned file under `var/cache/urls/pages/` with the `read` tool instead of calling TinyFish.
2. Use TinyFish only if the script fails (for example, a JavaScript-heavy SPA, a login wall, or an anti-bot block), or when you are doing discovery with TinyFish Search.
3. Whenever you retrieve page content through TinyFish MCP, save the extracted content immediately:

   ```bash
   python3 scripts/url_cache.py put "<url>" --source tinyfish-mcp <<'EOF'
   <markdown content>
   EOF
   ```

   Save the full extracted body, not a summary. If the MCP result is a JSON envelope, save its extracted `text` field rather than the envelope. If the content contains a line equal to `EOF`, write it to a file and use `--file` instead.

If `TINYFISH_API_KEY` is set, `fetch` falls back to the TinyFish Fetch API automatically when direct HTTP or conversion fails. Do not commit the key, the cached pages, or restricted/paywalled text; `var/cache/` is local and gitignored. The cache does not bypass logins or access controls; use pages you may lawfully read and cite.
