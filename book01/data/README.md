# Data Records

This directory holds the records behind the book's tables. A table in `front/`, `body/`, or `back/`
is a view of a verified record here, not a hand-typed list.

**Authority.** The data system is [`docs/data.md`](../../docs/data.md). The book plan is
[`outline.md`](../outline.md). The status of each dataset is in [`status.md`](../status.md) and in
the dataset's own README.

## Layout

```text
data/
  README.md
  <owner>/
    README.md          # purpose, status, files, how to reproduce
    contract.md        # frozen scope, rows, columns, units, display numbers
    ledger.csv         # one row per displayed row
    table-01.csv       # one row per cell, long format
    checks.md          # checks and results
    exceptions.md      # known gaps and decisions
```

An owner is a part, a chapter, an appendix, or a named back-matter file. Use lowercase directory
names: `appendix-b`, `ch12`, `glossary`.

## Current datasets

| Dataset                               | Owner      | Status                     | Printed table   |
| ------------------------------------- | ---------- | -------------------------- | --------------- |
| [`appendix-b/`](appendix-b/README.md) | Appendix B | `verified` (demonstration) | App. B, Table 1 |

## Adding a dataset

1. Read [`docs/data.md`](../../docs/data.md).
2. Create `data/<owner>/` with a README and a contract.
3. Add the ledger, the cell file, and the checks file.
4. Verify every printed cell against its exact locator.
5. Draft the manuscript table from the verified values.
6. Update `outline.md`, `status.md`, and the table's caption and source line, then run
   `make check-data BOOK=book01`.

## What not to do

- Do not commit raw restricted data. Commit the citation, download recipe, checksum, and derived
  values; keep the raw file in an ignored cache.
- Do not treat an unverified value as verified because it is in a CSV.
- Do not add a table, panel, or series outside the contract without updating the outline and the
  manuscript.
- Do not edit the manuscript table by hand after the data changes; rebuild it from the record.
