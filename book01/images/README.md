# Images

This directory holds the cover and the book's visual assets. The visual system is in
[`docs/visuals.md`](../../docs/visuals.md); this file is the directory guide.

## Layout

```text
images/
  cover.jpg                 # marketing cover master (not included in the template)
  cover.md                  # cover production record
  source/                   # editable masters, source scans, QGIS projects, chart scripts
  maps/                     # publication map assets: map-01.png, map-02.png, ...
  figures/                  # publication chart/figure assets: figure-01.png, ...
  photos/                   # publication photographs and facsimiles: image-01.jpg, ...
```

Create `source/`, `maps/`, `figures/`, and `photos/` when the first asset needs them. Keep the
editable master and the publication asset paired by name: `source/map-05.svg` and `maps/map-05.png`.

## Naming

- Lowercase, two-digit sequence, hyphen: `map-05.png`, `figure-02.png`, `image-03.jpg`.
- Use the display number, not the stable planning ID: `map-05.png` for Map 5.
- Do not reuse a number after a visual is retired. Assign the next number in the sequence.
- Do not put a space, uppercase letter, or version suffix in a publication file name.

## The cover

- The marketing cover master is `images/cover.jpg`; the production record is `images/cover.md`.
- The cover is not an interior visual and is not counted in `visuals.md`.
- The KDP EPUB omits the cover; KDP adds the marketing cover during title setup.
- `make epub-with-cover BOOK=book01` embeds the cover for wide distribution.
- `make html BOOK=book01` and `make pdf BOOK=book01` include a cover page when `images/cover.jpg`
  exists. The alt text comes from `metadata.yaml` (`cover-image-alt`).
- The template ships without a cover so the EPUB and proofs build on a clean checkout.

## Adding a visual

1. Apply the six-question test in
   [`docs/visuals.md`](../../docs/visuals.md#2-does-the-visual-earn-its-place).
2. Add a row to [`visuals.md`](../visuals.md) with the ID, display number, owner, claim, source,
   rights, asset path, caption, alt text, and status.
3. Put the editable master in `source/` and the publication asset in `maps/`, `figures/`, or
   `photos/`.
4. Add the HTML figure block to the part, chapter, appendix, or back-matter file with the caption,
   source line, credit, and alt text.
5. Test at 3.5 inches and in grayscale.
6. Build the EPUB and PDF and inspect the rendered page.

## Rights and alt text

- The CC0 dedication covers the book's original text, not third-party images, maps, facsimiles, or
  quotations.
- Record each asset's rights basis, credit, and permission status in `visuals.md`.
- Do not commit a restricted raw file. Record the citation, source, checksum, and derived values.
- Every meaningful image needs alt text of 140 characters or fewer. The approved string lives in
  `visuals.md` and the manuscript.
