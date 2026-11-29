# Book Status

**Current stage:** 2 — Seeded (demonstration)

**Last updated:** November 29, 2026

**Next action:** Replace the demonstration outline and chapters with the real book, or use the sample to test the build and then reset the status.
**Authority.** This file is the current state. [`outline.md`](outline.md) is the plan. [`visuals.md`](visuals.md) is the visual register. The status vocabulary and stage gates are in [`docs/writing-process.md`](docs/writing-process.md#13-status-vocabulary).

---

## 1. Stage tracker

| Stage | Status | Evidence | Next gate |
|---:|---|---|---|
| **0** Set up the book | Complete | Template configured; metadata, README, outline, status, and visual register exist. | — |
| **1** Plan the book | Complete for the demonstration | `outline.md` has the overview, structure, chapter entry, appendices, tables, visuals, budget, and conventions. | Replace with the real book plan. |
| **2** Seed every manuscript file | Complete for the demonstration | Introduction, Chapter 1, and Appendices A–C exist and pass the structural check. | Replace the demonstration text with the real seed. |
| **3** Research each unit | Not started | — | Build the evidence trail for the real book. |
| **4** Draft the prose | Not started | — | Research must be usable first. |
| **5** Build the data tables | Demonstration only | `data/appendix-b/` has a verified demonstration table; no real data program exists. | Plan and verify the real tables. |
| **6** Produce the visuals | No interior visuals registered | `visuals.md` has the register template. The cover is recorded separately in `images/cover.md`. | Register the real visual program. |
| **7** Check each unit | Not started | — | Draft must be complete. |
| **8** Integrate the book | Not started | — | Unit checks must be complete. |
| **9** Build and release | Not started | — | Integration must be complete; recheck KDP sources before upload (source snapshot 2026-11, not yet rechecked). |

---

## 2. Manuscript files

| File | Title | Status | Last review | Review scope | Blockers |
|---|---|---|---|---|---|
| [`chapters/00-introduction.md`](chapters/00-introduction.md) | Introduction | `seeded` | November 28, 2026 | Template scaffold; structural check only. | Replace with the real introduction; research and cite the book's method and sources. |
| [`chapters/01-chapter-1.md`](chapters/01-chapter-1.md) | Chapter 1. The Shape of a Chapter | `seeded` | November 28, 2026 | Template scaffold; structural check only. | Replace with the real chapter; add the genre-required evidence and visuals. |
| [`chapters/appendix-a.md`](chapters/appendix-a.md) | Appendix A. Documents | `seeded` | November 28, 2026 | Template scaffold; structural check only. | Replace the model brief with the real document appendix. |
| [`chapters/appendix-b.md`](chapters/appendix-b.md) | Appendix B. Data Tables | `seeded` | November 28, 2026 | Demonstration table backed by `data/appendix-b/`. | Replace with the real data appendix; verify every cell. |
| [`chapters/appendix-c.md`](chapters/appendix-c.md) | Appendix C. Glossary and Reference | `seeded` | November 28, 2026 | Template scaffold; structural check only. | Replace with the real glossary or reference. |

The authoritative stage vocabulary is `planned`, `seeded`, `researched`, `drafted`, `checked`, `integrated`, `released`. A substantive later change reopens the affected status.

---

## 3. Data production

| Dataset | Owner | Status | Printed table | Blockers |
|---|---|---|---|---|
| [`data/appendix-b/`](data/appendix-b/README.md) | Appendix B | `verified` | App. B, Table 1 | Demonstration data; replace with the real table contract and verified cells. `make check-data` passes. |

Data status vocabulary: `not_started`, `unverified`, `verified`, `n_a`, `not_applicable`, `pending_image`, `pending_paywall`, `pending_print`, `reserve`. See [`docs/data.md`](docs/data.md#6-status-vocabulary).

---

## 4. Visual production

| Visual | Owner | Status | Blockers |
|---|---|---|---|
| — | — | — | No interior visuals are registered for the demonstration. |

The marketing cover is not an interior visual. It is recorded in [`images/cover.md`](images/cover.md) and is excluded from this table and from `visuals.md` counts.

Visual status vocabulary: `planned`, `sourced`, `produced`, `verified`. See [`docs/visuals.md`](docs/visuals.md#3-the-visual-register).

---

## 5. Open decisions and blockers

| Item | Decision or blocker | Owner | Next action |
|---|---|---|---|
| **Book subject and genre** | The demonstration is meta; a real book must choose a subject and a genre document. | Author | Fill the overview and name the genre document in `outline.md`. |
| **Chapter count** | The demonstration has one chapter. | Author | Estimate the real count with `make sizing` or `python3 tools/estimate_book.py`, then record it in `outline.md` before seeding. |
| **Cover** | No cover asset exists. The EPUB builds without one; KDP adds a marketing cover. | Author | Add `images/cover.jpg` and update `metadata.yaml` before release. |
| **Data program** | Only the demonstration table exists. | Author | Plan the real tables in `outline.md` and `data/`. |
| **Visual program** | No interior visuals are registered. | Author | Register the real maps, figures, and images in `visuals.md`. |
| **Rights** | The template is CC0; third-party assets need their own rights basis. | Author | Record each asset's rights before publication. |
| **Kindle Previewer** | Not run; the template build has not been tested on a Kindle device. | Production | Run Kindle Previewer 4 or KDP Online Previewer at release. |
| **KDP source recheck** | Source snapshot is 2026-11 (KPG 2026.3 and the November 2026 KDP reference); live pages have not been rechecked since compilation. | Production | Recheck the KDP Help pages and guidelines before upload; record the date here and in `docs/kindle.md`. |

---

## 6. Change log

| Date | Change | Stage affected |
|---|---|---|
| November 29, 2026 | Added calibrated book sizing: [`docs/sizing.md`](docs/sizing.md), `tools/estimate_book.py`, `make sizing`, tests, and the appendix type and genre planning menus; linked from design, process, outline, Kindle, and genre documents. | 0–2, 8–9 |
| November 29, 2026 | Added 12 trade and practical genre documents; a budget checker (`make budget`); optional preface support; code, recipe, and checklist Kindle CSS; index, answer-key, consent, and legal-risk workflows; and text-page definitions. | 0–2, 5–9 |
| November 29, 2026 | Review fixes: HTML-aware typography checks, heading parent checks, image/register checks, dedupe opt-in, table accessibility filter, EPUB accessibility metadata, data parity checker, and record reconciliation. | 0–2, 5–9 |
| November 28, 2026 | Template created: documentation system, generic checker, build, demonstration manuscript, data and image scaffolds. | 0–2 |

Add a row for every substantive change to the outline, a manuscript file, a table, a visual, or the release. Do not use the change log as a substitute for the file status table.
