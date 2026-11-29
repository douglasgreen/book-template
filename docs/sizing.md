# Book Sizing

**Purpose.** Provide a calibrated, repeatable way to estimate a book's body words and text pages before drafting, and to choose a chapter count and appendix program that fit a page target.

**Audience.** The author, editor, or AI agent planning a book in this template.

**Use this when.** Filling the budget in `outline.md`, choosing a chapter count, deciding which appendices to include, or checking whether a page goal is realistic.

**Related documents.** [Book design](book-design.md#7-length-and-budget) · [Writing process](writing-process.md#4-stage-1--plan-the-book) · [Genre conventions](genres/README.md) · [Data](data.md) · [Visuals](visuals.md) · [Kindle requirements](kindle.md#23-package-limits)

**Contents.** [What the estimate is](#1-what-the-estimate-is) · [Calibration](#2-calibration) · [The estimator](#3-the-estimator) · [Appendix type menu](#4-appendix-type-menu) · [Appendix types by genre](#5-appendix-types-by-genre) · [Working backward](#6-working-backward-from-a-page-goal) · [Using the estimate](#7-using-the-estimate-in-this-repository) · [Limits](#8-limits-and-caveats) · [Checklist](#9-checklist)

---

## 1. What the estimate is

The estimate is a planning allowance for body words and text pages. It is not a PDF page count, a promise, or a substitute for the measured proof.

It uses the same three measures as the rest of the system:

| Measure | What it counts | How this document uses it |
|---|---|---|
| **Body words** | Prose, headings, table cells, table captions, and table source/notes lines. Excludes image captions, image alt text, footnote definitions, link destinations, and fenced or inline code. | The word estimate. The same count is produced by `tools/check_book.py` and read by `make budget`. |
| **Text pages** | A planning allowance: `ceil(body words ÷ words per page)` per unit, plus a fixed front/back-matter allowance. Notes, images, image captions, and code are outside it. | The page estimate. |
| **Total pages** | The finished volume: text pages plus the space taken by notes, images, captions, and tables in the actual layout. | A PDF proof, measured after layout. Not estimated here. |

The default measure is **500 body words per text page**, calibrated for a 10.5–11 pt serif on US Letter with the project's PDF stylesheet. It is a convention, not a physical constant. Change it with `--words-per-page` and record the new measure in `outline.md`.

### Planning defaults at a glance

| Unit | Plan on | 95% limits | Basis |
|---|---|---|---|
| **Preface (optional)** | 0 pages / 0 words by default | — | A manuscript unit; add it with `--preface-pages` or `--preface-words`. It is not part of the 10-page front/back allowance. |
| **Introduction** | 10,000 words / 20 pages | 7,900–11,800 words / 16–24 pages | One finished Introduction; the limits are modeled from chapter variability, not an empirical interval. |
| **Chapter** | 9,000 words / 18 pages | 7,100–10,800 words / 14–22 pages | 50 drafted chapters; 95% prediction interval. |
| **Chapter written to a fixed target** | Target × 500 words | ±4% | Actual output was 0.971 ± 0.016 of target. |
| **Appendix** | 7,500 words / 15 pages | Type-dependent | Use the [type menu](#4-appendix-type-menu); no pooled interval is estimable. |
| **Front/back matter** | 10 pages | — | Planning allowance. |

The 95% **confidence** interval for the average chapter is narrower, 8,700–9,200 words. It says where the mean lies, not where the next chapter will land. Use the 7,100–10,800 prediction interval for budgeting.

The estimate is calibrated from one finished 50-chapter book produced with this workflow. Its intervals describe what that workflow produced, not history books, trade books, or textbooks in general. A different subject, genre, or page design can justify different lengths; that is a scope decision the estimator cannot make.

---

## 2. Calibration

### 2.1 The source book

| Group | Files | Body words | Pages at 500 |
|---|---|---:|---:|
| Introduction | 1 | 9,849 | 19.7 |
| Chapters | 50 | 447,576 | 895.2 |
| Appendix A (documents) | Finished | 15,171 | 30.3 |
| Appendix B (tables) | Finished | 11,684 | 23.4 |
| Appendices C–E | Stage 3 outlines | 49,411 | — |
| **Manifest total** | — | **533,691** | — |
| **Finished body text** | — | **484,280** | **969** |

The 49,411 words in Appendices C–E are specifications, not reader-facing text, so they are outside the finished count. The finished body text is 484,280 words, about 969 text pages at 500 words per page. The 954-page PDF is 15 pages shorter, about 1.5% below the text-page allowance; a typeset proof can differ in either direction because the 500-word page is a convention and notes and images are outside it. The source project also reported the book as 46 pages short of its 1,000-page target; that is a scope finding, not a contradiction of the estimate.

### 2.2 Chapters

| Statistic | Value |
|---|---:|
| Chapters | 50 |
| Mean | 8,952 words |
| Median | 9,006 words |
| Standard deviation | 897 words |
| Range | 6,892–11,157 words |
| 95% prediction interval for a new chapter | 7,100–10,800 words; 14–22 pages |
| 95% confidence interval for the mean chapter | 8,700–9,200 words |

A normality check passes (Shapiro–Wilk p = 0.76), so the t-based prediction interval is defensible. The distinction matters:

- The **prediction interval** says where the next chapter will land. Use **7,100–10,800 words** for budgeting.
- The **confidence interval** says where the average chapter lies. It is narrower because averaging reduces noise. Do not use it to budget a new chapter.

### 2.3 The fixed-target finding

The 50 chapters were not random draws. Each was written to a page target in the source project's README, and the targets rose from 16.5 pages in Chapters 1–10 to 20.3 pages in Chapters 31–40. Actual output divided by target is **0.971 ± 0.016**, with no drift by part.

The practical lesson is more important than the interval: **chapter length is a design input.** Most of the observed 10% spread across chapters is the choice of a 14–23 page target, not writing noise. Pick a target, and the draft lands within about 4% of it.

Two cautions:

1. The default **18 pages** in this document is the observed mean output, not a drafting target. If you write to a target of 18 pages, expect about 17.5 pages (0.971 × 18). If the allowance must be met, set the drafting target about 3% higher, or accept the small undershoot.
2. A target is not a quota. Do not pad or cut evidence to hit it. Reallocate space or split the chapter instead.

### 2.4 The Introduction

The Introduction is one observation: 9,849 words, 19.7 pages. The 7,900–11,800 word range in the planning table is an assumption that borrows the chapter coefficient of variation; it is not an empirical interval.

The estimator defaults to **10,000 words / 20 pages** for a full-length book. That is appropriate for a book of roughly 25–50 chapters. A shorter book needs a shorter Introduction; pass `--introduction-pages` or `--introduction-words` rather than accepting the full-length default. The [book design](book-design.md#7-length-and-budget) guidance gives the short-book range as 2,000–6,000 words.

### 2.5 Appendices

Two appendices are finished and three are Stage 3 outlines. No 95% interval is estimable. The observed design space runs from a 5–6 page catalog or gazetteer to a 31-page document anthology. That range is the design space, not a confidence statement.

Do not pool the appendix types. The pooled mean is 15,253 words with a 95% prediction interval of roughly 3,800–26,700 words: statistically valid and practically useless, because the population mixes document collections with six-page chronologies. Use the [type menu](#4-appendix-type-menu).

---

## 3. The estimator

### 3.1 The formula

Let **k** be the number of chapters, **m** the number of appendices, and assume the default 18-page chapter and 15-page appendix:

```text
Text pages  ≈ 30 + 18k + 15m
Body words  ≈ 10,000 + 9,000k + 7,500m
```

The 30 fixed pages are **10 pages of front/back matter plus a 20-page Introduction**. The 18 pages per chapter are 9,000 words at 500 words per page, which rounds the observed 8,952-word mean. The 15 pages per appendix are 7,500 words. An optional preface adds its own words and pages; the formula above assumes none.

The source project's word formula is `15,000 + 9,000k + 7,500m`. The extra 5,000 words are a word-equivalent for the 10 front/back pages. This repository's body-word count excludes generated front/back matter, so the tool reports **10,000** as the fixed word term and charges the 10 front/back pages separately. The page total is the same; the word total is the count the checker will produce. Do not mix the two formulas in one budget table.

### 3.2 The constants

| Constant | Default | Meaning |
|---|---:|---|
| **Words per text page** | 500 | The project measure. Change only after calibrating a new layout. |
| **Front/back matter** | 10 pages | Generated title, rights, and contents pages; no body words. |
| **Preface** | 0 pages / 0 words | Optional manuscript unit; add it explicitly rather than folding it into front/back matter. |
| **Introduction** | 20 pages / 10,000 words | Full-length default. Scale down for a short book. |
| **Chapter** | 18 pages / 9,000 words | Observed mean, not a drafting target. |
| **Appendix** | 15 pages / 7,500 words | Generic formula default. Use the type menu when the type is known. |

The no-argument default is 20 chapters and three generic appendices: a mid-size demonstration plan, not a recommendation for a particular book. Run the estimator with the book's real chapter count and appendix types.

### 3.3 Commands

```bash
make sizing
make sizing SIZING_ARGS="--chapters 30 --appendices documents,chronology,guide"
python3 tools/estimate_book.py
python3 tools/estimate_book.py --chapters 30 --appendices documents,chronology,guide
python3 tools/estimate_book.py --target-pages 600 --appendices documents,chronology,guide
python3 tools/estimate_book.py --json
python3 tools/estimate_book.py --markdown
python3 tools/estimate_book.py --types
```

`make sizing` runs the default estimate; `SIZING_ARGS` passes options through Make. The tool is standalone: it needs only Python 3.9+ and reads no repository file, so the same script can be copied into a new book repository. It uses the configured words-per-page measure and the `ceil` rule described above.

### 3.4 Options

| Option | Default | Use |
|---|---|---|
| `--chapters` | 20 | Number of chapters. |
| `--chapter-pages` | 18 | Text-page allowance per chapter. |
| `--chapter-words` | — | Body words per chapter; pages are derived. |
| `--preface-pages` | 0 | Optional preface text-page allowance. |
| `--preface-words` | — | Optional preface body words; pages are derived. |
| `--introduction-pages` | 20 | Text-page allowance for the Introduction. |
| `--introduction-words` | — | Introduction body words; pages are derived. |
| `--appendices` | `3` | Comma-separated types, a count, or `none`. |
| `--appendix-pages` | 15 at 500 for generic | Uniform page allowance for unqualified appendix types. |
| `--appendix-words` | 7,500 for generic | Uniform word allowance for unqualified appendix types. |
| `--front-matter-pages` | 10 | Fixed front/back allowance. |
| `--words-per-page` | 500 | Body words per text page. |
| `--target-pages` | — | Solve for the chapter count nearest a page target; do not combine with `--chapters`. |
| `--json` | — | Machine-readable report. |
| `--markdown` | — | Outline-ready `Component / Words / Text pages` table. |
| `--types` | — | Print the appendix type menu and exit. |

`--appendices` accepts three forms:

- `documents,chronology,guide` — one appendix of each type.
- `3` — three generic appendices at 15 pages each.
- `documents:25,chronology:7` — explicit page allowances. A `:pages` value uses the current measure to derive words.

A uniform `--appendix-pages` or `--appendix-words` applies to unqualified types; an explicit `type:pages` wins. Do not combine `--appendix-words` with `type:pages`.

`--json` returns an object with `assumptions`, `estimate`, `ranges`, and `target` (null unless `--target-pages` is used). `--markdown` returns only the budget table, so it can be pasted directly into `outline.md`.

### 3.5 Example output

For 30 chapters and three typed appendices:

```text
Measure: 500 body words per text page
Front/back matter: 10 pages
Introduction: 20 pages, 10,000 words
Chapters: 30 × 18 pages = 540 pages, 270,000 words
Appendices: documents (31), chronology (7), guide (14) = 52 pages, 25,450 words

Text pages: 622
Body words: 305,450
```

The same plan as a budget table:

| Component | Words | Text pages | Notes |
|---|---:|---:|---|
| Introduction | 10,000 | 20 | Sizing estimate. |
| Chapters | 270,000 | 540 | 30 chapters × 18 pages. |
| Appendices | 25,450 | 52 | documents (31), chronology (7), guide (14). |
| Front/back matter | — | 10 | Fixed allowance; generated pages. |
| **Total** | **305,450** | **622** | Text pages exclude notes, images, and captions. |

For comparison, 30 chapters and three **generic** 15-page appendices total **615 pages and 302,500 body words**. The 307,500-word figure in the source research includes the 5,000-word front/back equivalent; this repository's body-word count does not.

---

## 4. Appendix type menu

Use the type menu when the appendix's job is known. The calibrated types come from the source book's finished or outlined appendices. The planning defaults are reasonable starting points, not empirical estimates.

### 4.1 Calibrated types

| Key | Type | Plan on | Source range | Notes |
|---|---|---|---|---|
| `documents` | Documents anthology | 31 pages / 15,200 words | One finished appendix | Excerpts with headnotes, citation notes, and source lines. |
| `tables` | Data tables | 24 pages / 11,700 words | 23–25 pages | Dense tables typeset at 8 pt. Budget by rows, cells, and a layout proof, not by 500 words per page. |
| `guide` | Historiography or further reading | 14 pages / 6,750 words | 12–15 pages / 6,000–7,500 words | Annotated guide to interpretations and sources. |
| `chronology` | Chronology | 7 pages / 3,500 words | 6–8 pages / 3,000–4,000 words | Dated entries with event, place, and source. |
| `maps` | Maps and gazetteer | 6 pages / 2,750 words | 5–6 pages / 2,500–3,000 words | Gazetteer text only; map plates are outside the text-page count. |

### 4.2 Planning defaults, not calibrated

| Key | Type | Plan on | Notes |
|---|---|---|---|
| `glossary` | Glossary | 6 pages / 3,000 words | Scale with the number of terms. |
| `methodology` | Methodology | 12 pages / 6,000 words | Inclusion rules, transformations, limitations, and checks. |
| `exercises` | Exercises and answer key | 12 pages / 6,000 words | Scale with the exercise count; an answer key can double the space. |
| `index` | HTML index | 6 pages / 3,000 words | Entries and links; no page numbers. |
| `generic` | Generic appendix | 15 pages / 7,500 words | The formula default when the type is unknown. |

The five calibrated types average about 16 pages, not 15. The formula's 15-page generic default is a round planning number, not the mean of the menu. Use the type menu when the type is known; use `generic` only when it is not.

### 4.3 Appendix rules that affect size

- **One purpose per appendix.** A document collection, a data atlas, and a bibliography in one file will not fit any single type.
- **A document appendix is not a data appendix.** A 31-page anthology and a 24-page table set have different production work and different page behavior.
- **Dense tables do not obey 500 words per page.** The source book's table appendix is 11,684 words but a 25-page typeset proof at 8-point table setting. Budget it by rows, cells, and a layout proof. See [data](data.md) and [Kindle §8](kindle.md#8-tables).
- **Maps and plates are outside the text-page count.** The `maps` allowance covers gazetteer text. Add the map pages from the visual register and a PDF proof.
- **Notes are outside the count.** They scale with claims, not pages. The source book has 3,328 notes and needs separate space. See [Kindle §9](kindle.md#9-notes-cross-references-and-links).
- **An appendix must contain the material it promises.** A list of intended tables, maps, or documents is not an appendix. See [book design §5](book-design.md#5-appendices).

---

## 5. Appendix types by genre

The genre document governs the chapter modules; it does not require a fixed appendix count. The table below is a planning guide for the appendices a genre commonly needs. The outline decides the actual set.

| Genre | Typical appendix keys | Usual count |
|---|---|---:|
| **History** | `documents`, `chronology`, `guide`, `maps` | 2–4 |
| **Philosophy** | `glossary`, `guide`, `documents` | 1–3 |
| **Religion** | `documents`, `chronology`, `glossary`, `guide` | 1–3 |
| **Language** | `glossary`, `tables`, `documents` | 1–3 |
| **Science** | `methodology`, `tables`, `glossary`, `guide` | 1–3 |
| **Mathematics** | `exercises`, `glossary`, `methodology` | 1–3 |
| **Technology** | `glossary`, `methodology`, `tables` | 1–2 |
| **Computing** | `exercises`, `glossary`, `methodology`, `tables` | 1–3 |
| **Politics** | `documents`, `tables`, `chronology`, `glossary` | 1–3 |
| **Economics** | `tables`, `documents`, `chronology`, `guide` | 1–3 |
| **Law** | `documents`, `tables`, `glossary`, `chronology` | 1–3 |
| **Psychology** | `methodology`, `tables`, `glossary`, `guide` | 1–3 |
| **Medicine** | `methodology`, `tables`, `glossary`, `guide` | 1–3 |
| **Art** | `documents`, `chronology`, `glossary`, `guide` | 1–3 |
| **Music** | `documents`, `chronology`, `glossary`, `guide` | 1–3 |
| **Architecture** | `documents`, `maps`, `glossary`, `guide` | 1–3 |
| **Literature** | `documents`, `chronology`, `guide`, `glossary` | 1–3 |
| **Biography and memoir** | `chronology`, `documents`, `guide`, `maps` | 1–3 |
| **Business and management** | `tables`, `glossary`, `generic` | 1–2 |
| **Self-help and how-to** | `generic`, `tables`, `glossary` | 1–2 |
| **Personal finance** | `tables`, `generic`, `glossary` | 1–3 |
| **Sociology and anthropology** | `methodology`, `documents`, `tables` | 1–3 |
| **Nature and environment** | `methodology`, `tables`, `maps`, `glossary` | 1–3 |
| **Education and textbooks** | `exercises`, `glossary`, `tables` | 1–2 |
| **Journalism and true crime** | `chronology`, `documents`, `methodology`, `guide` | 1–3 |
| **Health and wellness** | `tables`, `glossary`, `generic` | 1–2 |
| **Travel and guidebooks** | `maps`, `tables`, `glossary` | 1–2 |
| **Cooking and food** | `tables`, `glossary`, `generic` | 1–2 |
| **Spirituality and mindfulness** | `glossary`, `documents`, `guide` | 1–2 |

Use `generic` for worksheets, forms, templates, and other practical material that does not match a calibrated type. The 15-page generic allowance is a starting point; a short worksheet appendix can use `generic:6`, and a long workbook can use `generic:30`. An HTML index is a book-level decision, not a genre default; add `index` to the list when the outline chooses one.

These are planning defaults, not genre requirements. A history book with no chronology is not incomplete; a philosophy book with no glossary may be right if the terms are defined at first use. Do not add an appendix to fill a quota. The genre index in [genres](genres/README.md) is the authority for required chapter modules.

---

## 6. Working backward from a page goal

The `--target-pages` option solves for the chapter count that comes nearest a page target, using the current Introduction and appendix program.

| Target pages | Chapters, 3 appendices | Chapters, 5 appendices |
|---:|---:|---:|
| 300 | 13 | 11 |
| 500 | 24 | 22 |
| 750 | 38 | 36 |
| 1,000 | 51 | 50 |
| 1,200 | 63 | 61 |

The table uses 18 pages per chapter, a 20-page Introduction, 10 front/back pages, 15-page generic appendices, and no preface. It rounds to the nearest chapter, so the estimate may land a few pages above or below the target. For example, 500 pages with three appendices gives 24 chapters and 507 pages; with five appendices it gives 22 chapters and 501 pages.

At 18 pages per chapter, the total page count is:

| Chapters | 1 appendix | 3 appendices | 5 appendices |
|---:|---:|---:|---:|
| 10 | 225 | 255 | 285 |
| 20 | 405 | 435 | 465 |
| 30 | 585 | 615 | 645 |
| 40 | 765 | 795 | 825 |
| 50 | 945 | 975 | 1,005 |
| 60 | 1,125 | 1,155 | 1,185 |

At 30 chapters and three appendices: **615 pages, 302,500 body words**. At 50 chapters and five appendices: **1,005 pages, 497,500 body words**. The source research reports 307,500 and 502,500 for the same plans because its word formula includes the 5,000-word front/back equivalent. Use the page totals for planning and the body-word totals for `make budget`.

A 500-page book is about 24 chapters and three appendices. A 1,000-page book is about 51 chapters and three appendices, or 50 chapters and five. The source book's 50-chapter, five-appendix structure is therefore almost exactly a 1,000-page book. Use the estimator for the exact plan; the table is a sanity check.

---

## 7. Using the estimate in this repository

1. **Fix the chapter count and appendix types first.** The estimate is only as good as the plan. A chapter that will be split into two is two chapters.
2. **Run the estimator.** Use `--chapters`, `--appendices`, `--introduction-pages`, and, if the book uses one, `--preface-pages` to match the plan. Use `--target-pages` if the page goal comes first.
3. **Paste the markdown table into `outline.md` §8.** `--markdown` writes aggregate `Chapters` and `Appendices` rows, which `tools/check_budget.py` accepts when no individual chapter or appendix rows are present. Keep the measure line: "500 words per text page," or the measure you passed to `--words-per-page`. If the book uses the optional preface, keep its row; the budget checker maps `Preface` to `chapters/00-preface.md`.
4. **Keep the outline authoritative.** The generated table is a starting plan. Replace aggregate rows with individual rows when the draft makes that useful, but do not keep both: the checker warns about a duplicate aggregate.
5. **Run `make budget`.** It compares the checker's body-word count with the outline table and computes text pages line by line. `make budget-check` fails on drift at release. Before the units are seeded, the aggregate rows have no files to compare and the checker reports `budget-aggregate-empty`; that is a planning-stage warning, not a sizing failure.
6. **Reconcile with the proof.** Text pages exclude notes, images, captions, and code; the PDF sets them, and its length can differ in either direction. Run `make pdf`, measure the text length, and record the difference. Do not report the estimate as the measured length.
7. **Update coupled records.** When the chapter count, appendix set, or measure changes, update `outline.md`, `status.md`, and the affected unit entries in the same change.

The estimator does not read `outline.md`, and `check_budget.py` does not run the estimator. That separation is deliberate: the plan is a human decision, the checker compares the draft with the plan, and the PDF measures the result.

---

## 8. Limits and caveats

- **One book, one process.** The intervals describe what this workflow produced. A different subject can justify longer chapters or more appendices; that is a scope decision the model cannot make.
- **The Introduction has n = 1.** The 7,900–11,800 range borrows the chapter coefficient of variation and is a planning assumption. The honest statement is: one observation, 9,849 words; plan 16–24 pages.
- **Two finished appendices.** No 95% interval is estimable. The 5–31 page range is the design space, not a confidence statement.
- **Dense tables do not obey 500 words per page.** Budget a table appendix by rows, cells, and a layout proof. See [data](data.md).
- **Notes and images stay outside the count.** Notes scale with claims, not pages. Images and captions take space in the proof. Budget them separately.
- **The 500-word page is a convention.** The source measured about 496 words per page in the footnote-free PDF. That is close enough for planning, not for a page guarantee.
- **Chapter targets drive the spread.** Pick a target deliberately. Do not treat the 18-page default as a quota or the 7,100–10,800 interval as a license to write a 22-page chapter without a reason.
- **The estimate is not the acceptance check.** `make budget` and the measured PDF are. An estimate that reconciles with nothing is a guess with a table around it.
- **Front/back matter is a fixed allowance.** The 10 pages cover generated title, rights, and contents pages. A book with acknowledgments or other generated back matter may need more; pass `--front-matter-pages` and record the decision. An optional preface is a manuscript unit, not generated front matter: add it with `--preface-pages` and keep its own budget row. An HTML index is normally an appendix and uses the `index` type instead.

---

## 9. Checklist

- [ ] The chapter count and appendix types are recorded in `outline.md`.
- [ ] The optional preface, if used, has its own allowance and budget row.
- [ ] The estimator has been run with the planned values, and the output is in `outline.md` §8.
- [ ] The measure line states 500 body words per text page, or the calibrated replacement.
- [ ] The budget table uses one form: aggregate rows or individual rows, not both.
- [ ] Appendix types match the genre and the outline; no appendix is added to fill a quota.
- [ ] Notes, images, captions, tables, and code are budgeted separately from text pages.
- [ ] `make budget` passes or every drift is explained; `make budget-check` passes at release.
- [ ] The PDF proof has been measured, and the difference from the text-page allowance is recorded.
- [ ] The estimate and its caveats are not presented as a guarantee.
