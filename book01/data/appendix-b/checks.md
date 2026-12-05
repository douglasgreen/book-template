# Appendix B checks

**Status:** Demonstration record. All checks below passed on November 29, 2026.

## Checks

| Check                               | Method                                                                                         | Result                                             |
| ----------------------------------- | ---------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| Ledger row count                    | Count rows in `ledger.csv` excluding the header.                                               | 5, as expected.                                    |
| Cell row count                      | Count rows in `table-01.csv` excluding the header.                                             | 20, four per printed row including the label cell. |
| Printed row and column count        | Compare the manuscript table to the ledger and cell file.                                      | 5 rows, 4 columns.                                 |
| Contract present                    | Check `contract.md` for the claim, rows, columns, universe, period, and verification standard. | Pass.                                              |
| Exceptions recorded                 | Check `exceptions.md`.                                                                         | Pass; no unresolved exceptions.                    |
| No blank values                     | Check every `value` field in `table-01.csv`.                                                   | Pass.                                              |
| No blank panels                     | Check every `panel` field.                                                                     | Pass; `—` for a table without panels.              |
| Unique row and column pairs         | Check every `(row_id, column_id)` pair.                                                        | Pass.                                              |
| Source keys resolve                 | Check that `app-b-conventions` is defined in `back/01-appendix-b.md`.                          | Pass.                                              |
| Locators present                    | Check every cell's `locator`.                                                                  | Pass; all point to `docs/book-design.md` §8.       |
| Display values match the manuscript | Compare the five rows and four columns to `back/01-appendix-b.md`.                             | Pass.                                              |
| Caption present                     | Check for `**Caption.** Table 1.` after the table.                                             | Pass.                                              |
| Textual reference present           | Check that the chapter cites Table 1 in the text.                                              | Pass.                                              |
| Table width                         | Count columns.                                                                                 | 4, within the house standard.                      |
| Table row count                     | Count body rows.                                                                               | 5, within the house standard.                      |
| Automated parity                    | Run `make check-data BOOK=book01`.                                                             | Pass.                                              |

## Not run

- **Kindle font-size-3 test.** The table has not been rendered on a phone or e-reader profile. Run
  it at release.
- **EPUB/PDF image and table inspection.** The demonstration table has no image; inspect the table
  in the EPUB and PDF proofs at release.

## Reproduce

```bash
python3 - <<'PY'
import csv
from pathlib import Path
p = Path('data/appendix-b')
with (p / 'ledger.csv').open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
with (p / 'table-01.csv').open(newline='', encoding='utf-8') as f:
    cells = list(csv.DictReader(f))
print('ledger rows:', len(rows))
print('cell rows:', len(cells))
print('printed rows:', len({r['row_id'] for r in cells}))
print('data columns:', len({c['column_id'] for c in cells}))
assert all(c['value'] for c in cells)
assert all(c['panel'] for c in cells)
assert len({(c['row_id'], c['column_id']) for c in cells}) == len(cells)
assert len(cells) == 20
assert len({c['column_id'] for c in cells}) == 4
print('checks: OK')
PY
```

The script is a convenience check, not a substitute for opening the source and verifying the values.
