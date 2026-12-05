# Appendix B. Data Tables

This appendix demonstrates a data table built from a verified record. The table is a view of
`data/appendix-b/`, not a hand-typed list. A real data appendix might contain population series,
election returns, economic indicators, casualty figures, or a reference matrix.

## Note on the Tables

The table below summarizes the manuscript file and note-key conventions used by the template. It is
a reference table, not an argument. Its data record is in `data/appendix-b/`.

Table 1 lists the convention for each unit type. The values are stable file patterns and note
prefixes, not observations that change from year to year.

| Unit                  | File pattern                           | Note prefix | Example            |
| --------------------- | -------------------------------------- | ----------- | ------------------ |
| **Introduction**      | `front/00-introduction.md`             | `intro-`    | `[^intro-scope]`   |
| **Part introduction** | `body/01-part/00-part-introduction.md` | `part01-`   | `[^part01-route]`  |
| **Chapter**           | `body/01-part/01-chapter-1.md`         | `ch01-`     | `[^ch01-pandoc]`   |
| **Appendix**          | `back/00-appendix-a.md`                | `app-a-`    | `[^app-a-brief]`   |
| **Glossary**          | `back/02-glossary.md`                  | `glossary-` | `[^glossary-unit]` |

**Caption.** Table 1. Manuscript file and note-key conventions.

**Source.** This repository’s `docs/book-design.md` §8. The production record, including the ledger
and cell files, is in `data/appendix-b/`.[^app-b-conventions]

**Notes.** The examples are illustrative keys, not a requirement to use those exact names. The
prefix is required; the descriptive part is chosen for the claim. A chapter with more than one
appendix uses the appendix letter in the prefix.

## How to Use the Record

The data record has four jobs:

1. **State the contract.** The ledger fixes the rows, columns, units, universes, and display numbers
   before any cell is filled.
2. **Verify each cell.** Every printed value has a source key, a locator, and a status.
3. **Check the arithmetic.** The checks file records the sums, ranges, and cross-table comparisons
   that were run.
4. **Build the table.** The manuscript table is drafted from the verified values, not retyped from a
   PDF.

A table is not finished because the CSV is complete. It is finished when the printed table, caption,
source line, notes, and textual reference exist and the table passes the screen test.

[^app-b-conventions]:
    Production record — this repository’s `data/appendix-b/ledger.csv`, `table-01.csv`, and
    `checks.md`. Used for: the demonstration table and its status. The record is internal to the
    template, not an external dataset.
