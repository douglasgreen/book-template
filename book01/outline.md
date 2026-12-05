# The Template Book — Book Outline

**Status:** Demonstration plan. This book directory ships with one part and one chapter so the
build, checker, and document system can be exercised. Replace this outline with the real book's
plan.

**Authority.** This file is the book plan. [`status.md`](status.md) is the current state.
[`visuals.md`](visuals.md) is the visual register. The invariant process is
[`docs/writing-process.md`](../docs/writing-process.md).

**Contents.** [Overview](#1-book-overview) · [Structure](#2-structure-at-a-glance) ·
[Front matter](#3-front-matter) · [Parts and chapters](#4-parts-and-chapters) ·
[Back matter](#5-back-matter) · [Tables and data](#6-tables-and-data) · [Visuals](#7-visuals) ·
[Budget](#8-length-and-budget) · [Conventions](#9-conventions-and-terminology) ·
[Manifest](#10-manuscript-manifest)

---

## 1. Book overview

### 1.1 Guiding question

How can a non-fiction book be planned, researched, written, checked, and produced as one coherent
system rather than a sequence of disconnected documents?

### 1.2 Provisional thesis

A book is easier to write and to check when its plan, current state, evidence, data, visuals, and
build are separate but linked records. Separating the outline from the status record, the evidence
from the prose, and the data from the printed table reduces duplication, makes the next action
visible, and keeps Kindle constraints in the design from the first page.

### 1.3 Audience

Authors, editors, and writing agents who want a reusable system for a Kindle-first non-fiction book.
The demonstration assumes a reader who is comfortable with Markdown and a terminal but does not
assume experience with book production.

### 1.4 Scope and cutoff

- **Scope:** the writing and production system, not a subject-matter history.
- **Cutoff:** the demonstration is current as of November 2026. A real book must record its own
  research cutoff and treat later events accordingly.
- **Exclusions:** print-on-demand setup, marketing, and retailer-specific distribution beyond the
  KDP requirements in [`docs/kindle.md`](../docs/kindle.md).

### 1.5 Through-lines

1. **Argument:** every unit makes a claim and supports it.
2. **Evidence:** every sourced claim has a citation note with a precise locator.
3. **Structure:** the outline, part and chapter architecture, and file manifest agree.
4. **Production:** data and visuals are planned, sourced, and verified before they are promised to
   the reader.
5. **Reader experience:** the book survives a small grayscale screen, a reflowable layout, and a
   screen reader.
6. **Reproducibility:** the build, the checks, and the release record can be repeated.

### 1.6 Genre

General non-fiction demonstration. This sample uses the full generic module set to exercise the
architecture. The demonstration intentionally links only the genre index, not a subject genre
document, so `metadata.yaml` keeps the demonstration label. A real book chooses a genre document
from [`docs/genres/`](../docs/genres/README.md), names it here, and updates `metadata.yaml genre:`
to match; the genre sets the required modules and the evidence and narrative rules.

---

## 2. Structure at a glance

| Unit                    | File                                                                           | Words | Text pages | Purpose                                                            |
| ----------------------- | ------------------------------------------------------------------------------ | ----: | ---------: | ------------------------------------------------------------------ |
| **Introduction**        | [`front/00-introduction.md`](front/00-introduction.md)                         |   551 |          2 | State the template's problem, method, and route.                   |
| **Part 1 Introduction** | [`body/01-part/00-part-introduction.md`](body/01-part/00-part-introduction.md) |   297 |          1 | Frame the part and hand the reader to Chapter 1.                   |
| **Chapter 1**           | [`body/01-part/01-chapter-1.md`](body/01-part/01-chapter-1.md)                 | 2,270 |          5 | Demonstrate the chapter architecture and the linked records.       |
| **Part 1 Conclusion**   | [`body/01-part/02-part-conclusion.md`](body/01-part/02-part-conclusion.md)     |   219 |          1 | Harvest the part's insight and hand the reader to the back matter. |
| **Appendix A**          | [`back/00-appendix-a.md`](back/00-appendix-a.md)                               |   464 |          1 | Show a document appendix and a model chapter brief.                |
| **Appendix B**          | [`back/01-appendix-b.md`](back/01-appendix-b.md)                               |   289 |          1 | Show a data table backed by a `data/` record.                      |
| **Glossary**            | [`back/02-glossary.md`](back/02-glossary.md)                                   |   291 |          1 | Define the system's terms as named back matter.                    |
| **Front/back matter**   | Generated                                                                      |     — |          2 | Title page, rights, contents.                                      |
| **Total**               | —                                                                              | 4,381 |         14 | Demonstration only, not a publication target.                      |

The demonstration has one part and one chapter. A real book has one to twelve parts and one to fifty
chapters. Part divisions are mandatory: every chapter lives in `body/NN-part/`, even when the book
has only one part. A part holds at least one chapter. A part introduction and a part conclusion are
optional, but a part with neither is a silent grouping that does not appear in the book's table of
contents.

Files use a sequential two-digit prefix inside each directory. The chapter number is global and need
not match the local file prefix: `body/02-part/01-chapter-3.md` is the first file in Part 2 and
Chapter 3 in the book. Part directories are `01-part`, `02-part`, and so on.

A real book chooses a length band before fixing the count: **Short** is 8–15 chapters, **Medium** is
16–30, and **Long** is 31–50. At 9,000 words a chapter, a part of three to six chapters is roughly
27,000–54,000 words. Avoid a one-chapter part unless the structure requires it. The hard limits are
50 chapters and 12 parts.

---

## 3. Front matter

### 3.1 Preface (only if specifically requested)

**Decision:** This book has no preface. A preface is not part of the default plan; add one only when
the author specifically requests it. Without that request, the Introduction is
`front/00-introduction.md` and no preface file exists.

**File:** `front/00-preface.md` when specifically requested; the Introduction then becomes
`front/01-introduction.md`.

**Purpose.** A short note on the book's origin, scope, or limits that would interrupt the
Introduction if it were placed there.

**Rules:**

- A preface is included only when specifically requested. Without a request, the Introduction is
  `front/00-introduction.md` and no renumbering is needed.
- When requested and present, it is the first manuscript file and the Introduction follows it.
- It has one H1 and no chapter number. Use the `preface-` note prefix.
- Budget its words and pages separately from the generated front/back allowance.
- Do not use it for acknowledgments, a second introduction, or a summary of the whole book.

**Word target:** 1,000–3,000 for a full-length book; 500–1,500 for a short book.

### 3.2 Introduction

**File:** [`front/00-introduction.md`](front/00-introduction.md)

**Purpose.** Introduce the book's problem, state the thesis, explain the method and the reader's
route, and define the vocabulary the chapters use.

**Contents:**

1. The problem: a book is more than its prose.
2. The thesis: separate, linked records reduce duplication and make the next action visible.
3. The method: plan, seed, research, draft, produce data and visuals, check, integrate, release.
4. Sources and limits: the demonstration cites the build tool and the KDP requirements; it is not a
   subject-matter history.
5. Language and terms: unit, stage, register, contract, gate, text page.
6. The reader's route: Part 1, Chapter 1, Appendices A–B, Glossary.
7. Notes: one combined list at the end.

**Word target:** 500.

**Visuals/data:** none.

---

## 4. Parts and chapters

### 4.1 Part 1 — The System at Work

**Directory:** [`body/01-part/`](body/01-part/)

**Purpose.** Frame the demonstration's single chapter and test the smallest complete part: a part
introduction, a chapter, and a part conclusion.

**Chapters:** Chapter 1.

**Part argument:** A book is easier to trust when its plan, state, evidence, and production records
are separate but linked. The part tests that claim at the scale of one chapter.

**Part introduction:**
[`body/01-part/00-part-introduction.md`](body/01-part/00-part-introduction.md). States the part's
question, explains why the demonstration is small, and hands the reader to Chapter 1. **Word
target:** 300 in the demonstration; 500–1,500 in a full-length book.

**Part conclusion:** [`body/01-part/02-part-conclusion.md`](body/01-part/02-part-conclusion.md).
Harvests the chapter's lesson, states the bridge to the back matter, and introduces no new evidence.
**Word target:** 220 in the demonstration; 300–800 in a full-length book.

### 4.2 Chapter 1 — The Shape of a Chapter

**File:** [`body/01-part/01-chapter-1.md`](body/01-part/01-chapter-1.md)

**Title:** Chapter 1. The Shape of a Chapter

**Guiding question:** What turns a collection of notes into a chapter that a reader can follow and a
checker can verify?

**Provisional claim:** A chapter is an argument built from a small set of modules: a documented
opening, a framing, a roadmap, numbered sections, a feature, a debate, implications, a summary,
questions, further reading, and a bridge. The modules are chosen by the genre and recorded in the
outline; they are not a fixed formula.

**Coverage and exclusions:**

- Covers the chapter architecture, the role of the outline and status record, and the relationship
  between prose, notes, tables, and visuals.
- Excludes data-table production and visual production; those are demonstrated in Appendices A–B and
  documented in `docs/data.md` and `docs/visuals.md`.

**Planned sections:**

1. **The plan and the state.** Why `outline.md` and `status.md` are separate.
2. **The modules.** The chapter architecture and how to choose modules.
3. **The linked records.** How a chapter refers to evidence, a table, and a visual without
   duplicating them.
4. **The Debate.** Is a chapter a container or an argument? What is settled, what is open, the
   lesson, and the map of positions.

**Opening:** A writer opens a fresh repository, sees the outline, the status record, and an empty
chapter file, and has to decide what to write first. The scene is a demonstration, not a historical
claim.

**Feature box:** **In Focus.** The combined note list: why citations, explanations, and editorial
questions share one list.

**Debate:** The chapter closes its numbered sections with a debate about whether architecture
constrains or enables good prose. The comparison table is optional in this demonstration; the
positions are stated in prose.

**Visuals and tables:**

- **Table 1.** The writing stages and their saved outputs. A summary table; no external dataset.
- **No visual.** The demonstration does not need a map or figure. A real chapter should use a visual
  only if it passes the six-question test in `docs/visuals.md`.

**Required modules:** None beyond the generic set; the demonstration exercises the full module menu.

**Backward connection:** The part introduction states the question and the scale of the
demonstration.

**Next-unit hand-off:** The part conclusion gathers the chapter's lesson and hands the reader to
Appendix A.

**Word target:** 2,200.

### 4.3 Template for an additional part

Copy this block into the outline for each new part. Keep the fields; delete the demonstration text.

```markdown
### 4.N Part N — [Title]

**Directory:** [`body/NN-part/`](body/NN-part/)

**Purpose.** [What this part does in the book's argument.]

**Chapters:** [Chapter numbers and titles.]

**Part argument:** [The claim that connects the chapters.]

**Part introduction:**
[`body/NN-part/00-part-introduction.md`](body/NN-part/00-part-introduction.md). [Purpose, contents,
and word target.] Optional.

**Part conclusion:** [`body/NN-part/MM-part-conclusion.md`](body/NN-part/MM-part-conclusion.md).
[Purpose and word target.] Optional.

**Hand-off:** [What the next part or unit takes up.]
```

A part is a structural unit, not a date bin or a second table of contents. Use it when the argument
changes phase, evidence base, geography, or method. A part with one chapter is allowed only when the
structure requires it.

### 4.4 Template for an additional chapter

Copy this block into the outline for each new chapter. Keep the fields; delete the demonstration
text.

```markdown
### 4.N Chapter N — [Title]

**File:** [`body/PP-part/MM-chapter-N.md`](body/PP-part/MM-chapter-N.md)

**Title:** Chapter N. [Title]

**Guiding question:** [The question the chapter answers.]

**Provisional claim:** [The chapter's answer, in one or two sentences.]

**Coverage and exclusions:** [What the chapter covers; what belongs to another unit.]

**Planned sections:**

1. **[Section title].** [Claim and evidence.]
2. **[Section title].** [Claim and evidence.]
3. **[Section title].** [Claim and evidence.]
4. **The Debate.** [What is settled; what is open; the lesson; the map of positions.]

**Opening:** [A documented scene, object, document, person, or problem, with the evidence that
supports it.]

**Feature box:** [The document, object, image, place, or dataset to read closely, or “none.”]

**Debate:** [The rival interpretations and the comparison table, or “not used.”]

**Visuals and tables:** [Registered visual IDs and table numbers, or “none.”]

**Required modules:** [The genre document's required modules, with any omission and its recorded
reason.]

**Backward connection:** [How the previous unit sets up this chapter.]

**Next-unit hand-off:** [The next unit's opening that this chapter's bridge names.]

**Word target:** [Target, based on the budget.]
```

The file prefix `MM` is the chapter's position inside its part. The chapter number `N` is global. Do
not add a chapter file without an outline entry and a status row. Do not insert a chapter in the
middle after drafting; append it as the next global number or perform a coordinated renumbering.

### 4.5 Template for a practical chapter

Use this block for a genre whose reader asks “What should I do?” rather than “What happened?” or
“What is the argument?” It replaces the debate, study questions, and legacies with a worked example,
objections, a checklist, and a scope boundary. Keep the generic title, opening, framing, roadmap,
numbered sections, summary, resources, and notes.

```markdown
### 4.N Chapter N — [Title]

**File:** [`body/PP-part/MM-chapter-N.md`](body/PP-part/MM-chapter-N.md)

**Title:** Chapter N. [Title]

**Reader's question:** [The decision, task, or outcome the reader wants.]

**Promise and boundary:** [What the chapter will help the reader do; what it will not do, and who
should seek other help.]

**Planned sections:**

1. **[The problem].** [Why the obvious approach fails.]
2. **[The method].** [The steps, in order, with the evidence for each.]
3. **[The worked example].** [A complete case, including a mistake and its correction.]
4. **[Objections and limits].** [The strongest objection, who the advice does not fit, and when to
   stop.]

**Opening:** [A concrete reader problem, documented case, or tested result. Label a composite.]

**Worked example:** [The case, inputs, steps, output, and what would change the answer.]

**Action checklist:** [Five to ten testable actions. Verb first; one action per item.]

**Safety and scope:** [Medical, legal, financial, physical, or emotional limits; referral language.]

**Visuals and tables:** [Registered IDs and table numbers, or “none.” A checklist is a list, not a
table.]

**Required modules:** [The genre document's required modules, with any omission and its recorded
reason.]

**Backward connection:** [How the previous unit sets up this task.]

**Next-unit hand-off:** [The next task or case this chapter hands to.]

**Word target:** [Target, based on the budget.]
```

A practical chapter still makes an argument: the method has a reason, the reason has evidence, and
the limits are stated. A list of tips with no claim is not a chapter.

---

## 5. Back matter

Back matter contains the appendices and any named reference files the book needs. Appendices are
lettered and use `NN-appendix-X.md`. A glossary, bibliography, references list, further-reading
guide, afterword, or index is **not** an appendix: it uses its own name (`NN-glossary.md`,
`NN-bibliography.md`, and so on) and follows the appendix files in the back-matter sequence. An
index is not part of the default plan; add one only when specifically requested.

Order in `back/`:

1. `NN-afterword.md` (optional), if the book has one.
2. `NN-appendix-a.md`, `NN-appendix-b.md`, … in contiguous letters.
3. `NN-glossary.md` (optional).
4. One works list: `NN-bibliography.md`, `NN-references.md`, or `NN-further-reading.md` (optional).
5. `NN-index.md` (only if specifically requested).

At least one appendix is required. Choose at most one works list.

### 5.1 Appendix A — Documents

**File:** [`back/00-appendix-a.md`](back/00-appendix-a.md)

**Purpose.** Demonstrate a document appendix and provide a model chapter brief that a writer can
copy.

**Contents:**

- A note on the appendix's purpose and evidence standard.
- Document 1: a model chapter brief, presented as a document with a headnote and a source note.
- A short editorial note on how to adapt the brief.

**Data/visual dependencies:** none.

**Word target:** 460.

### 5.2 Appendix B — Data Tables

**File:** [`back/01-appendix-b.md`](back/01-appendix-b.md)

**Purpose.** Demonstrate a table built from a verified `data/` record.

**Contents:**

- A note on the tables.
- Table 1: manuscript file and note-key conventions.
- Source line and table notes.

**Data/visual dependencies:** [`data/appendix-b/`](data/appendix-b/README.md).

**Word target:** 290.

### 5.3 Glossary

**File:** [`back/02-glossary.md`](back/02-glossary.md)

**Purpose.** Define the template's terms in a reader-facing reference. The glossary is named back
matter, not an appendix, because it defines the book's own vocabulary rather than carrying evidence
that would interrupt the narrative.

**Contents:**

- Table 1: glossary of terms used in the system.
- A short note on where to add new terms.

**Data/visual dependencies:** none.

**Word target:** 290.

A real book chooses its own appendices. Common appendix types are documents, data tables, maps and
gazetteer, chronology, historiography, methodology, and exercises. A glossary, works list,
further-reading guide, and HTML index are named back matter; an index is added only when
specifically requested. Every appendix must contain the material it promises. Use the
[sizing type menu](../docs/sizing.md#4-appendix-type-menu) and the
[genre planning defaults](../docs/sizing.md#5-appendix-types-by-genre) to choose and size the
appendix program before fixing the count.

---

## 6. Tables and data

| Table                 | Owner         | Claim                                                        | Data record                                     | Status        |
| --------------------- | ------------- | ------------------------------------------------------------ | ----------------------------------------------- | ------------- |
| **Ch. 1, Table 1**    | Chapter 1, §1 | The writing stages and their saved outputs.                  | `docs/writing-process.md` (no external dataset) | Demonstration |
| **App. B, Table 1**   | Appendix B    | File names and note-key prefixes follow a stable convention. | [`data/appendix-b/`](data/appendix-b/README.md) | Demonstration |
| **Glossary, Table 1** | Glossary      | The system's terms have precise meanings.                    | `docs/` glossary (no external dataset)          | Planned       |

Every display table has an owner, a claim, a caption, a source line, and a textual reference. A
table backed by external data has a `data/<owner>/` record following
[`docs/data.md`](../docs/data.md). A table that summarizes the book's own rules does not need an
external dataset, but it still needs a source line.

---

## 7. Visuals

The demonstration registers no maps, figures, or images. [`visuals.md`](visuals.md) contains the
register and the template row. The marketing cover is recorded separately in
[`images/cover.md`](images/cover.md) and is not an interior visual.

A real book records every visual in `visuals.md` before it is promised in a part, chapter, appendix,
or named back-matter file. The six-question test in
[`docs/visuals.md`](../docs/visuals.md#2-does-the-visual-earn-its-place) decides whether an argument
needs a visual or a table.

---

## 8. Length and budget

**Measure:** 500 words per text page, calibrated for a 10.5–11 pt serif on US Letter with the
project's PDF stylesheet. Recheck after a layout change. Text pages are a planning allowance, not a
PDF page count: each line is `ceil(body words ÷ 500)`, and the total is the sum of the rounded lines
plus the fixed front/back-matter allowance. Images, image captions, and combined note lists are
outside the measure. The checker's body-word count includes prose, headings, table cells, table
captions, and table source/notes lines; it excludes image captions, image alt text, footnote
definitions, and fenced or inline code. Run `make budget BOOK=book01` to compare the checker count
with this table; `make budget-check BOOK=book01` fails on drift.

For a real book, start from [`docs/sizing.md`](../docs/sizing.md) and
`python3 tools/estimate_book.py` with the planned chapter count, part count, appendix types, and
named back matter; `--markdown` writes the aggregate table below, and `--target-pages` solves for a
chapter count. The estimator models part framing at 2 pages (1,000 words) per part introduction and
1 page (500 words) per part conclusion by default, and it derives about one part per four chapters
unless `--parts` is given. Add a `Preface` row and pass `--preface-pages` only if a preface is
specifically requested; add `--back-matter index` only if an index is specifically requested. The
demonstration's small table is a scaffold, not a sizing estimate. The estimator is a planning
allowance; the measured PDF is the final check.

| Component           |     Words | Text pages | Notes                                   |
| ------------------- | --------: | ---------: | --------------------------------------- |
| Introduction        |       551 |          2 | 551 ÷ 500 = 1.10, rounded up to 2.      |
| Part 1 Introduction |       297 |          1 | —                                       |
| Chapter 1           |     2,270 |          5 | 2,270 ÷ 500 = 4.54, rounded up to 5.    |
| Part 1 Conclusion   |       219 |          1 | —                                       |
| Appendix A          |       464 |          1 | —                                       |
| Appendix B          |       289 |          1 | —                                       |
| Glossary            |       291 |          1 | Named back matter, not an appendix.     |
| Front/back matter   |         — |          2 | Generated title page, rights, contents. |
| **Total**           | **4,381** |     **14** | Demonstration only.                     |

The demonstration scales the estimator's 10-page front/back allowance down to 2 pages for its seven
files; a real book should use the 10-page default, or pass `--front-matter-pages` to record a
different decision.

The budget is a planning allowance, not a claim about the rendered PDF. The PDF includes notes,
headings, and tables and may be longer. The demonstration's 18-page PDF is longer than the 14-page
text allowance because the units are short, the headings are frequent, the front matter has its own
pages, and the tables consume space; that is a property of a scaffold, not a reason to inflate the
word targets. Recalibrate the measure on the first full-length chapter and reconcile the measured
text length, excluding images and notes, with this table at release.

---

## 9. Conventions and terminology

### 9.1 Book conventions

- **Date order:** American, for example “November 28, 2026.”
- **Currency:** US dollars when a price is given; constant dollars must name the index and base
  year.
- **Number style:** spell out one through nine in prose; use figures for 10 and above and in tables.
- **Quotation style:** curly quotation marks and apostrophes; spaced em dashes; en dashes for
  ranges; ellipsis character.
- **Note keys:** `preface-`, `intro-`, `partNN-`, `chNN-`, `app-a-`, `glossary-`, `bibliography-`,
  and so on, followed by a descriptive phrase.
- **Cross-references:** “Part 1”; “Ch. 1, §2.1”; “App. B, Table 1”; no space after §.
- **Index:** No index (default). Add an HTML index only when specifically requested; an HTML index
  is `back/NN-index.md`, not an appendix. A print-only index belongs to a separate print edition.
- **Answer key:** location, access, and rights, if the book has exercises.
- **Translation:** policy for translated quotations, titles, and terms.
- **Calendars:** policy for dates from more than one system.
- **Units:** primary units, conversion policy, and where conversions appear.

### 9.2 Terms

| Term                   | Meaning                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **Unit**               | One manuscript file: a requested preface, the Introduction, a part framing file, a chapter, an appendix, or a named back-matter file. |
| **Stage**              | A step in the writing process with a saved output and a gate.                                                                         |
| **Gate**               | The condition that must be met before the next stage.                                                                                 |
| **Register**           | The book-specific record of visuals (`visuals.md`) or data (`data/`).                                                                 |
| **Contract**           | The frozen design of a table: rows, columns, units, universes, and display numbers.                                                   |
| **Text page**          | A page of prose, tables, and apparatus, excluding images, image captions, and notes.                                                  |
| **With-cover edition** | The EPUB that embeds the cover for wide distribution; the KDP EPUB omits it.                                                          |

### 9.3 Genre document

Choose the genre document from [`docs/genres/`](../docs/genres/README.md) and name it here, with the
modules it requires. For a new genre, copy the closest existing document and replace the
genre-specific sections. Do not edit an existing genre document to serve a different genre.

### 9.4 Book-wide decisions

Fill this checklist before drafting. A new genre inherits these decisions rather than inventing them
chapter by chapter.

| Decision                     | This book                | Notes                                                                                          |
| ---------------------------- | ------------------------ | ---------------------------------------------------------------------------------------------- |
| **Genre document**           | —                        | Name the `docs/genres/<genre>.md` file and the modules it requires.                            |
| **Preface**                  | None                     | A preface is included only when specifically requested.                                        |
| **Index**                    | No index (not requested) | Add an index only when specifically requested; choose HTML (`back/NN-index.md`) or print-only. |
| **Exercises and answer key** | None                     | Location, access, and rights if the book has exercises.                                        |
| **Translation policy**       | None                     | How translated quotations, titles, and terms are marked.                                       |
| **Calendar policy**          | Gregorian                | How dates from other systems are shown and converted.                                          |
| **Unit policy**              | —                        | Primary units, conversions, and whether both appear in prose.                                  |
| **Advice boundary**          | —                        | Medical, legal, financial, or safety disclaimer and referral language.                         |
| **Human-subject review**     | Not required             | Consent, anonymization, and ethics review for interviews, oral history, or case studies.       |
| **Legal review**             | Not required             | Libel, privacy, live-case, and right-of-reply checks.                                          |
| **Content notes**            | —                        | Whether the book needs a note on disturbing material.                                          |
| **Research cutoff**          | —                        | The date after which events are not treated as settled.                                        |

The genre documents say which of these decisions are mandatory for that genre. A blank cell is an
unmade decision, not a default.

---

## 10. Manuscript manifest

| File                                                                           | Unit                | Notes                               |
| ------------------------------------------------------------------------------ | ------------------- | ----------------------------------- |
| [`front/00-introduction.md`](front/00-introduction.md)                         | Introduction        | Replace the demonstration text.     |
| [`body/01-part/00-part-introduction.md`](body/01-part/00-part-introduction.md) | Part 1 Introduction | Replace the demonstration text.     |
| [`body/01-part/01-chapter-1.md`](body/01-part/01-chapter-1.md)                 | Chapter 1           | Replace the demonstration text.     |
| [`body/01-part/02-part-conclusion.md`](body/01-part/02-part-conclusion.md)     | Part 1 Conclusion   | Replace the demonstration text.     |
| [`back/00-appendix-a.md`](back/00-appendix-a.md)                               | Appendix A          | Documents.                          |
| [`back/01-appendix-b.md`](back/01-appendix-b.md)                               | Appendix B          | Data tables.                        |
| [`back/02-glossary.md`](back/02-glossary.md)                                   | Glossary            | Named back matter, not an appendix. |

The book has no preface and no index. A preface or an index is added only when specifically
requested. A requested preface is `front/00-preface.md`, and the Introduction moves to
`front/01-introduction.md`; a requested HTML index is `back/NN-index.md`.

The authoritative status record is [`status.md`](status.md). This table is a manifest only; it does
not carry file status.
