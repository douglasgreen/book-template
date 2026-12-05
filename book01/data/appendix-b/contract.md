# Appendix B, Table 1 contract

**Status:** Frozen demonstration contract, November 29, 2026.

## Claim

The template's manuscript files and note keys follow one stable naming convention, so a writer can
recognize a unit's file and note prefix from its role.

## Display and owner

- **Display:** App. B, Table 1.
- **Owner:** Appendix B, "Note on the Tables."
- **Table ID:** `app-b-table-01`.

## Rows

Five printed rows, in this order:

| Row ID   | Row label         |
| -------- | ----------------- |
| `t01-01` | Introduction      |
| `t01-02` | Part introduction |
| `t01-03` | Chapter           |
| `t01-04` | Appendix          |
| `t01-05` | Glossary          |

There are no reserve rows and no panels.

## Columns

The leading label column is a printed cell column and has its own cell records.

| Column ID      | Printed label | Unit    | Definition                                               |
| -------------- | ------------- | ------- | -------------------------------------------------------- |
| `unit`         | Unit          | label   | The manuscript unit type.                                |
| `file_pattern` | File pattern  | pattern | The stable file-name pattern for the unit.               |
| `note_prefix`  | Note prefix   | prefix  | The required note-key prefix for the unit.               |
| `example`      | Example       | example | An illustrative note key. It is not a required key name. |

## Universe and period

- **Universe:** the template repository: its manuscript files and note-key conventions.
- **Period:** 2026, the template version. This is a reference table, not a time series.
- **Source key:** `app-b-conventions`.
- **Locator:** `docs/book-design.md` §8.

## Verification standard

Every printed cell has one cell record with a value, a source key, a locator, a transformation, and
a status. Row labels are printed cells too, so they have `unit` cell records even though the ledger
also carries `row_label`.

## Out of scope

- File-name patterns for part conclusions, prefaces, or other optional manuscript units.
- Note-key naming conventions for sources that are not manuscript notes.
- A change to the file-name or note-key vocabulary. That is a system change, not a data update.
