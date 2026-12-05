# Book Design

**Purpose.** Define the invariant architecture of a book in this template: its parts, the modules a
chapter can use, the length and budget method, the file layout, and the Kindle-first decisions that
apply before drafting begins.

**Audience.** The author, editor, and anyone who needs to know where a piece of the book belongs.

**Use this when.** Planning the book, seeding chapter files, deciding whether a chapter needs a
scene, a debate, a table, or a visual, or checking that the manuscript has the right shape.

**Related documents.** [Writing process](writing-process.md) · [Sizing](sizing.md) ·
[House style](style.md) · [Evidence](evidence.md) · [Data](data.md) · [Visuals](visuals.md) ·
[Kindle requirements](kindle.md) · [Genre conventions](genres/README.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Contents.** [Principles](#1-design-principles) · [Structure](#2-book-structure) ·
[Chapter modules](#3-chapter-architecture) · [Introduction](#4-the-introduction) ·
[Appendices](#5-appendices) · [Parts and framing](#6-parts-and-part-framing) ·
[Length and budget](#7-length-and-budget) · [Files and naming](#8-files-and-naming) ·
[Kindle-first constraints](#9-kindle-first-constraints-by-design) ·
[Genre conventions](#10-genre-conventions) · [Checklist](#11-design-checklist)

---

## 1. Design principles

1. **A book is an argument or a method, not a container.** Every chapter has a job in the book's
   argument or in the reader's practice. A chapter that only surveys a topic is not finished until
   it says what the survey establishes or what the reader can do.
2. **Text first, visuals second.** Prose carries the argument. A table, map, figure, or image earns
   its place by doing something prose cannot do as clearly. See [visuals](visuals.md).
3. **Reflowable by design.** The book is read on phones, e-readers, tablets, and print proofs. No
   layout may depend on a fixed page, a facing page, a spread, or a font the reader does not
   control.
4. **Small-screen legibility is a design constraint, not a post-production fix.** Tables, maps, and
   figures are designed at the width of a small Kindle screen from the first sketch.
5. **Evidence is visible.** Citations, source lines, and limitations are part of the book's design,
   not an appendix added after the prose.
6. **Modules are chosen, not inherited.** A chapter may use epigraphs, a scene, a feature box, a
   debate, study questions, or further reading. The outline records which modules the book uses and
   the genre document explains why.
7. **Stable structure.** File names, section numbers, display numbers, and note keys stay stable
   after references are established. Repair the reference, not the number.
8. **One plan, one state.** `outline.md` is the plan. `status.md` is the current state. `visuals.md`
   is the visual register. Do not maintain competing versions.

---

## 2. Book structure

| Part                  | Required?         | Job                                                                                                                                                                                               | Where it lives                                                                                                                 |
| --------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Front matter**      | Yes               | Title page, rights, contents. A preface sits before the Introduction only when specifically requested. Acknowledgments, if any, are generated or added outside the supported manuscript manifest. | Generated from `metadata.yaml` and the build; a requested preface and the Introduction are manuscript files in `front/`.       |
| **Introduction**      | Yes               | States the book's question, thesis, method, sources and silences, language, periodization, and reader's route. It is not Chapter 1.                                                               | `front/00-introduction.md`, or `front/01-introduction.md` when a requested preface is present.                                 |
| **Parts**             | Yes, at least one | Interpretive groupings of chapters. A part is not a date bin or a second table of contents.                                                                                                       | `body/01-part/`, `body/02-part/`, …                                                                                            |
| **Part framing**      | Optional          | A part introduction orients the reader; a part conclusion harvests the part and bridges to the next unit.                                                                                         | `body/NN-part/00-part-introduction.md` and `body/NN-part/NN-part-conclusion.md`.                                               |
| **Chapters**          | Yes, at least one | Each chapter makes a bounded argument, supports it, and hands off to the next unit.                                                                                                               | `body/NN-part/NN-chapter-N.md`.                                                                                                |
| **Appendices**        | Yes, at least one | Reference material that would interrupt the narrative: documents, data tables, maps, chronology, historiography, methodology, or exercises.                                                       | `back/NN-appendix-a.md`, `NN-appendix-b.md`, …                                                                                 |
| **Named back matter** | Optional          | A glossary, bibliography, references list, further-reading guide, afterword, or HTML index. These are not appendices. An index is added only when specifically requested.                         | `back/NN-glossary.md`, `NN-bibliography.md`, `NN-references.md`, `NN-further-reading.md`, `NN-afterword.md`, or `NN-index.md`. |

**Default exclusions.** A book has no preface and no index unless the author specifically requests
one. The Introduction is the first manuscript unit by default, at `front/00-introduction.md`.
Absence is a decision, not an omission: record “No preface” and “No index” in `outline.md`. Do not
add either unit to fill a front- or back-matter slot.

A requested preface, the Introduction, part framing, chapters, appendices, and named back matter are
the manuscript. Generated front and back matter is added only when the book needs it. Every chapter
lives inside a part; part divisions are mandatory, not an optional outline grouping.

### Index

A back-of-book index is not part of the default plan. A reflowable Kindle book also has no fixed
pages, so a conventional page-number index is not a Kindle artifact. Add an index only when the
author specifically requests one, and record the decision in `outline.md`:

| Policy                              | Use when                                                                                                                                                           | What to build                                                                                                                                                                            |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **No index (default)**              | Every book, unless the author specifically requests an index. The book is narrative, argument-led, or short enough that search, the TOC, and X-Ray are sufficient. | Nothing. Record “No index” in the outline; this is the assumed choice when the outline says nothing.                                                                                     |
| **HTML index (only if requested)**  | The author specifically requests an index for a reference work, textbook, or guide whose readers will look up terms repeatedly.                                    | A back-matter page of linked entries. Link each entry to a heading or anchor, never to a page number. Keep the entries curated, test every link, and do not auto-generate a concordance. |
| **Print index (only if requested)** | A separate print edition specifically needs one.                                                                                                                   | A print-only index generated from the print page proofs. Do not put page numbers into the EPUB.                                                                                          |

A requested HTML index is named back matter (`back/NN-index.md`), not an appendix. It is in the
manifest, gets an outline entry, a status row, and a link check, and it uses the `index` key in the
[back-matter menu](sizing.md#42-named-back-matter-types). A print index belongs to the print
edition, not the EPUB manuscript. A generated index that links to the wrong section is worse than no
index.

---

## 3. Chapter architecture

A chapter is built from modules. The outline chooses the modules; the genre document says which are
required. The order below is the default; a genre may reorder or omit modules, but the outline must
record the choice.

|   # | Module                            | Job                                                                                                                                                                              | Typical length             | Default                                        |
| --: | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- | ---------------------------------------------- |
|   1 | **Title**                         | One level-one heading with the chapter number and descriptive title. A date range is optional.                                                                                   | One line                   | Required                                       |
|   2 | **Epigraphs**                     | Two to four quotations that frame the chapter's problem, normally chosen to disagree productively. Each has an attribution and a citation note.                                  | 2–4 short blockquotes      | Optional; required by some genres              |
|   3 | **Opening**                       | A documented scene, object, person, day, or concrete problem that makes the chapter's question urgent. End with the guiding question.                                            | 250–400 words              | Required                                       |
|   4 | **Framing**                       | A short paragraph stating the years, scope, and evidentiary limits.                                                                                                              | 1 paragraph                | Required                                       |
|   5 | **Roadmap**                       | A paragraph that matches the actual numbered sections. Write it after the structure is settled.                                                                                  | 1 paragraph                | Required for multi-section chapters            |
|   6 | **Numbered sections**             | The argument, usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. The first subsection states the section's claim and structure.                             | The bulk of the chapter    | Required                                       |
|   7 | **Feature box**                   | A 150–250-word close reading of one document, object, image, place, dataset, or method. Lead with a bold label such as **In Focus.** or **The measure.**                         | 150–250 words              | Optional                                       |
|   8 | **Visuals and tables**            | A registered map, figure, image, or table that carries part of the argument. Cite it by number and give it a caption, source line, and alt text.                                 | As needed                  | Optional; every promised item must exist       |
|   9 | **Debate or perspectives**        | The last numbered section, normally with four subsections: what is settled; what is open; the lesson; the map of positions. A comparison table may be included.                  | 600–1,200 words            | Optional; required by some genres              |
|  10 | **Implications or legacies**      | A 200–300-word connection to later developments, other cases, or the present. State a supported connection, not a political score.                                               | 200–300 words              | Optional; required by some genres              |
|  11 | **Optional threads**              | At most three short notes on cross-cutting themes, archives and silences, or distant chapter connections. Do not insert an empty heading.                                        | 3 short paragraphs maximum | Optional                                       |
|  12 | **Summary**                       | One bullet per major claim already argued. No new evidence.                                                                                                                      | 4–8 bullets                | Required                                       |
|  13 | **Study or discussion questions** | Eight to twelve analytical questions, from accessible to genuinely open. Include a comparison of interpretations, a contingency question, and a task using an identified source. | 8–12 questions             | Optional; required by some genres              |
|  14 | **Further reading**               | A selective, annotated guide to primary sources, syntheses, and specialized studies. Give the edition and two sentences on each work's value and limits.                         | 5–15 entries               | Optional                                       |
|  15 | **Closing note and bridge**       | A short closing reflection and a bridge that names the next unit's opening. The final chapter uses a closing note without a bridge.                                              | 2 short paragraphs         | Optional; required in a continuous narrative   |
|  16 | **Notes**                         | One combined list of citations, explanations, qualifications, and editorial questions, ordered by first reference.                                                               | As needed                  | Required when the chapter makes sourced claims |

### Genre-specific modules

A genre may add modules that the generic table does not list. The common ones are:

| Module                    | Job                                                                                                                                                    | Typical genres                                               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| **Learning objectives**   | State what the reader will be able to do, in measurable terms, before the teaching begins.                                                             | Education, textbooks, computing, mathematics.                |
| **Prerequisites**         | Name the knowledge, tools, or access the reader needs.                                                                                                 | Education, computing, mathematics, cooking.                  |
| **Worked example**        | Show the method on a complete case, including the mistakes a beginner makes.                                                                           | Education, mathematics, computing, personal finance.         |
| **Recipe block**          | Give yield, time, equipment, ingredients, method, safety, and variations in a fixed order.                                                             | Cooking, food, some how-to books.                            |
| **At-a-glance box**       | Put dated practical facts in one findable place.                                                                                                       | Travel, guidebooks, reference.                               |
| **Action checklist**      | Turn the chapter's argument into a short, testable sequence the reader can do.                                                                         | Self-help, business, health, personal finance, education.    |
| **Objections and limits** | State the strongest objection, the evidence against it, and the conditions under which the advice fails. This replaces the debate in practical genres. | Self-help, business, personal finance, health, spirituality. |
| **Timeline**              | Give a dated sequence that the prose cannot repeat.                                                                                                    | Biography, journalism, history, true crime.                  |
| **Answer key**            | Give worked answers, sample responses, or a rubric in a stated location.                                                                               | Education, mathematics, computing.                           |

A genre-specific module is still a module: it must do a job, not fill space. Record the addition in
`outline.md` and in the genre document. A practical genre may replace the debate with objections and
limits, the study questions with an action checklist, and the legacies with next steps; say so in
the outline rather than forcing an academic module into a how-to chapter.

### Module rules

- **Do not use a module as filler.** An epigraph that does not frame the problem, a debate with no
  real disagreement, or study questions that are recall quizzes make the chapter worse.
- **The opening is not a summary.** It is a specific, documented entry into the problem. If the
  evidence does not support the scene, use a document, object, or question instead of inventing
  detail.
- **The roadmap follows the sections.** If the structure changes, rewrite the roadmap and repair
  every cross-reference in the same change.
- **The debate is not a both-sides ritual.** State the strongest version of each position, the
  evidence for it, and what it cannot explain.
- **The summary adds no new claims.** It is a reader's map of what the chapter established.
- **The bridge is a promise.** The next chapter's opening must take it up. Check both directions at
  integration.

### Bold labels

Bold labels name a move and close after the lead phrase: **The claim.**, **The scene.**, **The
turning point.**, **The cost.**, **A closer look.**, **The measure.**, **In Focus.** Do not invent a
new label without recording it in `outline.md` and the genre document. Do not bold whole paragraphs.

---

## 4. The Introduction

The Introduction is an unnumbered manuscript unit. It does the work no chapter can do without
distorting its own argument.

**Required contents:**

1. **The problem.** The question or tension that makes the book necessary.
2. **The thesis.** The book's answer, stated provisionally and precisely.
3. **The method.** How the book argues, what counts as evidence, and how rival explanations are
   handled.
4. **Scope and periodization.** What the book covers, what it excludes, and why the boundaries fall
   where they do.
5. **Sources and silences.** The kinds of sources used, their limits, and whose voices are absent.
6. **Language and terms.** Contested names, translation policy, date systems, units, and key terms
   defined at first use.
7. **The reader's route.** How the parts and chapters fit together, and how a reader may navigate
   them.
8. **Notes.** One combined list at the end, following [evidence](evidence.md).

The Introduction does not need epigraphs, a feature box, a debate section, study questions, or a
bridge to Chapter 1 unless the outline says so. It should end by handing the reader to the first
part introduction, or to Chapter 1 when that part has no framing file.

---

## 5. Appendices

Appendices are reference material. They support the book without interrupting its argument. They use
the same evidence and typography rules as the chapters, but they do not need a narrative roadmap,
summary, study questions, or bridge.

### Common appendix types

| Type                         | Job                                                                            | Typical contents                                                 | Sizing key    |
| ---------------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------- | ------------- |
| **Documents**                | Let the reader read a key source rather than only hear about it.               | Excerpts with headnotes, citation notes, and source lines.       | `documents`   |
| **Data tables**              | Present series, comparisons, and reference data that would clog the narrative. | Panels, ledgers, units, denominators, source lines, table notes. | `tables`      |
| **Maps and gazetteer**       | Locate places and explain spatial arguments.                                   | Maps with dated layers; a dictionary-style gazetteer.            | `maps`        |
| **Chronology**               | Give a dated sequence the narrative cannot repeat.                             | Dated entries with event, place, and source.                     | `chronology`  |
| **Historiography**           | Explain the state of interpretation and guide the reader.                      | An essay and an annotated bibliography.                          | `guide`       |
| **Methodology**              | Explain how data were assembled, coded, or estimated.                          | Inclusion rules, transformations, limitations, and checks.       | `methodology` |
| **Exercises and answer key** | Support courses or individual study.                                           | Questions, tasks, and worked answers.                            | `exercises`   |

The `Sizing key` column is the argument to `tools/estimate_book.py --appendices`. The calibrated
page and word allowances, and the genre-by-genre planning defaults, are in
[sizing](sizing.md#4-appendix-type-menu) §4–5.

### Named back matter

A glossary, works list, further-reading guide, afterword, or HTML index is back matter, not an
appendix. An HTML index is added only when specifically requested. Name the file after its job and
place it in the back-matter sequence:

| Type                               | File                         | Job                                                                    | Sizing key        |
| ---------------------------------- | ---------------------------- | ---------------------------------------------------------------------- | ----------------- |
| **Afterword**                      | `back/NN-afterword.md`       | A short closing essay after the main text; it precedes the appendices. | `afterword`       |
| **Glossary**                       | `back/NN-glossary.md`        | Define terms the book uses in a specialized way.                       | `glossary`        |
| **Bibliography**                   | `back/NN-bibliography.md`    | A works list; choose one works-list form.                              | `bibliography`    |
| **References**                     | `back/NN-references.md`      | A works list; choose one works-list form.                              | `references`      |
| **Further reading**                | `back/NN-further-reading.md` | An annotated reader's guide; choose one works-list form.               | `further-reading` |
| **HTML index (only if requested)** | `back/NN-index.md`           | Linked entries to headings or anchors, curated and checked.            | `index`           |

The back-matter keys are the argument to `tools/estimate_book.py --back-matter`. At most one of
bibliography, references, and further-reading is allowed. A glossary is not an appendix merely
because it is alphabetical. An HTML index is not part of the default plan. The named vocabulary is
deliberately small; if a book needs another named back-matter type, add it to the checker, the
build, and this document in the same change rather than disguising it as an appendix.

### Appendix rules

- **An appendix must contain the material it promises.** A list of intended tables, maps, or
  documents is not an appendix.
- **One purpose per appendix.** Do not combine a document collection, a data atlas, and a
  bibliography in one undifferentiated file.
- **Tables are numbered within the owning appendix:** “App. B, Table 2”. Maps, figures, and images
  use the book-wide sequences.
- **Every table has a caption, source line, and notes.** Every reproduced document has a headnote,
  citation, and rights record.
- **Data tables come from `data/`.** See [data](data.md). Do not retype a table into Markdown from
  memory.
- **Visuals come from `images/`.** See [visuals](visuals.md). Do not promise a map that has no
  register row and no asset plan.
- **Notes go at the end of the appendix**, in the same combined list used elsewhere.

### Exercise and answer-key workflow

Books with exercises need a decision about answers before the first exercise is written. Record it
in `outline.md`.

| Question                   | Options                                                                                          | Rule                                                                                                                                                                                     |
| -------------------------- | ------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Where do answers live?** | A separate appendix; the end of each chapter; or an instructor-only supplement outside the book. | A separate appendix is the default for self-study. Do not hide answers at the end of a chapter behind a page break that reflows unpredictably.                                           |
| **Who sees them?**         | Every reader; instructors only; or a named access group.                                         | If answers are instructor-only, say so in the book, give the access route, and do not promise them to the reader. A companion file is not part of the EPUB unless it is in the manifest. |
| **What is an answer?**     | A final result; a worked solution; a sample response; or a grading rubric.                       | Label the kind. A numerical answer without its assumptions is incomplete; an open essay has a sample response or rubric, not a single “correct” answer.                                  |
| **How are they numbered?** | By chapter and exercise number; by section; by difficulty.                                       | Use the same numbering as the exercises. An answer key that requires a second lookup is a defect.                                                                                        |
| **What rights apply?**     | Author-written; adapted from a source; contributed by a teacher.                                 | Adapted exercises and answers need permission and credit. Do not reproduce a publisher's instructor manual.                                                                              |
| **Who checks them?**       | The author; a subject reviewer; a solver who did not write them.                                 | Every answer is solved independently before publication. A key with one wrong answer damages the whole book's credibility.                                                               |

The answer key follows the same notation, units, and accessibility rules as the exercises. For
mathematics, check that the answer key's symbols render and that a screen reader can follow the
steps. For computing, give the tested code and the environment. For education, align each answer
with the stated learning objective.

---

## 6. Parts and part framing

Parts are mandatory. Every chapter lives in `body/NN-part/`, even when the book has only one part. A
part is an interpretive group, not a date bin and not a second table of contents.

- **Count.** A book has one to twelve parts. The hard maximum is 12.
- **Chapters.** A part holds at least one chapter. Three to six chapters per part is a balanced
  default at the calibrated 9,000-word chapter; avoid a one-chapter part unless the structure
  requires it.
- **Length bands.** Short is 8–15 chapters, Medium is 16–30, and Long is 31–50. The hard maximum is
  50 chapters.
- **Directory.** `body/01-part/`, `body/02-part/`, and so on. The two-digit prefix is the part
  number.
- **File order.** A part introduction is optional and, if present, is the first file. Chapters
  follow. A part conclusion is optional and, if present, is the last file. Prefixes are sequential
  from `00`.
- **Chapter numbers.** The chapter number is global. The file prefix is local to the part.
  `body/02-part/01-chapter-3.md` is the first file in Part 2 and Chapter 3 in the book.
- **Part introduction.** 500–1,500 words. State the part's question, scope, and route; do not
  summarize the chapters in advance or turn the introduction into Chapter 0.
- **Part conclusion.** 300–800 words, normally shorter than the introduction. Harvest the part's
  claims and build the bridge to the next unit; introduce no new evidence.
- **TOC depth.** Keep `--toc-depth=1`. A part introduction is a level-one entry; the chapters are
  level-one entries too, so the TOC is flat but ordered. Do not raise the depth to manufacture
  nesting: that adds every level-two section and floods the TOC.
- **Silent parts.** A part with neither a part introduction nor a part conclusion is a structural
  grouping only; it does not appear as a named part in the book. Use framing files when the part
  name should reach the reader.
- **Preface.** A preface is not included by default. Add one only when the author specifically
  requests it; without that request, the Introduction is `front/00-introduction.md`. When requested,
  it uses `front/00-preface.md` and moves the Introduction to `front/01-introduction.md`. It is
  built before the Introduction and appears at TOC depth 1. Do not add it to the chapter count or
  renumber the chapters. Budget its words and pages separately from the 10-page front/back
  allowance.

---

## 7. Length and budget

### Words, text pages, and total pages

Three different measures are in play. Do not use one as a substitute for another.

| Measure         | What it counts                                                                                                                                                                                                                                                         | Where it is checked                                                    |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| **Body words**  | Prose, headings, table cells, table captions, and table source/notes lines. Excludes image captions, image alt text, footnote definitions, link destinations, and fenced or inline code.                                                                               | `tools/check_book.py`; `make budget BOOK=bookNN` reads the same count. |
| **Text pages**  | A planning allowance, not a PDF page number. A line's allowance is `ceil(body words / words per page)`. The total is the sum of the rounded lines plus any fixed front/back-matter allowance. Images, image captions, and combined note lists are outside the measure. | `make budget BOOK=bookNN` (`tools/check_budget.py`).                   |
| **Total pages** | The finished volume: text pages plus the space taken by images, captions, and notes in the actual layout.                                                                                                                                                              | A PDF proof, measured after layout.                                    |

**Definitions for the budget table.**

1. **Words** means the checker's body-word count. It is not a word-processor count, which usually
   includes notes, captions, and code.
2. **Text pages** means the budget allowance. Compute it line by line as
   `ceil(words / words per page)`; do not compute one quotient for the whole book. Rounding the
   total instead of the lines understates short units.
3. **Front/back matter** is a fixed page allowance with no manuscript word count. Generated title,
   rights, and contents pages are charged here.
4. **Notes, images, and image captions** are estimated separately. They are not capped by the
   text-page budget; this keeps footnote length governed by evidence rather than an arbitrary page
   count.
5. **The finished volume will usually be longer** than the text-page count once images and notes are
   set; a denser layout can make it shorter, so measure the proof.

### Measuring words per page

1. Build a footnote-free PDF proof.
2. Count body words with the checker. The count follows the definition above.
3. Divide body words by the PDF's page count.
4. Record the measure in `outline.md` with the date and layout assumptions.
5. Recheck it after a layout change; do not silently equate a Markdown page with a finished page.

A common calibration for a 10.5–11 pt serif on US Letter with generous margins is about 500 words
per page. Treat that as a starting measure, not a universal law. A smaller trim, larger type, or
more tables will change it.

### Estimating before drafting

Use [sizing](sizing.md) and `tools/estimate_book.py` to turn the planned part count, chapter count,
appendix program, and named back matter into a body-word and text-page allowance before filling the
outline budget. The calibrated defaults for a full-length book are 18 pages (9,000 words) per
chapter, a 2-page (1,000-word) part introduction and a 1-page (500-word) part conclusion per part, a
20-page (10,000-word) Introduction, 15 pages (7,500 words) per generic appendix, and 10 front/back
pages. A preface is a manuscript unit; add it with `--preface-pages` only when specifically
requested, rather than folding it into the 10-page front/back allowance. An HTML index is a
requested back-matter unit, added with `--back-matter index` only when the author specifically
requests it.

```bash
make sizing
python3 tools/estimate_book.py --chapters 30 --parts 6 --appendices documents,chronology,guide
python3 tools/estimate_book.py --back-matter glossary,bibliography
python3 tools/estimate_book.py --target-pages 600 --appendices documents,chronology,guide
python3 tools/estimate_book.py --markdown
```

The estimator uses the same body-word definition and, by default, the same 500-word measure as
`make budget BOOK=bookNN`; pass `--words-per-page` when the layout is calibrated differently.
`--markdown` writes an outline-ready budget table with aggregate `Part introductions`,
`Part conclusions`, `Chapters`, `Appendices`, and `Back matter` rows. `--json` is for other tools.
The estimate is a planning allowance, not a promise: reconcile it with `make budget BOOK=bookNN` and
the PDF proof.

### Allocating the budget

Use this table in `outline.md` and fill it for the book:

| Component                                    | Units | Words | Text pages | Notes                                                   |
| -------------------------------------------- | ----- | ----: | ---------: | ------------------------------------------------------- |
| Front and back matter outside the manuscript | —     |     — |          — | Generated or added separately.                          |
| Preface (only if requested)                  | 1     |     — |          — | A manuscript unit; do not fold into front/back matter.  |
| Introduction                                 | 1     |     — |          — | —                                                       |
| Part introductions                           | P     |     — |          — | Sum of part introduction allowances, or list each part. |
| Part conclusions                             | P     |     — |          — | Sum of part conclusion allowances, or list each part.   |
| Chapters                                     | N     |     — |          — | Sum of chapter allowances.                              |
| Appendix A                                   | 1     |     — |          — | —                                                       |
| Appendix B                                   | 1     |     — |          — | —                                                       |
| Glossary (optional)                          | 1     |     — |          — | Named back matter, not an appendix.                     |
| **Total**                                    | —     |     — |          — | Must reconcile with the target.                         |

Charge each item once. The words column is the checker's count for a drafted unit or the target for
a planned unit; say which in the notes. Aggregate rows are allowed for `Part introductions`,
`Part conclusions`, `Chapters`, `Appendices`, and `Back matter` when the table does not also list
the individual units; do not count both. Every manuscript file must be mapped by an individual row
or an aggregate group, or `make budget-check BOOK=bookNN` reports `budget-file-unmapped`. Reconcile
the arithmetic whenever an allowance changes. Start from the estimator's `--markdown` table when the
plan is new; it produces the aggregate form the checker expects. Run `make budget BOOK=bookNN` to
see the checker count, the outline figure, the computed text pages, and the difference.
`make budget BOOK=bookNN` reports drift; `make budget-check BOOK=bookNN` fails on it. Neither tool
replaces the measured PDF at release.

### Length targets

- **Preface:** not included unless the author specifically requests one. When requested, set a
  target in the outline and budget it separately from the Introduction and front/back matter. The
  estimator defaults to no preface; pass `--preface-pages` or `--preface-words` only for a requested
  preface.
- **Part introduction:** 500–1,500 words, with 1,000 words as the estimator default. A short part
  can use 300–600 words; a part that marks a large shift can use 800–1,500. Do not exceed about
  2,000 words; at that point it wants to be a chapter.
- **Part conclusion:** 300–800 words, with 500 words as the estimator default. Keep it shorter than
  the part introduction and do not introduce new evidence.
- **Chapter:** the outline sets a word target, usually 3,000–10,000 words for a general non-fiction
  chapter. For a full-length book, the calibrated 95% prediction interval is 7,100–10,800 words,
  with a mean of 9,000 words (18 pages); a chapter that needs 15,000 words may be two chapters. If
  you write to a fixed target, expect actual output at about 0.971 of it, within about 4%.
- **Introduction:** long enough to state the problem, thesis, method, scope, and route. A short book
  usually needs 2,000–6,000 words; a full-length book of 25–50 chapters can justify 8,000–11,000.
  The estimator defaults to 10,000 words for a full-length book; pass `--introduction-pages` for a
  shorter one.
- **Appendix:** set by its type and contents, not by a symmetrical count. The calibrated menu runs
  from a 6-page gazetteer to a 31-page document anthology; a generic appendix is 15 pages. A data
  appendix may be longer than a chronology, but dense tables must be budgeted by rows and a layout
  proof, not words.
- **Named back matter:** set by its job. A glossary or requested index is usually 3,000–6,000 words;
  a works list is 2,000–4,000; an afterword is 1,000–3,000. Choose one works-list form, not three.
  The default is no index; add one only when specifically requested.
- **Section:** a numbered section should be readable in one sitting. If it has more than four or
  five subsections, consider splitting it.

Do not pad or omit evidence to hit a page count. Reallocate space or compress repetition instead.

---

## 8. Files and naming

### Manuscript files

```text
front/
  00-preface.md               # only when specifically requested; Introduction then becomes 01
  00-introduction.md
body/
  01-part/
    00-part-introduction.md   # optional
    01-chapter-1.md
    02-chapter-2.md
    NN-part-conclusion.md     # optional
  02-part/
    00-part-introduction.md
    01-chapter-3.md
    ...
back/
  00-appendix-a.md
  01-appendix-b.md
  02-glossary.md              # named back matter, not an appendix
  03-bibliography.md          # optional; one works list only
```

- **Prefixes:** every file in `front/`, each part directory, and `back/` has a sequential two-digit
  prefix starting at `00`. The prefix controls reading order inside its directory. It is not a
  global number.
- **Preface:** not included by default. When specifically requested, it is `front/00-preface.md`;
  the Introduction moves to `front/01-introduction.md`. It uses the `preface-` note prefix, has one
  H1, and has no chapter number. Do not use it for acknowledgments or a second introduction.
- **Introduction:** `front/00-introduction.md`, or `front/01-introduction.md` after a requested
  preface.
- **Parts:** `body/NN-part/` with a two-digit part number. Parts are mandatory. A part introduction,
  if present, is `00-part-introduction.md`; a part conclusion, if present, is the last file and
  takes the next sequential prefix.
- **Chapters:** `NN-chapter-N.md`, where `NN` is the local file prefix and `N` is the global chapter
  number. They need not match. In `body/02-part/`, `01-chapter-3.md` is the first file and
  Chapter 3.
- **Appendices:** `NN-appendix-a.md`, `NN-appendix-b.md`, and so on. Letters are contiguous from
  `a`; the two-digit prefix is the back-matter position.
- **Named back matter:** `NN-glossary.md`, `NN-bibliography.md`, `NN-references.md`,
  `NN-further-reading.md`, `NN-afterword.md`, or `NN-index.md`. An afterword precedes the
  appendices; the other named files follow them. An index is included only when specifically
  requested. Choose at most one of bibliography, references, and further-reading.
- **Stable names.** Do not rename or renumber a file to repair a mistaken citation. Repair the
  citation and the affected planning records.
- **One level-one heading per file.** The H1 carries the part, chapter, or appendix number and
  title; a requested preface and named back matter carry their title only.
- **Titles live inside the file and in `outline.md`, not in the file name.** Changing a title does
  not change a path.

### Note-key prefixes

| Unit                                        | Prefix                                             | Example                   |
| ------------------------------------------- | -------------------------------------------------- | ------------------------- |
| Preface                                     | `preface-`                                         | `[^preface-scope]`        |
| Introduction                                | `intro-`                                           | `[^intro-scope]`          |
| Part 1 introduction or conclusion           | `part01-`                                          | `[^part01-route]`         |
| Chapter 1                                   | `ch01-`                                            | `[^ch01-pandoc]`          |
| Chapter 12                                  | `ch12-`                                            | `[^ch12-series]`          |
| Appendix A                                  | `app-a-`                                           | `[^app-a-document-1]`     |
| Appendix B                                  | `app-b-`                                           | `[^app-b-census]`         |
| Glossary                                    | `glossary-`                                        | `[^glossary-unit]`        |
| Bibliography / References / Further reading | `bibliography-`, `references-`, `further-reading-` | `[^bibliography-primary]` |
| Afterword / Index                           | `afterword-`, `index-`                             | `[^afterword-scope]`      |

Use descriptive keys, not numbers. A key is stable even when its position in the note list changes.
The prefix uses the global chapter number or part number, not the local file prefix.

### Build order

The build reads `front/` by prefix, then every `body/NN-part/` directory by part number and the
files inside it by prefix, then `back/` by prefix. Keep the manuscript files in that order; do not
rely on directory listing order.

### Registers and records

| File                            | Varies per book? | Job                                                                                    |
| ------------------------------- | ---------------- | -------------------------------------------------------------------------------------- |
| `outline.md`                    | Yes              | The plan: structure, entries, budgets, conventions.                                    |
| `status.md`                     | Yes              | The current stage, file status, production status, blockers.                           |
| `visuals.md`                    | Yes              | The visual register: maps, figures, images, captions, alt text, rights.                |
| `metadata.yaml`                 | Yes              | Title, author, rights, language, cover alt text.                                       |
| `data/`                         | Yes              | Data records for tables.                                                               |
| `images/`                       | Yes              | Visual assets and the cover.                                                           |
| `docs/`                         | No               | The invariant system: process, design, style, evidence, data, visuals, Kindle, genres. |
| `AGENTS.md`                     | No               | Development and build instructions.                                                    |
| `styles/`, `tools/`, `Makefile` | No               | The build system.                                                                      |

---

## 9. Kindle-first constraints by design

These decisions belong in the outline and the chapter architecture. They are not repairs to make
after the book is written.

| Constraint                    | Design decision                                                                                                                           | Reference                                                 |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| **Reflowable reading**        | No fixed page, spread, or absolute layout. Use relative sizes and let the reader control type and margins.                                | [Kindle §2](kindle.md#2-format-and-package)               |
| **Small screen**              | Keep sections short; avoid wide tables; design maps and figures for a 3.5-inch-wide grayscale screen.                                     | [Kindle §7–8](kindle.md#7-images-maps-and-charts)         |
| **Grayscale**                 | Never use color alone to carry meaning. Use tone, pattern, labels, and line style.                                                        | [Visuals §5](visuals.md#5-visual-design-standards)        |
| **Body typography**           | Do not force body font family, size, line height, color, background, or justification in CSS.                                             | [Kindle §6](kindle.md#6-html-and-css)                     |
| **Notes**                     | Put notes at the end of each manuscript unit. Use one combined, named list. Test pop-ups and return links.                                | [Kindle §9](kindle.md#9-notes-cross-references-and-links) |
| **Images**                    | Plan a small, high-value visual program. 300 PPI at display size; alt text; HTML captions; no text baked into the image.                  | [Kindle §7](kindle.md#7-images-maps-and-charts)           |
| **Tables**                    | Use HTML tables, not images. Keep them narrow; split into panels before they become unreadable. Test at the smallest supported font size. | [Kindle §8](kindle.md#8-tables)                           |
| **Code, recipes, checklists** | Use text, not screenshots. Wrap long lines with `pre-wrap`; never rely on horizontal scrolling. Keep one action or step per line.         | [Kindle §6.5](kindle.md#65-code-recipes-and-checklists)   |
| **File size**                 | Fewer, simpler visuals; indexed PNGs; measure the converted file. Delivery fees and minimum prices depend on size.                        | [Kindle §7.3, §13](kindle.md#73-file-size-and-delivery)   |
| **Navigation**                | A logical TOC with linked entries; no page numbers; a flat or two-level structure.                                                        | [Kindle §4](kindle.md#4-navigation)                       |
| **Accessibility**             | Headings, lists, table headers, alt text, language attributes, and sufficient contrast.                                                   | [Kindle §10](kindle.md#10-accessibility)                  |
| **Cover**                     | A separate marketing cover; the KDP EPUB omits it and KDP adds it during title setup.                                                     | [Kindle §3](kindle.md#3-cover)                            |

### What this means for chapter design

- A chapter that depends on a 10-column table, a county-level choropleth, or a full-page newspaper
  scan is not Kindle-first. Convert the argument to prose, a narrow table, a schematic, or a close
  reading.
- A chapter that needs 40 footnotes on one page may read poorly in a pop-up. Group notes where the
  evidence allows, but never remove a citation to reduce the count.
- A chapter that uses color to distinguish categories will fail on a grayscale device. Use labels
  and patterns.
- A chapter that assumes a fixed page for its opening image will reflow badly. Use a figure with a
  caption and let the image scale.

---

## 10. Genre conventions

The generic modules above are a menu. A genre document selects the required modules and adds
conventions for evidence, voice, and visuals.

- **Academic and humanities genres:** [history](genres/history.md),
  [philosophy](genres/philosophy.md), [religion](genres/religion.md),
  [language](genres/language.md), [science](genres/science.md), [mathematics](genres/math.md),
  [technology](genres/technology.md), [computing](genres/computing.md),
  [politics](genres/politics.md), [economics](genres/economics.md), [law](genres/law.md),
  [psychology](genres/psychology.md), [medicine](genres/medicine.md), [art](genres/art.md),
  [music](genres/music.md), [architecture](genres/architecture.md), and
  [literature](genres/literature.md).
- **Trade and practical genres:** [biography and memoir](genres/biography.md),
  [business and management](genres/business.md), [self-help and how-to](genres/self-help.md),
  [personal finance](genres/personal-finance.md), [sociology and anthropology](genres/sociology.md),
  [nature and environment](genres/nature.md), [education and textbooks](genres/education.md),
  [journalism and true crime](genres/journalism.md), [health and wellness](genres/health.md),
  [travel and guidebooks](genres/travel.md), [cooking and food](genres/cooking.md), and
  [spirituality and mindfulness](genres/spirituality.md). The [genre index](genres/README.md)
  summarizes the required modules and when to use each document.
- **History** is the worked example for the academic documents. The trade documents follow the same
  nine-section structure but replace the debate, study questions, and legacies with the decision,
  action, safety, and update modules their readers need. Use the practical chapter template in
  [outline §4.5](../book01/outline.md#45-template-for-a-practical-chapter) for those books.
- **Mixed books:** choose the dominant genre for the chapter architecture and record the exceptions
  in `outline.md`. A business history may use history's scene-and-debate modules and a how-to book's
  checklists. A book on the philosophy of science uses philosophy's argument architecture and
  science's evidence rules for its empirical premises.
- **Adding a genre:** choose the closest existing document as the model, keep the nine-section
  structure, and follow [AGENTS §13](../AGENTS.md#13-adding-a-genre-document). Do not edit an
  existing genre document to serve a different genre.

The outline must name the genre document and the modules it requires. A chapter file that omits a
required module is incomplete, even if the prose reads well.

---

## 11. Design checklist

- [ ] The book has an Introduction, at least one body part, at least one chapter, and at least one
      appendix.
- [ ] Every chapter lives in a `body/NN-part/` directory; the part count is at most 12 and the
      chapter count is at most 50.
- [ ] The outline records “No preface” and “No index” unless the author specifically requested
      either. A requested preface has an outline entry, a status row, and its own budget row; the
      Introduction is then `front/01-introduction.md`.
- [ ] Each part has at least one chapter. Part introductions and conclusions, if used, are in the
      first and last position and have word targets.
- [ ] Every chapter has a title, an opening, framing, a roadmap, and numbered sections.
- [ ] Every chapter has the modules its genre requires; every optional module earns its place.
- [ ] The Introduction states the question, thesis, method, scope, sources and silences, language,
      periodization, and reader's route.
- [ ] Every appendix contains the material it promises.
- [ ] A glossary, works list, further-reading guide, or index is named back matter, not an appendix.
- [ ] Every display table has an owner, a data record, a caption, and a source line.
- [ ] Every visual has a register row, a source, a rights basis, a caption, and alt text.
- [ ] The text-page budget reconciles and excludes images, captions, and notes; every manuscript
      file is mapped to a budget row.
- [ ] The part count, chapter count, appendix types, back-matter set, and Introduction allowance
      were checked with the [sizing estimator](sizing.md), and the assumptions are recorded in the
      outline.
- [ ] The book records an explicit index decision (“No index” unless specifically requested), an
      answer-key policy (if it has exercises), and its translation, calendar, and unit conventions.
- [ ] Consent, anonymization, right of reply, and legal review are recorded where the book uses
      human subjects or makes allegations.
- [ ] Code, recipes, and checklists reflow at the smallest supported font size and do not require
      horizontal scrolling.
- [ ] File names, directory numbers, and note-key prefixes follow the conventions.
- [ ] The design decisions in [§9](#9-kindle-first-constraints-by-design) are reflected in the
      outline, not deferred to release.
- [ ] The genre document is named in `outline.md`, and its required modules are present.
- [ ] `outline.md`, `status.md`, and `visuals.md` agree with the manuscript.
