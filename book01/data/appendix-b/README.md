# Appendix B production record

**Status:** Demonstration dataset. All printed cells verified against the template documents,
November 29, 2026. The table is a reference table, not an external data series.

## What is here

| File                             | Purpose                                                                                        |
| -------------------------------- | ---------------------------------------------------------------------------------------------- |
| [`contract.md`](contract.md)     | Frozen table design: claim, rows, columns, units, universe, period, and verification standard. |
| [`ledger.csv`](ledger.csv)       | One row per displayed row in App. B, Table 1.                                                  |
| [`table-01.csv`](table-01.csv)   | Long-format cell records for App. B, Table 1, including the leading label column.              |
| [`checks.md`](checks.md)         | Checks run and their results.                                                                  |
| [`exceptions.md`](exceptions.md) | Unresolved gaps and decisions; currently none.                                                 |

The demonstration includes the contract and exceptions record so the full workflow is visible even
for a small reference table.

## Counts

| Item                                      | Count |
| ----------------------------------------- | ----: |
| Printed rows                              |     5 |
| Printed columns (including the row label) |     4 |
| Printed cells (rows × columns)            |    20 |
| Data cells in `table-01.csv`              |    20 |
| Verified cells                            |    20 |
| `n.a.` cells                              |     0 |
| `not_applicable` cells                    |     0 |

## Schema

The ledger uses the fields in [`docs/data.md`](../../../docs/data.md#4-ledger-schema). The cell file
uses the fields in [`docs/data.md`](../../../docs/data.md#5-cell-schema). The key fields for this
dataset are:

- `row_id`: `t01-01` through `t01-05`.
- `column_id`: `unit`, `file_pattern`, `note_prefix`, `example`.
- The `unit` cell records carry the printed row labels; the leading label column is a cell column
  too.
- `source_key`: `app-b-conventions`, which resolves to the note in `back/01-appendix-b.md`.
- `status`: `verified` for every printed cell.

## How to reproduce the table

1. Open `ledger.csv` and confirm five rows.
2. Open `table-01.csv` and confirm four cell records per row, including the `unit` label cell.
3. Check that every cell has a non-empty `value`.
4. Check that every `source_key` resolves to `app-b-conventions`.
5. Confirm that the manuscript table has the same five rows and four columns.
6. Run the checks in `checks.md` and `make check-data BOOK=book01`.

## What this dataset demonstrates

The table is a reference table: it describes the template's own file and note-key conventions. It
does not need an external source series, but it still has a source key, a locator, a status, and a
checks record. The same discipline applies to a table with thousands of external observations.

## Do not

- Do not add a sixth row or a fifth column without updating the manuscript table, the caption, the
  source line, `outline.md`, and `status.md`.
- Do not change a value in the CSV without changing the manuscript table in the same pass.
- Do not mark the table `verified` if a cell is `unverified` or a source key does not resolve.
