# Data and Appendix Tables

**Purpose.** Define how to store, verify, and turn data into the book's tables, especially the
tables in a data appendix.

**Audience.** The author, data editor, research assistant, and anyone building or checking a table.

**Use this when.** A part, chapter, appendix, or named back-matter file promises a table, a series,
a comparison, a chronology, or a dataset. The data record lives in `data/`; the printed table lives
in a manuscript file.

**Related documents.** [Book design](book-design.md) · [Evidence](evidence.md) ·
[Visuals](visuals.md) · [Kindle requirements](kindle.md) · [Writing process](writing-process.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Contents.** [Principles](#1-principles) · [Directory](#2-directory-layout) ·
[Contract](#3-the-table-contract) · [Ledger](#4-ledger-schema) · [Cells](#5-cell-schema) ·
[Status](#6-status-vocabulary) · [Source keys](#7-source-keys) · [Workflow](#8-workflow) ·
[CSV conventions](#9-csv-conventions) · [Table design](#10-table-design-for-kindle) ·
[Cross-table rules](#11-cross-table-rules) · [Checks](#12-checks) · [Checklist](#13-data-checklist)

---

## 1. Principles

1. **The table is a view of a record.** Do not retype values from a PDF into Markdown. Put the
   values in a data file, verify them, and build the table from the verified record.
2. **One cell, one source, one status.** A value without a source key and an exact locator is a
   lead, not data.
3. **Freeze the contract before filling the cells.** Rows, columns, units, universes, and display
   numbers are design decisions. Changing them later is a coordinated change to the table, its
   notes, its caption, and every reference.
4. **No blank cells.** Use `n.a.` for not available and `—` for not applicable. A blank cell is a
   production error.
5. **The data record is not the printed table.** The CSV keeps source-stated values and
   transformations; the manuscript table prints the display values, caption, source line, and notes.
6. **The table must survive the device.** A table that is technically valid but unreadable on a
   phone is not finished. See [Kindle tables](kindle.md#8-tables).

---

## 2. Directory layout

Use one directory per owner. An owner is a part, a chapter, an appendix, or a named back-matter
file.

```text
data/
  README.md
  appendix-b/
    README.md          # purpose, status, files, how to reproduce
    contract.md        # frozen scope, rows, columns, units, display numbers
    ledger.csv         # one row per displayed row
    table-01.csv       # one row per cell, long format
    table-02.csv
    checks.md          # arithmetic, cross-table, and source checks with results
    exceptions.md      # known gaps, access failures, and decisions
  appendix-c/
    ...
```

- **`README.md`** states the owner's purpose, current status, file list, and any special
  reproduction steps.
- **`contract.md`** is the frozen design: table titles, panels, row caps, column definitions, units,
  universes, and display numbers. It prevents a table from growing by accident.
- **`ledger.csv`** is the row-level record. It says what will print.
- **`table-NN.csv`** is the cell-level record. It says what each printed cell contains and where it
  came from.
- **`checks.md`** records the checks actually run and their results.
- **`exceptions.md`** records unresolved discrepancies, access failures, and decisions that must be
  made before a table is called verified.

Small tables may not need every file. A one-table appendix still needs a README, a contract, a
ledger, a cell file, a checks record, and an exceptions record; write “No unresolved exceptions”
when there are none. Do not put raw restricted data in the repository; see [§9](#9-csv-conventions)
and [visuals §8](visuals.md#8-rights-and-provenance).

---

## 3. The table contract

Write the contract before seeding cells. It answers:

- **What is the table's claim?** One sentence. If the claim cannot be stated, the table is not
  ready.
- **What is the table's display number and owning unit?** “App. B, Table 2”; “Ch. 12, Table 1”.
- **What are the rows and columns?** Include the leading label column and every unit-bearing header.
- **What is the universe?** Geography, population, organization, or set of cases.
- **What is the observation period?** Census date, calendar year, fiscal year, or period.
- **What are the units and denominators?** Persons, percent, current dollars, constant dollars,
  acres, and the base year for any index.
- **What are the definitions?** Preserve the source's categories; do not silently merge “Black” and
  “enslaved”, “Hispanic” and “Latino”, or “Indian” and “Native American”.
- **What are the row and column caps?** The Kindle design limits are in
  [Kindle §8](kindle.md#8-tables). A data appendix may exceed the narrative table limits only if it
  is split into panels and tested.
- **What are the source keys?** The note keys that will support the table's cells and notes.
- **What is the verification standard?** Every cell checked against the exact locator, or an
  explicit `n.a.` or `not_applicable`.
- **What is out of scope?** Adjacent series, years, or cases that the table will not include.

The contract is frozen when the table enters drafting. A later change to the contract is a scope
change: update the outline, the manuscript table, the caption, the notes, and every cross-reference
in the same pass.

---

## 4. Ledger schema

`ledger.csv` has one row per displayed row.

| Field         | Meaning                                                                                                                                                                           |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `table_id`    | Stable ID, for example `app-b-table-01` or `ch12-table-01`.                                                                                                                       |
| `display`     | Printed number, for example `App. B, Table 1` or `Ch. 12, Table 1`.                                                                                                               |
| `title`       | Printed table title.                                                                                                                                                              |
| `panel`       | Panel letter, if the table is split into panels. `—` if the table has no panels; a blank cell is a production error.                                                              |
| `row_id`      | Stable row key, for example `t01-a-01`.                                                                                                                                           |
| `row_label`   | Printed row label.                                                                                                                                                                |
| `period`      | Observation year or period used in the row. A reference table may use the template or source version year and must define it in the contract.                                     |
| `universe`    | Geographic, population, organizational, or document universe for the row. A reference table may use the repository or dataset as its universe and must define it in the contract. |
| `source_keys` | Semicolon-separated note keys that support the row; the first is primary.                                                                                                         |
| `status`      | `not_started`, `unverified`, `verified`, `n_a`, `not_applicable`, `reserve`, or a `pending_*` status.                                                                             |
| `blocker`     | Named access or editorial blocker, if any.                                                                                                                                        |
| `note`        | Row-specific caveat that must survive into the table note.                                                                                                                        |

Every printed row has a row ID. A reserve row is allowed only when the table design needs layout
slack; it is not printed and must be marked `reserve`.

---

## 5. Cell schema

`table-NN.csv` is long format: one row per cell.

| Field                          | Meaning                                                                                                                                   |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `table_id`                     | Link to the ledger table.                                                                                                                 |
| `panel`, `row_id`, `row_label` | Link to the ledger row.                                                                                                                   |
| `column_id`                    | Stable column key, for example `total`, `urban_share`, `winner_ev`, `cost_constant`.                                                      |
| `column_label`                 | Printed column label.                                                                                                                     |
| `value`                        | Source-stated value used for checking; may be a count, a range, a percentage, or a unit-bearing string such as `$101 million`. No blanks. |
| `display_value`                | Value as it will print; use `n.a.` and `—` only where the convention applies.                                                             |
| `unit`                         | `persons`, `percent`, `square miles`, `current dollars`, `constant dollars`, `acres`, and so on.                                          |
| `observation_year`             | Observation year or period for the cell.                                                                                                  |
| `universe`                     | Geographic or population universe.                                                                                                        |
| `source_key`                   | Note key for the exact locator; may name more than one key.                                                                               |
| `locator`                      | Exact page, table, series, document, or dataset variable.                                                                                 |
| `transformation`               | `none`, `calculated`, `deflate`, `sum`, `ratio`, `clip`, and so on.                                                                       |
| `status`                       | Cell status; see [§6](#6-status-vocabulary).                                                                                              |
| `note`                         | Cell-specific caveat.                                                                                                                     |

Rules:

- No cell may have an empty `value`.
- The leading label column is a printed cell column too. Give every printed row label a cell record,
  using the contract's label-column ID such as `unit` or `label`, so the printed cell count equals
  the cell-record count.
- A cell that is not available is `n.a.`; a cell that does not apply is `—`.
- A calculated cell states the inputs and the formula in `transformation` or `note`.
- A cell with a secondary locator says “as cited in …” in the source key or note.
- Do not merge two categories into one cell without a note and a contract change.
- Do not round a source value before verification; keep the source-stated value and the display
  value separate.

---

## 6. Status vocabulary

| Status            | Meaning                                                          |
| ----------------- | ---------------------------------------------------------------- |
| `not_started`     | The row or table exists; no cells are present.                   |
| `unverified`      | A value is present but has not been checked against the locator. |
| `verified`        | The value was checked against the exact locator.                 |
| `n_a`             | The source explicitly does not provide the value.                |
| `not_applicable`  | The row or column does not apply; it prints as `—`.              |
| `pending_image`   | A page image has not been read or confirmed.                     |
| `pending_paywall` | A subscription or registration barrier blocks the check.         |
| `pending_print`   | A print or archival item has not been consulted.                 |
| `reserve`         | A row held for layout slack; it is not printed.                  |

The checker also accepts any `pending_*` status. Use it only for a named, documented blocker, and
record the blocker in `exceptions.md`; the three `pending_*` values above are the common cases.

A `verified` cell with a secondary locator verifies what the secondary work reports, not the unread
original. Say so in the note.

### Manuscript table status

The cell and row statuses above are not the same as the status of the printed table. Record the
table status in `status.md` and the outline's table register:

| Status       | Meaning                                                                                    |
| ------------ | ------------------------------------------------------------------------------------------ |
| `planned`    | The table is in the outline; no contract or data record exists.                            |
| `data-ready` | The contract, ledger, cells, and checks are complete; the manuscript table is not drafted. |
| `drafted`    | The manuscript table, caption, source line, notes, and textual reference exist.            |
| `verified`   | The printed table and its cross-references have been checked in the rendered book.         |

Do not mark a table `drafted` while a printed cell is `unverified`, `pending_image`,
`pending_paywall`, or `pending_print`. Do not mark a table `verified` until every printed cell,
note, caption, and cross-reference has been checked.

---

## 7. Source keys

- `source_keys` are the named footnote keys used in the manuscript: `app-b-census`, `app-b-series`,
  `ch12-turnout`.
- A source key must resolve to a citation note in the owning manuscript unit.
- A cell or row without a source key is a production blocker, not a formatting detail.
- Do not reuse a key for a different edition, passage, table, or qualification. Create a new
  descriptive key.
- When a source is replaced, update the key in the data file, the manuscript note, and the table
  source line together.
- A data source may have a production record in `sources.csv` (URL, access date, version, license,
  checksum) in addition to the manuscript note. The production record does not replace the
  reader-facing citation.

Minimal `sources.csv` fields, if the project needs one:

```csv
source_key,citation,url,accessed,version,license,redistributable,attribution,local_path,sha256,note_key,notes
```

A source without a `note_key` is a production blocker. A source with `redistributable=no` and a
tracked local path is a rights failure.

---

## 8. Workflow

1. **Write the contract.** Freeze the claim, rows, columns, units, universes, display numbers, and
   source keys.
2. **Create the ledger.** One row per displayed row, including panels and reserve rows.
3. **Seed the cells.** Add every cell for every row and column, including the leading label column.
   Do not add a column or row outside the contract.
4. **Verify.** Open the cited source and check the printed cell against the exact locator. Set the
   cell to `verified`, `n_a`, or `not_applicable`. If access fails, set the appropriate `pending_*`
   status and record it in `exceptions.md`.
5. **Resolve rows.** When every cell in a row is resolved, set the ledger row to `verified`.
6. **Check.** Run the arithmetic, uniqueness, range, and cross-table checks. Record the results in
   `checks.md`.
7. **Draft the table.** Build the Markdown table from the verified CSV. Do not retype values by
   hand.
8. **Add the apparatus.** Caption, source line, table notes, and a textual reference. Test the table
   at the smallest supported font size.
9. **Integrate.** Update `outline.md`, `status.md`, and every cross-reference in the same pass.

A table is not `drafted` because the CSV is complete. It is `drafted` when the printed table,
caption, source line, notes, and textual reference exist and the checks pass.

---

## 9. CSV conventions

- **UTF-8**, comma-separated, one header row.
- **Tidy, long format** for cells; one observation per row.
- **Stable IDs.** Do not reuse an ID for a different row or column.
- **No blank cells.** Use `n.a.` or `—` deliberately.
- **Units in the header or a unit field.** Do not leave a reader to guess.
- **Dates as the source labels them.** Distinguish calendar year, fiscal year, census date, and
  observation period.
- **Percentages:** one decimal unless the source reports more precision. A change in percentage
  points is not a percent change.
- **Money:** nominal dollars of the stated year; constant dollars only with the named index and base
  year.
- **Geography:** present-day boundaries unless the row says otherwise; historical rows give the
  boundaries in force.
- **Race and status:** keep historical categories and explain them. Do not use “Black” and
  “enslaved” interchangeably.
- **Rounding:** follow the source. Do not force a column to add when the components are
  independently rounded.
- **Flags:** define `(p)` for provisional, `(e)` for estimate, and any other flag in the table note.
- **Restricted data:** do not commit raw files that the license forbids redistributing. Commit the
  citation, download recipe, checksum, and derived values; keep the raw file in an ignored cache.

---

## 10. Table design for Kindle

The hard KDP limits are in [Kindle §8](kindle.md#8-tables). The house design standard is repeated
here because table shape is a data-design decision, not a formatting afterthought:

- **Four columns maximum, including the leading label column.** Five are allowed only for a short
  numeric matrix that passes the font-size-3 test; otherwise split into panels.
- **24 rows maximum per table block.** Split at a natural break or move the full series to a data
  appendix.
- **Twelve words maximum per cell.** Move definitions and caveats to the caption and notes.
- **No merged cells, no nested tables, no images of tables.** Use lettered panels if a matrix needs
  two levels.
- **Bold leading cell.** In Markdown, keep the house caption paragraph immediately after the table
  and bold the first cell of each body row.
- **One table, one job.** A table that tries to show election results, legal status, and chronology
  at once will fail.
- **Test at font size 3** on a phone profile and a 6-inch e-reader profile. A table with content cut
  off at the bottom of the screen is a critical quality issue.
- **Caption, source line, notes.** Use that order. The caption states what the table shows, the date
  or period, the unit, the universe, and the limit. The source line names the series, repository,
  identifier, and transformation. The notes carry cell-specific caveats. The checker tolerates a
  source or notes paragraph before the caption, but the house order is caption first.

If a table fails the test, split it, shorten the cells, or convert the comparison to prose. Do not
shrink the type below the body size or rasterize the table.

---

## 11. Cross-table rules

- **One series, one owner.** A national series belongs in one appendix table; a chapter prints an
  excerpt and cites the appendix.
- **Merge before add.** Before creating a table, check the chapter's existing tables and the data
  appendix. If the data already exist, merge or add a panel; do not duplicate.
- **Stable display numbers.** Assign display numbers centrally in the outline. A new table inserted
  earlier does not renumber the old ones automatically; a renumbering is a coordinated change.
- **No duplicate rows across tables** unless the duplication is the comparison. State why.
- **Cross-references use the printed number:** “App. B, Table 2”; “Ch. 12, Table 1”.
- **A chapter table that excerpts an appendix table cites the appendix** and does not silently
  change the definition, base year, or universe.

---

## 12. Checks

Record the checks and their results in `checks.md`.

### Data checks

- Row count matches the source extract or the documented subset.
- Every row has a unique stable ID.
- Every value has a unit and an observation year.
- Percentages have a denominator; money has a year and a price index if constant.
- Categories preserve the source's definitions; no silent merging.
- Sums reconcile, or the note explains why independently rounded components do not add.
- Missing values are `n.a.`, not zero; not applicable is `—`.
- The source version and locator are recorded.
- Every source key resolves to a manuscript note.

### Table checks

- The printed row and column count match the contract.
- Every printed cell, including every row label, matches its `display_value`.
- The caption, source line, and notes match the data record.
- The table is cited by number in the surrounding text.
- The table passes the font-size-3 and narrow-screen tests.
- The table appears in `outline.md`, `status.md`, and the data README.
- `make check-data BOOK=bookNN` passes: ledger rows, cell columns, and row labels agree with the
  manuscript table.

### Cross-table checks

- Shared series agree across the part, chapter, appendix, and back-matter tables.
- A series has one owner; excerpts cite the owner.
- Dates, units, universes, and definitions are consistent.
- A table that reprints a series states the transformation and the source vintage.

---

## 13. Data checklist

- [ ] The table has a one-sentence claim and an owner.
- [ ] The contract freezes rows, columns, units, universes, and display numbers.
- [ ] The ledger has one row per displayed row, including panels and reserve rows.
- [ ] Every cell has a value, a source key, a locator, and a status.
- [ ] The leading label column has a cell record for every printed row.
- [ ] No printed cell is `unverified`, `pending_image`, `pending_paywall`, or `pending_print`.
- [ ] Every source key resolves to a manuscript note.
- [ ] Arithmetic, uniqueness, range, and cross-table checks pass.
- [ ] The printed table matches the verified data, and `make check-data BOOK=bookNN` passes.
- [ ] The caption, source line, and notes are complete.
- [ ] The table is cited by number in the text.
- [ ] The table passes the font-size-3 and narrow-screen tests, or is split.
- [ ] `outline.md`, `status.md`, and the data README are current.
- [ ] Raw restricted data is not committed; derived values and checksums are.
