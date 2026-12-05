# Book Status

**Current stage:** 2 — Seeded (demonstration)

**Last updated:** December 4, 2026

**Next action:** Replace the demonstration outline and manuscript with the real book, or use the
sample to test the build and then reset the status. **Authority.** This file is the current state.
[`outline.md`](outline.md) is the plan. [`visuals.md`](visuals.md) is the visual register. The
status vocabulary and stage gates are in
[`docs/writing-process.md`](../docs/writing-process.md#13-status-vocabulary).

---

## 1. Stage tracker

|                            Stage | Status                         | Evidence                                                                                                                               | Next gate                                                                                                     |
| -------------------------------: | ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
|            **0** Set up the book | Complete                       | Template configured; metadata, README, outline, status, and visual register exist.                                                     | —                                                                                                             |
|              **1** Plan the book | Complete for the demonstration | `outline.md` has the overview, mandatory part, chapter entry, appendices, named back matter, tables, visuals, budget, and conventions. | Replace with the real book plan.                                                                              |
| **2** Seed every manuscript file | Complete for the demonstration | The Introduction, Part 1 framing, Chapter 1, Appendices A–B, and Glossary exist and pass the structural check.                         | Replace the demonstration text with the real seed.                                                            |
|         **3** Research each unit | Not started                    | —                                                                                                                                      | Build the evidence trail for the real book.                                                                   |
|            **4** Draft the prose | Not started                    | —                                                                                                                                      | Research must be usable first.                                                                                |
|      **5** Build the data tables | Demonstration only             | `data/appendix-b/` has a verified demonstration table; no real data program exists.                                                    | Plan and verify the real tables.                                                                              |
|        **6** Produce the visuals | No interior visuals registered | `visuals.md` has the register template. The cover is recorded separately in `images/cover.md`.                                         | Register the real visual program.                                                                             |
|            **7** Check each unit | Not started                    | —                                                                                                                                      | Draft must be complete.                                                                                       |
|         **8** Integrate the book | Not started                    | —                                                                                                                                      | Unit checks must be complete.                                                                                 |
|          **9** Build and release | Not started                    | —                                                                                                                                      | Integration must be complete; recheck KDP sources before upload (source snapshot 2026-11, not yet rechecked). |

---

## 2. Manuscript files

| File                                                                           | Title                             | Status   | Last review       | Review scope                                      | Blockers                                                                                        |
| ------------------------------------------------------------------------------ | --------------------------------- | -------- | ----------------- | ------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| [`front/00-introduction.md`](front/00-introduction.md)                         | Introduction                      | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace with the real introduction; research and cite the book's method and sources.            |
| [`body/01-part/00-part-introduction.md`](body/01-part/00-part-introduction.md) | Part 1 Introduction               | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace with the real part framing; state the part's question and route.                        |
| [`body/01-part/01-chapter-1.md`](body/01-part/01-chapter-1.md)                 | Chapter 1. The Shape of a Chapter | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace with the real chapter; add the genre-required evidence and visuals.                     |
| [`body/01-part/02-part-conclusion.md`](body/01-part/02-part-conclusion.md)     | Part 1 Conclusion                 | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace with the real part conclusion; harvest the part's claims and bridge to the back matter. |
| [`back/00-appendix-a.md`](back/00-appendix-a.md)                               | Appendix A. Documents             | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace the model brief with the real document appendix.                                        |
| [`back/01-appendix-b.md`](back/01-appendix-b.md)                               | Appendix B. Data Tables           | `seeded` | November 29, 2026 | Demonstration table backed by `data/appendix-b/`. | Replace with the real data appendix; verify every cell.                                         |
| [`back/02-glossary.md`](back/02-glossary.md)                                   | Glossary                          | `seeded` | November 29, 2026 | Template scaffold; structural check only.         | Replace with the real glossary; keep it in named back matter, not in an appendix.               |

The book has no preface and no index. Each is added only when specifically requested. A requested
preface is `front/00-preface.md`, and the Introduction moves to `front/01-introduction.md`; both
files need status rows. A requested HTML index is `back/NN-index.md`.

The authoritative stage vocabulary is `planned`, `seeded`, `researched`, `drafted`, `checked`,
`integrated`, `released`. A substantive later change reopens the affected status.

---

## 3. Data production

| Dataset                                         | Owner      | Status     | Printed table   | Blockers                                                                                                           |
| ----------------------------------------------- | ---------- | ---------- | --------------- | ------------------------------------------------------------------------------------------------------------------ |
| [`data/appendix-b/`](data/appendix-b/README.md) | Appendix B | `verified` | App. B, Table 1 | Demonstration data; replace with the real table contract and verified cells. `make check-data BOOK=book01` passes. |

Data status vocabulary: `not_started`, `unverified`, `verified`, `n_a`, `not_applicable`,
`pending_image`, `pending_paywall`, `pending_print`, `reserve`, or another documented `pending_*`
status. See [`docs/data.md`](../docs/data.md#6-status-vocabulary).

---

## 4. Visual production

| Visual | Owner | Status | Blockers                                                  |
| ------ | ----- | ------ | --------------------------------------------------------- |
| —      | —     | —      | No interior visuals are registered for the demonstration. |

The marketing cover is not an interior visual. It is recorded in
[`images/cover.md`](images/cover.md) and is excluded from this table and from `visuals.md` counts.

Visual status vocabulary: `planned`, `sourced`, `produced`, `verified`. See
[`docs/visuals.md`](../docs/visuals.md#3-the-visual-register).

---

## 5. Open decisions and blockers

| Item                       | Decision or blocker                                                                                                                | Owner      | Next action                                                                                                                                                              |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Book subject and genre** | The demonstration is meta; a real book must choose a subject and a genre document.                                                 | Author     | Fill the overview and name the genre document in `outline.md`.                                                                                                           |
| **Chapter and part count** | The demonstration has one part and one chapter.                                                                                    | Author     | Estimate the real plan with `make sizing` or `python3 tools/estimate_book.py`, then record the counts in `outline.md` before seeding.                                    |
| **Part framing**           | The demonstration uses both a part introduction and a part conclusion.                                                             | Author     | Decide which parts need framing; add or remove the files and update the outline, status, and budget together.                                                            |
| **Named back matter**      | The demonstration has a glossary but no afterword, works list, or index.                                                           | Author     | Record the real back-matter set in `outline.md`; choose at most one of bibliography, references, or further reading. An index is added only when specifically requested. |
| **Cover**                  | No cover asset exists. The EPUB builds without one; KDP adds a marketing cover.                                                    | Author     | Add `images/cover.jpg` and update `metadata.yaml` before release.                                                                                                        |
| **Data program**           | Only the demonstration table exists.                                                                                               | Author     | Plan the real tables in `outline.md` and `data/`.                                                                                                                        |
| **Visual program**         | No interior visuals are registered.                                                                                                | Author     | Register the real maps, figures, and images in `visuals.md`.                                                                                                             |
| **Rights**                 | The template is CC0; third-party assets need their own rights basis.                                                               | Author     | Record each asset's rights before publication.                                                                                                                           |
| **Kindle Previewer**       | Not run; the template build has not been tested on a Kindle device.                                                                | Production | Run Kindle Previewer 4 or KDP Online Previewer at release.                                                                                                               |
| **KDP source recheck**     | Source snapshot is 2026-11 (KPG 2026.3 and the November 2026 KDP reference); live pages have not been rechecked since compilation. | Production | Recheck the KDP Help pages and guidelines before upload; record the date here and in `docs/kindle.md`.                                                                   |

---

## 6. Change log

| Date              | Change                                                                                                                                                                                                                                                                                                                                                                 | Stage affected |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| December 4, 2026  | Recorded that the book has no preface and no index by default; either is added only when specifically requested.                                                                                                                                                                                                                                                       | 1              |
| December 4, 2026  | Moved the book's files into `book01/` for the multi-book series layout; updated links to the shared `docs/` system.                                                                                                                                                                                                                                                    | 0–2, 8–9       |
| November 30, 2026 | Review fixes: dedupe-note numbering scoped to each EPUB chapter, EPUB metadata replacement for self-closing schema elements and single-quoted roles, publication example extensions, HTML proof table wrapping, demo budget note, data status vocabulary and status/data cross-check, caption lookup tolerance, and placeholder access-date and example-URL detection. | 0–2, 5–9       |
| November 29, 2026 | Restructured the manuscript into `front/`, mandatory `body/NN-part/` divisions with optional part introductions and conclusions, and `back/` with appendices plus named back matter. Updated the build, checker, budget checker, estimator, demonstration, and documentation.                                                                                          | 0–2, 8–9       |
| November 29, 2026 | Added calibrated book sizing: [`docs/sizing.md`](../docs/sizing.md), `tools/estimate_book.py`, `make sizing`, tests, and the appendix type and genre planning menus; linked from design, process, outline, Kindle, and genre documents.                                                                                                                                | 0–2, 8–9       |
| November 29, 2026 | Added 12 trade and practical genre documents; a budget checker (`make budget`); optional preface support; code, recipe, and checklist Kindle CSS; index, answer-key, consent, and legal-risk workflows; and text-page definitions.                                                                                                                                     | 0–2, 5–9       |
| November 29, 2026 | Review fixes: HTML-aware typography checks, heading parent checks, image/register checks, dedupe opt-in, table accessibility filter, EPUB accessibility metadata, data parity checker, and record reconciliation.                                                                                                                                                      | 0–2, 5–9       |
| November 28, 2026 | Template created: documentation system, generic checker, build, demonstration manuscript, data and image scaffolds.                                                                                                                                                                                                                                                    | 0–2            |

Add a row for every substantive change to the outline, a manuscript file, a table, a visual, or the
release. Do not use the change log as a substitute for the file status table.
