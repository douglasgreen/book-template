# The Writing Process

**Purpose.** Define the stages a non-fiction book passes through, the saved output of each stage,
and the gate that must be met before the next stage begins.

**Audience.** The author, editor, research assistant, or AI agent working on the book.

**Use this when.** Starting a book, resuming work, deciding what to do next, or reporting progress.
This is the index to the rest of the system: each stage links to the document that governs its
details.

**Related documents.** [Book design](book-design.md) · [Sizing](sizing.md) · [Evidence](evidence.md)
· [House style](style.md) · [Data](data.md) · [Visuals](visuals.md) ·
[Kindle requirements](kindle.md) · [Genre conventions](genres/README.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Contents.** [Principles](#1-principles) · [Stage map](#2-stage-map) ·
[Setup](#3-stage-0--set-up-the-book) · [Plan](#4-stage-1--plan-the-book) ·
[Seed](#5-stage-2--seed-every-manuscript-file) · [Research](#6-stage-3--research-each-unit) ·
[Draft](#7-stage-4--draft-the-prose) · [Data](#8-stage-5--build-the-data-tables) ·
[Visuals](#9-stage-6--produce-the-visuals) · [Check](#10-stage-7--check-each-unit) ·
[Integrate](#11-stage-8--integrate-the-book) · [Release](#12-stage-9--build-and-release) ·
[Status](#13-status-vocabulary) · [Scope](#14-scope-discipline-and-reporting) ·
[Acceptance](#15-whole-book-acceptance-checklist)

---

## 1. Principles

1. **A stage is a deliverable, not a mood.** Do not turn a plan into supposedly finished prose in
   one pass. Each stage leaves a file or a record that the next stage can inspect.
2. **Plan the whole book before seeding it; seed the whole book before expanding a chapter.** This
   keeps scope, chapter count, appendices, and the visual and data programs coherent.
3. **Evidence before assertion.** Research and citation are part of the outline, not a cleanup pass
   after drafting.
4. **Kindle constraints are design inputs.** Chapter length, table width, image count, note
   placement, and typography are decided in the plan, not repaired at upload. See
   [book design](book-design.md) and [Kindle requirements](kindle.md).
5. **`outline.md` is the plan; `status.md` is the state.** Do not maintain two competing plans. When
   scope, structure, a visual, or a table changes, update the outline, the affected part, chapter,
   appendix, or back-matter file, and the status record in the same change.
6. **The checker checks structure, not truth.** A passing `make check` does not prove that a
   citation supports a claim, that a scene is documented, or that a table fits a screen. Those are
   Stage 7 checks.
7. **One request, one scope.** If asked to outline, stop with an outline. If asked to draft, do not
   describe the result as checked. Report the stage reached, the checks actually performed, and the
   remaining blockers.
8. **Do not destroy existing work to recreate an earlier stage.** For an existing book, audit and
   reconcile the plan before resuming the relevant stage.

---

## 2. Stage map

| Stage | Name                       | Primary output                                                                                                                                                                                                                                              | Can run alongside | Gate to leave the stage                                                                                                                                                                                                                                 |
| ----: | -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **0** | Set up the book            | Configured book directory: `metadata.yaml`, `README.md`, `outline.md`, `status.md`, `visuals.md`                                                                                                                                                            | —                 | The book has a title, author, genre, and an empty but valid plan.                                                                                                                                                                                       |
| **1** | Plan the book              | Complete `outline.md`, skeleton `status.md`, initial `visuals.md`                                                                                                                                                                                           | —                 | Every manuscript file has an outline entry; the part count, chapter count, appendices, named back matter, visual program, data program, and budget reconcile. The outline records “No preface” and “No index” unless either was specifically requested. |
| **2** | Seed every manuscript file | `front/00-introduction.md` (or `01-introduction.md` after a specifically requested preface), every `body/NN-part/` directory with its chapters and optional framing, appendices, and named back matter in `back/` (an index only if specifically requested) | —                 | Every file exists, contains its own outline entry, and passes structural checks.                                                                                                                                                                        |
| **3** | Research each unit         | Researched outline with an evidence trail in each manuscript file                                                                                                                                                                                           | 5, 6              | Every substantive claim has a named citation note; quotations have editions and locators; gaps are marked.                                                                                                                                              |
| **4** | Draft the prose            | Full prose draft of each manuscript unit                                                                                                                                                                                                                    | 5, 6              | The planned architecture is present; citations remain attached; the unit is `drafted`, not `checked`.                                                                                                                                                   |
| **5** | Build the data tables      | `data/<owner>/` ledger and cell records; drafted part, chapter, appendix, or back-matter tables                                                                                                                                                             | 3, 4              | Every printed cell is verified or explicitly unavailable; arithmetic and cross-table checks pass.                                                                                                                                                       |
| **6** | Produce the visuals        | Publication assets in `images/`; complete `visuals.md` register rows                                                                                                                                                                                        | 3, 4              | Every promised visual is produced or removed from the promise; caption, alt text, rights, and source line are recorded.                                                                                                                                 |
| **7** | Check each unit            | Review record in `status.md` and, where needed, editorial notes                                                                                                                                                                                             | —                 | Evidence, quotations, reasoning, chronology, references, visuals, language, and rendering passes are complete.                                                                                                                                          |
| **8** | Integrate the book         | Whole-book reconciliation record                                                                                                                                                                                                                            | —                 | Introduction, part framing, chapters, appendices, named back matter, visuals, data, and status agree; affected checks are rerun.                                                                                                                        |
| **9** | Build and release          | EPUB, PDF/HTML proofs, validated package, KDP metadata                                                                                                                                                                                                      | —                 | Builds pass; Kindle-specific checks are complete; remaining limitations are reported.                                                                                                                                                                   |

Stages 5 and 6 can run in parallel with research and drafting, but their outputs must be complete
before Stage 7. A book with no data tables or visuals still records that decision in `outline.md`,
`visuals.md`, and `status.md`; an empty program is a decision, not an omission.

---

## 3. Stage 0 — Set up the book

**Purpose.** Create one book directory inside the series without touching the invariant documents in
`docs/`.

**Do:**

1. From the repository root, create the book directory with `make new-book BOOK=bookNN`, or copy
   `book01/` to the next free `bookNN/` name and reset its records.
2. Update `bookNN/metadata.yaml`: title, subtitle, author, rights, language, genre, and
   `cover-image-alt`.
3. Replace the demonstration text in `bookNN/README.md` with a short overview of the book and links
   to its book-specific documents.
4. Choose a genre document from the [genre index](genres/README.md) or write a new
   `docs/genres/<genre>.md` from the closest model. Record the choice in the book's `outline.md`.
5. Fill the book-specific header of `bookNN/outline.md`: guiding question, thesis, audience, scope,
   research cutoff, and through-lines.
6. Create the initial `bookNN/status.md` and `bookNN/visuals.md` from their templates.
7. Replace the demonstration manuscript when the real outline is ready. Do not edit `docs/`,
   `AGENTS.md`, `styles/`, or `tools/` to fit one book unless the system itself needs to change.
8. Add the book to the series table in [`README.md`](../README.md).

**Exit check.** The book directory has a title, author, genre, and a plan that is ready to be
filled. The invariant documents are unchanged.

---

## 4. Stage 1 — Plan the book

**Purpose.** Write the complete book plan in the book's `outline.md` (for example,
[`book01/outline.md`](../book01/outline.md)) before creating manuscript files.

**Do:** Fill every required section of the outline.

1. **Book overview.** Guiding question, thesis, audience, scope, research cutoff, and through-lines.
2. **Structure.** The mandatory parts, the Introduction, every chapter, every appendix, and every
   named back-matter file, with file links and one-sentence purposes. A preface and an index are
   included only when the author specifically requests them; record the request, or the default “No
   preface” and “No index,” in the outline.
3. **Part entries.** For each mandatory part: directory, title, purpose, chapters, part argument,
   part introduction and conclusion plan, and word targets. Every chapter belongs to a part.
4. **Chapter entries.** For each chapter: title, dates or scope, guiding question, provisional
   claim, coverage and exclusions, planned sections, opening, feature box, debate or alternative
   perspectives, visuals and tables, required genre modules, backward connection, next-unit
   hand-off, and word target.
5. **Introduction entry.** Purpose, contents, method, sources and silences, language and
   periodization, reader's route, and page target.
6. **Appendix entries.** Purpose, contents, data or visual dependencies, and page target. Name every
   promised document, dataset, map, or table; do not promise a category. Name the
   [sizing key](sizing.md#4-appendix-type-menu) so the appendix program can be estimated. A
   glossary, works list, further-reading guide, or index is a named back-matter entry, not an
   appendix.
7. **Back-matter entries.** Purpose, contents, and page target for any glossary, bibliography,
   references, further reading, afterword, or index that the book uses. An index is added only when
   specifically requested. Name the [sizing key](sizing.md#4-appendix-type-menu) and choose at most
   one works-list form.
8. **Visual register.** Create the initial rows in the book's [`visuals.md`](../book01/visuals.md)
   for every planned map, figure, and image.
9. **Data register.** List every display table and the `data/<owner>/` directory that will support
   it.
10. **Budget.** Allocate words and text pages; state the words-per-page measure and how it was
    calibrated. Start from [sizing](sizing.md) and `python3 tools/estimate_book.py` with the planned
    part count, chapter count, appendix types, and back-matter set, or use `--target-pages` to solve
    for the chapter count. Include a specifically requested preface with `--preface-pages`; it is a
    manuscript unit, not part of the 10-page front/back allowance. Do not reserve a preface or index
    allowance unless the plan records a request. Paste the `--markdown` table into `outline.md` §8,
    then adjust it to the plan. Text pages are `ceil(body words ÷ measure)` per line, summed, plus
    fixed front/back matter. Exclude images, captions, and notes from the text-page count.
11. **Conventions.** Book-specific names, terms, date systems, units, translation and calendar
    policies, the index decision (“No index” unless specifically requested), answer-key policy, and
    any genre choices that differ from the default.

**Do not:** Draft prose, create manuscript files, or promise visuals that have no register row.

**Exit check.** Every planned manuscript file has an outline entry; the part count, chapter count,
and appendix letters are fixed; the named back-matter set is chosen; the budget reconciles with the
sizing estimate; every visual and display table has an owner; the genre document's required modules
are reflected in the chapter entries.

---

## 5. Stage 2 — Seed every manuscript file

**Purpose.** Create the complete manuscript skeleton from the outline so that no chapter is written
in isolation.

**Do:**

1. Create the Introduction in `front/`, every `body/NN-part/` directory with its chapters and
   optional part framing, every appendix and named back-matter file in `back/`, using the stable
   names in [book design](book-design.md#8-files-and-naming). Create a preface only when
   specifically requested; it is `front/00-preface.md`, and the Introduction is then
   `front/01-introduction.md`. Do not create an index unless it was specifically requested.
2. Copy each unit's own outline entry into its file. Include the title, scope, provisional claim,
   planned sections, opening, feature, debate, visuals, data, and hand-off.
3. Add the chapter architecture headings selected in the outline. Leave the prose as notes or
   placeholders; do not replace the plan with a generic template. For a practical genre, use the
   practical chapter template in
   [outline §4.5](../book01/outline.md#45-template-for-a-practical-chapter), not the academic debate
   and study-question modules.
4. Add one row per file to `status.md` with status `seeded`.
5. Run `make check BOOK=bookNN` and resolve structural errors and warnings.

**Do not:** Expand one chapter into prose while the others are still missing. Do not rename files to
repair a citation; repair the citation.

**Exit check.** Every file exists, contains its own outline entry, is non-empty, and passes
`make check BOOK=bookNN`. The outline, status record, and file manifest agree.

---

## 6. Stage 3 — Research each unit

**Purpose.** Turn a seeded plan into a researched outline with a usable evidence trail.

**Do:**

1. Expand the seed into section and subsection headings with bullet-level arguments, evidence,
   consequences, and transitions.
2. For every substantive claim, attach a named citation note with the precise passage, page,
   document identifier, table, or timestamp. Follow [evidence](evidence.md).
3. Plan the opening, quotations, epigraphs, close readings, alternative interpretations, statistics,
   visuals, and cross-references with the same care as the narrative.
4. Identify counterevidence and what each source cannot establish.
5. List open questions and planned checks as named editorial notes attached to the relevant outline
   item, in the same combined note list.
6. Plan the data tables and visuals for the unit. Update `visuals.md` and the relevant
   `data/<owner>/` plan when a visual or table is added, removed, or re-scoped.
7. Update `status.md` to `researched` only when the evidence trail is usable and the gaps are
   explicit.

**Do not:** Manufacture a scene to fill the architecture. If the record does not support the
setting, actions, dialogue, weather, objects, or participants, omit the detail, qualify the
inference, or choose another scene.

**Exit check.** The argument has a usable evidence trail; quotations are transcribed from identified
editions; visuals and data have sources and production plans; gaps are marked as blockers rather
than hidden.

---

## 7. Stage 4 — Draft the prose

**Purpose.** Expand the researched outline into prose that follows the book design and house style.

**Do:**

1. Follow the chapter architecture and the genre conventions. Keep the named citation references
   immediately beside the claims they support.
2. Remove planning bullets as they become prose. Retain unresolved questions as editorial notes
   rather than letting them disappear.
3. Return to Stage 3 for any new research need. Read the source and add the citation note before
   asserting the claim.
4. Keep adjacent units open when writing an opening or a bridge. Match the actual preceding close
   and following opening; record a dependency when either is provisional.
5. Update `outline.md`, `visuals.md`, `data/`, and `status.md` in the same change when scope,
   structure, or a promised item changes.
6. Mark the unit `drafted`, not `checked`.

**Do not:** Write from memory and attach plausible citations afterward. Do not invent thoughts,
composite witnesses, overheard remarks, or sensory details.

**Exit check.** The complete planned architecture is present; the roadmap matches the actual
sections; notes and source records remain traceable; the unit is `drafted`.

---

## 8. Stage 5 — Build the data tables

**Purpose.** Produce the part, chapter, appendix, and back-matter tables from reproducible data
records, not from retyped numbers.

**Do:**

1. Read [data](data.md) and create `data/<owner>/` with a README, contract, ledger, cell files,
   checks, and an exceptions record.
2. Freeze the table contract: rows, columns, units, universes, periods, and display numbers. Do not
   add a table, panel, or series without updating the outline and the contract together.
3. Seed every cell, including the leading row-label column, then open the cited source and verify it
   against the exact locator.
4. Run the arithmetic and cross-table checks. Record results in `checks.md`.
5. Draft the manuscript table from the verified data. Do not retype values by hand.
6. Add the caption, source line, and notes. Test the table at the Kindle font size described in
   [Kindle requirements](kindle.md#8-tables).
7. Run `make check-data BOOK=bookNN`; update `status.md` and the outline's table register.

**Exit check.** Every printed cell, including every row label, is `verified` or explicitly `n.a.` or
`not_applicable`; no blank cells; every source key resolves; `make check-data BOOK=bookNN` passes;
the table fits the display constraints or is split into panels.

---

## 9. Stage 6 — Produce the visuals

**Purpose.** Turn the visual register into publication assets that survive a small grayscale screen.

**Do:**

1. Read [visuals](visuals.md) and apply the six-question test before drawing anything.
2. Add or update the register row in the book's [`visuals.md`](../book01/visuals.md): ID, display
   number, owner, claim, coverage, source, rights, caption, alt text, status.
3. Acquire and record the source. Do not put restricted data in the repository.
4. Produce an editable master and a publication asset. Use deterministic cartography or charting,
   not a generative image model, for historical maps and data charts.
5. Put the caption, source line, credit, and alt text in HTML, not inside the image.
6. Test at 3.5 inches, in grayscale, at the reader's default type size.
7. Update the affected part, chapter, appendix, or back-matter file, the outline, the register, and
   the status in the same pass.

**Exit check.** Every promised visual exists or has been removed from the promise; caption, alt
text, source line, credit, and rights basis are recorded; the asset passes the size, legibility, and
grayscale checks.

---

## 10. Stage 7 — Check each unit

**Purpose.** Verify a unit in separate passes. A stylistic reread is not a check.

**Passes:**

1. **Evidence and quotations.** Reopen the cited sources. Every factual assertion is traceable to
   consulted evidence; every quotation matches the identified edition character by character; access
   problems and uncertainty are explicit.
2. **Argument and chronology.** The evidence supports the causal claims; alternative interpretations
   receive their strongest fair statement; the title, framing, narrative, adjoining units, research
   cutoff, and chronology appendix agree.
3. **References, tables, and visuals.** Every cited section, table, and visual exists and supports
   the claim; every note has exactly one definition and at least one reference; every table and
   visual matches its register row, caption, source, rights, and alt text.
4. **Language and rendering.** Terminology, names, tense, spelling, quotation marks, dashes,
   ellipses, and emphasis follow [house style](style.md). Read a representative page aloud. Build
   and inspect the rendered page for notes, tables, images, and page breaks.

**Do:** Record what was checked, what changed, and what remains unresolved in `status.md`.

**Do not:** Remove a citation and leave the claim unsupported. Do not call a unit `checked` while a
printed cell, promised visual, or unresolved factual correction remains.

**Exit check.** All four passes are complete; no unsupported central assertion, invented scene
detail, unresolved factual correction, or missing required visual remains. A bounded scholarly
uncertainty may remain if the prose and the permanent note accurately describe it.

---

## 11. Stage 8 — Integrate the book

**Purpose.** Check the manuscript as a whole, not as a collection of independently checked files.

**Do:**

1. Reconcile `outline.md`, the Introduction, every part framing file, every chapter, every appendix,
   every named back-matter file, `visuals.md`, `data/`, and `status.md` for scope, chronology,
   recurring terms, claims, statistics, numbering, and hand-offs.
2. Search for duplicate explanations, contradictory accounts, dangling links, and promised material
   that was never supplied.
3. Check the part introductions and conclusions against the chapters they frame; Appendix A's
   excerpts against the cited editions; Appendix B's tables against the data records and every
   textual reference; a maps or gazetteer appendix against the visual register and actual assets; a
   chronology against the chapter dates; a further-reading back-matter file against the works the
   book discusses; and the glossary against the terms actually used.
4. Read the openings, roadmaps, summaries, closing notes, and bridges in sequence. Match each bridge
   to the next opening.
5. Confirm that the Introduction's stated method and language conventions match the manuscript.
6. Rerun `make check BOOK=bookNN`, `make check-data BOOK=bookNN`, the unit checks affected by
   integration edits, and the build.

**Exit check.** Boundaries and appendices agree; the registers and status records are current; all
affected checks have been rerun after integration edits.

---

## 12. Stage 9 — Build and release

**Purpose.** Produce the files a retailer will accept and verify the reading experience.

**Do:**

1. Run `make check BOOK=bookNN`, `make check-data BOOK=bookNN`, `make budget-check BOOK=bookNN`, and
   `make test`.
2. Build the EPUB with `make epub BOOK=bookNN`. Build the with-cover edition with
   `make epub-with-cover BOOK=bookNN` only when a cover exists.
3. Validate both editions with `make epubcheck BOOK=bookNN` and
   `make epubcheck-with-cover BOOK=bookNN`. Run `make ace BOOK=bookNN` when ACE is installed and
   reconcile the report with `tools/epub-metadata.xml` and the KDP accessibility answers.
4. Build the PDF and HTML proofs with `make pdf BOOK=bookNN` and `make html BOOK=bookNN`; inspect
   representative pages and known difficult passages. Verify that table captions render as
   `<caption>` and leading cells as row headers.
5. Run the Kindle-specific checks in
   [Kindle requirements](kindle.md#11-quality-assurance-and-the-release-gate) on a supported machine
   or in KDP Online Previewer. EPUBCheck is necessary but not sufficient. Run
   `make linkcheck BOOK=bookNN` when the link-checking tool is installed.
6. Prepare the KDP metadata: title, subtitle, description, keywords, categories, language, AI
   disclosure, and publishing-rights selection. Follow
   [Kindle requirements](kindle.md#5-metadata-and-title-setup).
7. Recheck the KDP source pages and record the date in `status.md` and `docs/kindle.md` if it
   changes.
8. Reconcile the measured text length, excluding images and notes, with the budget and the
   [sizing](sizing.md) estimate. Run `make budget BOOK=bookNN` and recheck the words-per-page
   measure after layout changes. A difference between the estimate and the PDF is expected; record
   it rather than treating either figure as a failure.
9. Remove planning debris, resolve editorial blockers, and retain permanent citations and scholarly
   caveats.
10. Archive the release: build date, tool versions, source commit, cover master, and final assets.

**Do not:** Claim that a build or a Kindle Previewer pass succeeded when it was not run. Do not
delete evidence or caveats to make the book look finished.

**Exit check.** The package validates; the EPUB opens and navigates; notes, tables, images, and
cover behave correctly; accessibility metadata matches the book and the ACE report; the KDP metadata
matches the file; remaining limitations are reported.

---

## 13. Status vocabulary

### Manuscript files

| Status       | Meaning                                                          | Typical evidence                  |
| ------------ | ---------------------------------------------------------------- | --------------------------------- |
| `planned`    | The file is in the outline but does not exist yet.               | Outline entry, status row.        |
| `seeded`     | The file exists and contains its outline entry and architecture. | File, passing structural check.   |
| `researched` | The evidence trail and section plan are usable.                  | Citation notes, visual/data plan. |
| `drafted`    | The prose is complete enough for checking.                       | Full draft, notes attached.       |
| `checked`    | The unit-level checks are complete.                              | Review record in `status.md`.     |
| `integrated` | Whole-book reconciliation is complete.                           | Integration record.               |
| `released`   | The book has been built and released.                            | Release record.                   |

A substantive later change reopens the affected status. Unfinished material is never `checked`.

### Data

| Status            | Meaning                                                          |
| ----------------- | ---------------------------------------------------------------- |
| `not_started`     | The row or table exists in the plan; no cells are present.       |
| `unverified`      | A value is present but has not been checked against the locator. |
| `verified`        | The value was checked against the exact locator.                 |
| `n_a`             | The source explicitly does not provide the value.                |
| `not_applicable`  | The row or column does not apply; it prints as `—`.              |
| `pending_image`   | A page image has not been read or confirmed.                     |
| `pending_paywall` | A subscription or registration barrier blocks the check.         |
| `pending_print`   | A print or archival item has not been consulted.                 |
| `reserve`         | A row held for layout slack; it is not printed.                  |

### Visuals

| Status     | Meaning                                                                  |
| ---------- | ------------------------------------------------------------------------ |
| `planned`  | The visual is registered but not sourced.                                |
| `sourced`  | The data or object and rights basis are identified.                      |
| `produced` | An editable master and publication asset exist.                          |
| `verified` | Caption, alt text, rights, source line, and rendered check are complete. |

Record status in `status.md`, the data ledger, or the `visuals.md` register as appropriate. A status
is a claim about evidence; do not set it because the work feels finished.

---

## 14. Scope discipline and reporting

When you report progress, state:

1. The stage reached.
2. The files changed.
3. The checks actually run and their results.
4. The remaining blockers and the next gate.

Do not describe a unit as `checked` because it reads well. Do not describe a build as passing
because a previous build passed. Do not silently expand scope from one chapter to the book.

---

## 15. Whole-book acceptance checklist

- [ ] `outline.md` is complete and current; every manuscript file has an entry.
- [ ] `status.md` is current; every file and production item has a status and a blocker if
      unfinished.
- [ ] `metadata.yaml` matches the cover, title page, and KDP setup.
- [ ] The Introduction states the book's question, method, sources and silences, language,
      periodization, and reader's route.
- [ ] The book has no preface and no index unless the author specifically requested one; any
      requested unit is in the manifest, budget, and status.
- [ ] Every chapter lives in a mandatory body part; every part has at least one chapter; part
      framing files are first or last as required.
- [ ] Every chapter fulfills its planned architecture and its genre requirements.
- [ ] Every appendix contains the material it promises, not a list of intentions.
- [ ] Glossary, works list, further-reading guide, and index are named back matter, not appendices.
- [ ] Every display table is backed by verified data and matches its caption, source line, and
      textual reference.
- [ ] Every visual is produced or removed from the promise; register rows are complete.
- [ ] Every note has one definition and at least one reference; the combined list is at the end of
      each unit.
- [ ] Bridges and openings match in both directions.
- [ ] `make check`, `make check-data`, `make budget-check`, and `make test` pass, or every remaining
      finding is declared as a blocker.
- [ ] EPUB, EPUBcheck, PDF, HTML, and Kindle Previewer checks are complete, with unavailable checks
      reported.
- [ ] The measured text length reconciles with the budget and the sizing estimate; images and notes
      are accounted for separately.
- [ ] Remaining limitations and deliberate departures from the plan are reported.
