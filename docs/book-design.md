# Book Design

**Purpose.** Define the invariant architecture of a book in this template: its parts, the modules a chapter can use, the length and budget method, the file layout, and the Kindle-first decisions that apply before drafting begins.

**Audience.** The author, editor, and anyone who needs to know where a piece of the book belongs.

**Use this when.** Planning the book, seeding chapter files, deciding whether a chapter needs a scene, a debate, a table, or a visual, or checking that the manuscript has the right shape.

**Related documents.** [Writing process](writing-process.md) · [House style](style.md) · [Evidence](evidence.md) · [Data](data.md) · [Visuals](visuals.md) · [Kindle requirements](kindle.md) · [Genre conventions](genres/README.md)

**Contents.** [Principles](#1-design-principles) · [Structure](#2-book-structure) · [Chapter modules](#3-chapter-architecture) · [Introduction](#4-the-introduction) · [Appendices](#5-appendices) · [Parts](#6-parts) · [Length and budget](#7-length-and-budget) · [Files and naming](#8-files-and-naming) · [Kindle-first constraints](#9-kindle-first-constraints-by-design) · [Genre conventions](#10-genre-conventions) · [Checklist](#11-design-checklist)

---

## 1. Design principles

1. **A book is an argument, not a container.** Every chapter has a job in the book's argument. A chapter that only surveys a topic is not finished until it says what the survey establishes.
2. **Text first, visuals second.** Prose carries the argument. A table, map, figure, or image earns its place by doing something prose cannot do as clearly. See [visuals](visuals.md).
3. **Reflowable by design.** The book is read on phones, e-readers, tablets, and print proofs. No layout may depend on a fixed page, a facing page, a spread, or a font the reader does not control.
4. **Small-screen legibility is a design constraint, not a post-production fix.** Tables, maps, and figures are designed at the width of a small Kindle screen from the first sketch.
5. **Evidence is visible.** Citations, source lines, and limitations are part of the book's design, not an appendix added after the prose.
6. **Modules are chosen, not inherited.** A chapter may use epigraphs, a scene, a feature box, a debate, study questions, or further reading. The outline records which modules the book uses and the genre document explains why.
7. **Stable structure.** File names, section numbers, display numbers, and note keys stay stable after references are established. Repair the reference, not the number.
8. **One plan, one state.** `outline.md` is the plan. `status.md` is the current state. `visuals.md` is the visual register. Do not maintain competing versions.

---

## 2. Book structure

| Part | Required? | Job | Where it lives |
|---|---|---|---|
| **Front matter** | Yes | Title page, rights, contents. A preface or acknowledgments may be added if the book needs one. | Generated from `metadata.yaml` and the build; a preface may be a manuscript file. |
| **Introduction** | Yes | States the book's question, thesis, method, sources and silences, language, periodization, and reader's route. It is not Chapter 1. | `chapters/00-introduction.md` |
| **Parts** | Optional | Interpretive groupings of chapters. A part is not a date bin or a second table of contents. | Described in `outline.md`; divider pages are optional. |
| **Chapters** | Yes, at least one | Each chapter makes a bounded argument, supports it, and hands off to the next unit. | `chapters/NN-chapter-N.md` |
| **Appendices** | Yes, at least one | Reference material that would interrupt the narrative: documents, data tables, maps, chronology, glossary, methodology, or further reading. | `chapters/appendix-a.md`, `appendix-b.md`, … |
| **Back matter** | Optional | Acknowledgments, permissions, about the author, or a colophon. Notes stay with their manuscript unit, not in a separate bibliography. | A manuscript file or generated page, depending on the book. |

The Introduction, chapters, and appendices are the manuscript. Front and back matter are generated or added only when the book needs them.

---

## 3. Chapter architecture

A chapter is built from modules. The outline chooses the modules; the genre document says which are required. The order below is the default; a genre may reorder or omit modules, but the outline must record the choice.

| # | Module | Job | Typical length | Default |
|---:|---|---|---|---|
| 1 | **Title** | One level-one heading with the chapter number and descriptive title. A date range is optional. | One line | Required |
| 2 | **Epigraphs** | Two to four quotations that frame the chapter's problem, normally chosen to disagree productively. Each has an attribution and a citation note. | 2–4 short blockquotes | Optional; required by some genres |
| 3 | **Opening** | A documented scene, object, person, day, or concrete problem that makes the chapter's question urgent. End with the guiding question. | 250–400 words | Required |
| 4 | **Framing** | A short paragraph stating the years, scope, and evidentiary limits. | 1 paragraph | Required |
| 5 | **Roadmap** | A paragraph that matches the actual numbered sections. Write it after the structure is settled. | 1 paragraph | Required for multi-section chapters |
| 6 | **Numbered sections** | The argument, usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. The first subsection states the section's claim and structure. | The bulk of the chapter | Required |
| 7 | **Feature box** | A 150–250-word close reading of one document, object, image, place, dataset, or method. Lead with a bold label such as **In Focus.** or **The measure.** | 150–250 words | Optional |
| 8 | **Visuals and tables** | A registered map, figure, image, or table that carries part of the argument. Cite it by number and give it a caption, source line, and alt text. | As needed | Optional; every promised item must exist |
| 9 | **Debate or perspectives** | The last numbered section, normally with four subsections: what is settled; what is open; the lesson; the map of positions. A comparison table may be included. | 600–1,200 words | Optional; required by some genres |
| 10 | **Implications or legacies** | A 200–300-word connection to later developments, other cases, or the present. State a supported connection, not a political score. | 200–300 words | Optional; required by some genres |
| 11 | **Optional threads** | At most three short notes on cross-cutting themes, archives and silences, or distant chapter connections. Do not insert an empty heading. | 3 short paragraphs maximum | Optional |
| 12 | **Summary** | One bullet per major claim already argued. No new evidence. | 4–8 bullets | Required |
| 13 | **Study or discussion questions** | Eight to twelve analytical questions, from accessible to genuinely open. Include a comparison of interpretations, a contingency question, and a task using an identified source. | 8–12 questions | Optional; required by some genres |
| 14 | **Further reading** | A selective, annotated guide to primary sources, syntheses, and specialized studies. Give the edition and two sentences on each work's value and limits. | 5–15 entries | Optional |
| 15 | **Closing note and bridge** | A short closing reflection and a bridge that names the next unit's opening. The final chapter uses a closing note without a bridge. | 2 short paragraphs | Optional; required in a continuous narrative |
| 16 | **Notes** | One combined list of citations, explanations, qualifications, and editorial questions, ordered by first reference. | As needed | Required when the chapter makes sourced claims |

### Module rules

- **Do not use a module as filler.** An epigraph that does not frame the problem, a debate with no real disagreement, or study questions that are recall quizzes make the chapter worse.
- **The opening is not a summary.** It is a specific, documented entry into the problem. If the evidence does not support the scene, use a document, object, or question instead of inventing detail.
- **The roadmap follows the sections.** If the structure changes, rewrite the roadmap and repair every cross-reference in the same change.
- **The debate is not a both-sides ritual.** State the strongest version of each position, the evidence for it, and what it cannot explain.
- **The summary adds no new claims.** It is a reader's map of what the chapter established.
- **The bridge is a promise.** The next chapter's opening must take it up. Check both directions at integration.

### Bold labels

Bold labels name a move and close after the lead phrase: **The claim.**, **The scene.**, **The turning point.**, **The cost.**, **A closer look.**, **The measure.**, **In Focus.** Do not invent a new label without recording it in `outline.md` and the genre document. Do not bold whole paragraphs.

---

## 4. The Introduction

The Introduction is an unnumbered manuscript unit. It does the work no chapter can do without distorting its own argument.

**Required contents:**

1. **The problem.** The question or tension that makes the book necessary.
2. **The thesis.** The book's answer, stated provisionally and precisely.
3. **The method.** How the book argues, what counts as evidence, and how rival explanations are handled.
4. **Scope and periodization.** What the book covers, what it excludes, and why the boundaries fall where they do.
5. **Sources and silences.** The kinds of sources used, their limits, and whose voices are absent.
6. **Language and terms.** Contested names, translation policy, date systems, units, and key terms defined at first use.
7. **The reader's route.** How the parts and chapters fit together, and how a reader may navigate them.
8. **Notes.** One combined list at the end, following [evidence](evidence.md).

The Introduction does not need epigraphs, a feature box, a debate section, study questions, or a bridge to Chapter 1 unless the outline says so. It should end by handing the reader to Chapter 1.

---

## 5. Appendices

Appendices are reference material. They support the book without interrupting its argument. They use the same evidence and typography rules as the chapters, but they do not need a narrative roadmap, summary, study questions, or bridge.

### Common appendix types

| Type | Job | Typical contents |
|---|---|---|
| **Documents** | Let the reader read a key source rather than only hear about it. | Excerpts with headnotes, citation notes, and source lines. |
| **Data tables** | Present series, comparisons, and reference data that would clog the narrative. | Panels, ledgers, units, denominators, source lines, table notes. |
| **Maps and gazetteer** | Locate places and explain spatial arguments. | Maps with dated layers; a dictionary-style gazetteer. |
| **Chronology** | Give a dated sequence the narrative cannot repeat. | Dated entries with event, place, and source. |
| **Historiography or further reading** | Explain the state of interpretation and guide the reader. | An essay and an annotated bibliography. |
| **Glossary** | Define terms the book uses in a specialized way. | Term, definition, and a cross-reference. |
| **Methodology** | Explain how data were assembled, coded, or estimated. | Inclusion rules, transformations, limitations, and checks. |
| **Exercises and answer key** | Support courses or individual study. | Questions, tasks, and worked answers. |

### Appendix rules

- **An appendix must contain the material it promises.** A list of intended tables, maps, or documents is not an appendix.
- **One purpose per appendix.** Do not combine a document collection, a data atlas, and a bibliography in one undifferentiated file.
- **Tables are numbered within the owning appendix:** “App. B, Table 2”. Maps, figures, and images use the book-wide sequences.
- **Every table has a caption, source line, and notes.** Every reproduced document has a headnote, citation, and rights record.
- **Data tables come from `data/`.** See [data](data.md). Do not retype a table into Markdown from memory.
- **Visuals come from `images/`.** See [visuals](visuals.md). Do not promise a map that has no register row and no asset plan.
- **Notes go at the end of the appendix**, in the same combined list used elsewhere.

---

## 6. Parts

Parts are optional interpretive groupings. They are useful when a book has a large number of chapters and the argument moves through distinct phases. A part is not a date bin and not a second table of contents.

- Describe each part in `outline.md`: its title, purpose, chapters, and the argument that connects them.
- A part may be represented only in the outline and the table of contents. Divider pages are optional.
- If the book uses part divider pages, create a manuscript file for each divider and update the file manifest and checker. The default template does not assume divider files.
- A part-ending reflection must have a home and a word budget. It must not become an unplanned extra chapter.

---

## 7. Length and budget

### Text pages versus total pages

- **Text pages** count prose, tables, epigraphs, feature boxes, questions, further reading, front matter, and appendices.
- **Images, image captions, and the combined note lists** are estimated separately and are not capped by the text-page budget. This keeps footnote length governed by evidence rather than an arbitrary page count.
- The finished volume will be longer than the text-page count once images and notes are set.

### Measuring words per page

1. Build a footnote-free PDF proof.
2. Count body words, excluding image captions, image alt text, footnote definitions, and fenced or inline code. Table cells, table captions, source lines, and headings count as text. Use the checker's count, which follows this definition.
3. Divide body words by the PDF's page count.
4. Record the measure in `outline.md` with the date and layout assumptions.
5. Recheck it after a layout change; do not silently equate a Markdown page with a finished page.

A common calibration for a 10.5–11 pt serif on US Letter with generous margins is about 500 words per page. Treat that as a starting measure, not a universal law. A smaller trim, larger type, or more tables will change it.

### Allocating the budget

Use this table in `outline.md` and fill it for the book:

| Component | Units | Words | Text pages | Notes |
|---|---|---:|---:|---|
| Front and back matter outside the manuscript | — | — | — | Generated or added separately. |
| Introduction | 1 | — | — | — |
| Part or chapter group | — | — | — | Optional. |
| Chapters | N | — | — | Sum of chapter allowances. |
| Appendix A | 1 | — | — | — |
| Appendix B | 1 | — | — | — |
| Appendix C | 1 | — | — | — |
| **Total** | — | — | — | Must reconcile with the target. |

Charge each item once. Round each unit up to the next page only if the book's measure requires it, and say so. Reconcile the arithmetic whenever an allowance changes.

### Length targets

- **Chapter:** the outline sets a word target, usually 3,000–10,000 words for a general non-fiction chapter. A chapter that needs 15,000 words may be two chapters.
- **Introduction:** long enough to state the problem, thesis, method, scope, and route; usually 2,000–6,000 words.
- **Appendix:** set by its contents, not by a symmetrical count. A data appendix may be longer than a glossary.
- **Section:** a numbered section should be readable in one sitting. If it has more than four or five subsections, consider splitting it.

Do not pad or omit evidence to hit a page count. Reallocate space or compress repetition instead.

---

## 8. Files and naming

### Manuscript files

```text
chapters/
  00-introduction.md
  01-chapter-1.md
  02-chapter-2.md
  ...
  NN-chapter-N.md
  appendix-a.md
  appendix-b.md
  appendix-c.md
```

- **Introduction:** exactly `00-introduction.md`.
- **Chapters:** `NN-chapter-N.md`, where `NN` is the zero-padded chapter number and `N` is the same number. Chapter 1 is `01-chapter-1.md`; Chapter 12 is `12-chapter-12.md`.
- **Appendices:** `appendix-a.md`, `appendix-b.md`, and so on. The letters are contiguous and follow the chapters in the build.
- **No part files by default.** Parts are an outline-level grouping. Add divider files only if the book needs them, and update the checker and build.
- **Stable names.** Do not rename or renumber a file to repair a mistaken citation. Repair the citation and the affected planning records.
- **One level-one heading per file.** The H1 carries the chapter or appendix number and title.
- **Titles live inside the file and in `outline.md`, not in the file name.** Changing a title does not change a path.

### Note-key prefixes

| Unit | Prefix | Example |
|---|---|---|
| Introduction | `intro-` | `[^intro-scope]` |
| Chapter 1 | `ch01-` | `[^ch01-pandoc]` |
| Chapter 12 | `ch12-` | `[^ch12-series]` |
| Appendix A | `app-a-` | `[^app-a-document-1]` |
| Appendix B | `app-b-` | `[^app-b-census]` |

Use descriptive keys, not numbers. A key is stable even when its position in the note list changes.

### Build order

The build reads the Introduction first, then the chapter files in numeric order, then the appendix files in letter order. Keep the manuscript files in that order; do not rely on directory listing order.

### Registers and records

| File | Varies per book? | Job |
|---|---|---|
| `outline.md` | Yes | The plan: structure, entries, budgets, conventions. |
| `status.md` | Yes | The current stage, file status, production status, blockers. |
| `visuals.md` | Yes | The visual register: maps, figures, images, captions, alt text, rights. |
| `metadata.yaml` | Yes | Title, author, rights, language, cover alt text. |
| `data/` | Yes | Data records for tables. |
| `images/` | Yes | Visual assets and the cover. |
| `docs/` | No | The invariant system: process, design, style, evidence, data, visuals, Kindle, genres. |
| `AGENTS.md` | No | Development and build instructions. |
| `styles/`, `tools/`, `Makefile` | No | The build system. |

---

## 9. Kindle-first constraints by design

These decisions belong in the outline and the chapter architecture. They are not repairs to make after the book is written.

| Constraint | Design decision | Reference |
|---|---|---|
| **Reflowable reading** | No fixed page, spread, or absolute layout. Use relative sizes and let the reader control type and margins. | [Kindle §2](kindle.md#2-format-and-package) |
| **Small screen** | Keep sections short; avoid wide tables; design maps and figures for a 3.5-inch-wide grayscale screen. | [Kindle §7–8](kindle.md#7-images-maps-and-charts) |
| **Grayscale** | Never use color alone to carry meaning. Use tone, pattern, labels, and line style. | [Visuals §5](visuals.md#5-visual-design-standards) |
| **Body typography** | Do not force body font family, size, line height, color, background, or justification in CSS. | [Kindle §6](kindle.md#6-html-and-css) |
| **Notes** | Put notes at the end of each manuscript unit. Use one combined, named list. Test pop-ups and return links. | [Kindle §9](kindle.md#9-notes-cross-references-and-links) |
| **Images** | Plan a small, high-value visual program. 300 PPI at display size; alt text; HTML captions; no text baked into the image. | [Kindle §7](kindle.md#7-images-maps-and-charts) |
| **Tables** | Use HTML tables, not images. Keep them narrow; split into panels before they become unreadable. Test at the smallest supported font size. | [Kindle §8](kindle.md#8-tables) |
| **File size** | Fewer, simpler visuals; indexed PNGs; measure the converted file. Delivery fees and minimum prices depend on size. | [Kindle §7.3, §13](kindle.md#73-file-size-and-delivery) |
| **Navigation** | A logical TOC with linked entries; no page numbers; a flat or two-level structure. | [Kindle §4](kindle.md#4-navigation) |
| **Accessibility** | Headings, lists, table headers, alt text, language attributes, and sufficient contrast. | [Kindle §10](kindle.md#10-accessibility) |
| **Cover** | A separate marketing cover; the KDP EPUB omits it and KDP adds it during title setup. | [Kindle §3](kindle.md#3-cover) |

### What this means for chapter design

- A chapter that depends on a 10-column table, a county-level choropleth, or a full-page newspaper scan is not Kindle-first. Convert the argument to prose, a narrow table, a schematic, or a close reading.
- A chapter that needs 40 footnotes on one page may read poorly in a pop-up. Group notes where the evidence allows, but never remove a citation to reduce the count.
- A chapter that uses color to distinguish categories will fail on a grayscale device. Use labels and patterns.
- A chapter that assumes a fixed page for its opening image will reflow badly. Use a figure with a caption and let the image scale.

---

## 10. Genre conventions

The generic modules above are a menu. A genre document selects the required modules and adds conventions for evidence, voice, and visuals.

- **Available genres:** [history](genres/history.md), [philosophy](genres/philosophy.md), [religion](genres/religion.md), [language](genres/language.md), [science](genres/science.md), [mathematics](genres/math.md), [technology](genres/technology.md), [computing](genres/computing.md), [politics](genres/politics.md), [economics](genres/economics.md), [law](genres/law.md), [psychology](genres/psychology.md), [medicine](genres/medicine.md), [art](genres/art.md), [music](genres/music.md), [architecture](genres/architecture.md), and [literature](genres/literature.md). The [genre index](genres/README.md) summarizes the required modules and when to use each document.
- **History** is the worked example. It requires epigraphs, a documented opening scene, a debate section, legacies, study questions, and further reading. The other documents follow its structure and replace the history-specific rules.
- **Mixed books:** choose the dominant genre for the chapter architecture and record the exceptions in `outline.md`. A business history may use history's scene-and-debate modules and a how-to book's checklists. A book on the philosophy of science uses philosophy's argument architecture and science's evidence rules for its empirical premises.
- **Adding a genre:** choose the closest existing document as the model, keep the nine-section structure, and follow [AGENTS §10](../AGENTS.md#10-adding-a-genre-document). Do not edit an existing genre document to serve a different genre.

The outline must name the genre document and the modules it requires. A chapter file that omits a required module is incomplete, even if the prose reads well.

---

## 11. Design checklist

- [ ] The book has an Introduction, at least one chapter, and at least one appendix.
- [ ] Every chapter has a title, an opening, framing, a roadmap, and numbered sections.
- [ ] Every chapter has the modules its genre requires; every optional module earns its place.
- [ ] The Introduction states the question, thesis, method, scope, sources and silences, language, periodization, and reader's route.
- [ ] Every appendix contains the material it promises.
- [ ] Every display table has an owner, a data record, a caption, and a source line.
- [ ] Every visual has a register row, a source, a rights basis, a caption, and alt text.
- [ ] The text-page budget reconciles and excludes images, captions, and notes.
- [ ] File names and note-key prefixes follow the conventions.
- [ ] The design decisions in [§9](#9-kindle-first-constraints-by-design) are reflected in the outline, not deferred to release.
- [ ] The genre document is named in `outline.md`, and its required modules are present.
- [ ] `outline.md`, `status.md`, and `visuals.md` agree with the manuscript.
