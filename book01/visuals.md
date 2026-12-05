# Visual Register

**Status:** No interior visuals are registered for the demonstration book. The marketing cover is
recorded separately in [`images/cover.md`](images/cover.md).

**Authority.** This file is the book-specific register of maps, figures, and images. The invariant
visual system is [`docs/visuals.md`](../docs/visuals.md). The book plan is
[`outline.md`](outline.md). Data tables are recorded in the outline and in [`data/`](data/).

**Rule.** No map, figure, or image enters a part, chapter, appendix, or named back-matter file
without a row here. A row is a promise; a missing asset at release is a blocker, not a detail. The
marketing cover is outside this register: it is recorded in [`images/cover.md`](images/cover.md) and
is not counted as an interior visual.

---

## 1. Register

| ID  | Display | Type | Owner | Title | Claim | Coverage | Source keys | Rights | Asset | Caption | Alt | Status | Blocker                         |
| --- | ------- | ---- | ----- | ----- | ----- | -------- | ----------- | ------ | ----- | ------- | --- | ------ | ------------------------------- |
| —   | —       | —    | —     | —     | —     | —        | —           | —      | —     | —       | —   | —      | No interior visuals registered. |

### Field guide

| Field         | Meaning                                                                |
| ------------- | ---------------------------------------------------------------------- |
| `ID`          | Stable planning ID, for example `ch08-map-01`. Never reuse it.         |
| `Display`     | Printed number, for example `Map 5`, `Figure 2`, `Image 3`.            |
| `Type`        | `map`, `figure`, `image`, `diagram`, `chart`, or `facsimile`.          |
| `Owner`       | Owning part, chapter, appendix, or named back-matter file and section. |
| `Title`       | Short display title.                                                   |
| `Claim`       | The argument the visual supports, in one sentence.                     |
| `Coverage`    | Geographic extent, period, and observation dates.                      |
| `Source keys` | Note keys or production source keys for the data or object.            |
| `Rights`      | Rights basis, license, permission status, and required credit.         |
| `Asset`       | Publication asset path, for example `images/maps/map-05.png`.          |
| `Caption`     | The approved caption text.                                             |
| `Alt`         | The approved alt text, 140 characters or fewer.                        |
| `Status`      | `planned`, `sourced`, `produced`, or `verified`.                       |
| `Blocker`     | The next unresolved production or rights issue.                        |

Use separate book-wide sequences for maps, figures, and images. Number tables within their owning
part, chapter, appendix, or named back-matter file: “Ch. 16, Table 1”, “App. B, Table 2”, “Glossary,
Table 1”.

---

## 2. Numbering and files

- **Maps, figures, images:** book-wide sequences: Map 1, Figure 1, Image 1.
- **Tables:** per owning unit: Ch. 12, Table 1; App. B, Table 2.
- **Stable IDs:** `ch08-map-01`, `ch16-figure-01`, `app-b-table-02`.
- **Files:** lowercase, two-digit sequence, hyphen: `map-05.png`, `figure-02.png`, `image-03.jpg`.
- **Folders:** editable masters in `images/source/`; publication assets in `images/maps/`,
  `images/figures/`, or `images/photos/`.
- **References:** from `front/` or `back/`, use `../images/maps/map-05.png`; from `body/NN-part/`,
  use `../../images/maps/map-05.png`.

See [`docs/visuals.md`](../docs/visuals.md#4-numbering-and-file-layout) for the full layout and
[`docs/kindle.md`](../docs/kindle.md#7-images-maps-and-charts) for the KDP limits.

---

## 3. Production status

| Status     | Meaning                                                                          | Count |
| ---------- | -------------------------------------------------------------------------------- | ----: |
| `planned`  | Registered; no source or asset yet.                                              |     0 |
| `sourced`  | Data or object identified; rights basis recorded.                                |     0 |
| `produced` | Editable master and publication asset exist.                                     |     0 |
| `verified` | Caption, alt text, source line, credit, rights, and rendered check are complete. |     0 |

Update the counts when a row changes status. The counts are a convenience, not a substitute for the
register.

---

## 4. Adding a visual

1. Apply the six-question test in
   [`docs/visuals.md`](../docs/visuals.md#2-does-the-visual-earn-its-place).
2. Add a row here with the ID, display number, owner, claim, coverage, source, rights, asset path,
   caption, alt text, status, and blocker.
3. Put the editable master in `images/source/` and the publication asset in the correct subfolder.
4. Add the HTML figure block to the manuscript with the caption, source line, credit, and alt text.
5. Test at 3.5 inches and in grayscale. Build the EPUB and PDF and inspect the rendered page.
6. Update the row to `verified` only when the caption, alt text, rights, source line, and rendered
   check are complete.
