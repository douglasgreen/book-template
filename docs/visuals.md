# Visuals

**Purpose.** Define the visual program: how to decide whether a visual earns its place, how to
number and name it, where assets live, how to produce and caption them, and how to record rights and
verification.

**Audience.** The author, visual editor, cartographer, chart maker, and anyone integrating a visual
into a part, chapter, appendix, or named back-matter file.

**Use this when.** A chapter needs a map, figure, image, diagram, or chart; a visual is promised in
the outline; or a visual is being checked for release.

**Related documents.** [Book design](book-design.md) · [Data](data.md) · [Evidence](evidence.md) ·
[Kindle requirements](kindle.md) · [Writing process](writing-process.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Contents.** [Principles](#1-principles) · [Decision test](#2-does-the-visual-earn-its-place) ·
[Register](#3-the-visual-register) · [Numbering and files](#4-numbering-and-file-layout) ·
[Design standards](#5-visual-design-standards) · [Production](#6-production-pipeline) ·
[Captions and alt](#7-captions-source-lines-and-alt-text) · [Rights](#8-rights-and-provenance) ·
[QA](#9-quality-assurance) · [Checklist](#10-visual-checklist)

---

## 1. Principles

1. **A visual is an argument, not decoration.** It should make a spatial, tonal, comparative, or
   sequential point that prose cannot make as clearly.
2. **Fewer, stronger visuals.** A small program of legible, high-contrast visuals is better than a
   large program of tiny, gray, unreadable ones.
3. **Design for the smallest screen first.** Most readers will see the visual on a phone or a 6–7
   inch e-reader, in grayscale, at a width of roughly 3.5–4.2 inches.
4. **Text is HTML.** Captions, source lines, credits, and alt text belong in the manuscript, not
   baked into the image.
5. **Rights are per object.** Public domain is not a global clearance. A public-domain base map with
   a copyrighted inset is not clear.
6. **The register is the promise.** No visual enters a part, chapter, appendix, or named back-matter
   file without a register row. A catalog of absent visuals is a release blocker, not a plan.

---

## 2. Does the visual earn its place?

Apply the six-question test. A visual stays drawn only if all six answers are yes.

1. **Spatial or tonal.** Does the argument depend on relative position, route, distance, layering,
   or tonal contrast? A list of legal categories does not.
2. **Single panel.** Can it be understood in one frame, or in two vertically stacked panels that
   each stand alone? Side-by-side panels fail on a small screen.
3. **Label cap.** Can it carry eight to twelve labels at 44–56 pixels in a 1,600-pixel-wide image?
   If it needs more, the detail moves to the caption or a table.
4. **Gray-safe.** Does it still work in four tones — white, 15% gray, 40% gray, black — plus
   hatching? If two categories need color to differ, it converts.
5. **Cropped.** Does it show the theater of the argument, not “all of North America” for a local
   story? Empty ocean and irrelevant interior shrink the evidence.
6. **Rights-clean.** Is the base data public domain or licensed, and does a reproduced object have a
   rights basis and a credit? If not, it converts or waits.

If any answer is no, the default is a table, a primary-source exhibit, a close reading, or prose.

### Conversion forms

| Form                       | Use                                                                          | Shape                                                                                          |
| -------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| **Comparison table**       | Legal status, alliances, regional differences, program placement             | 3–4 columns; 3–12 rows; a caption that states the comparison                                   |
| **Chronology table**       | Secession, regime change, statutes, disfranchisement                         | Date-led; 4 columns; 6–14 rows                                                                 |
| **Benchmark table**        | Debt, revenue, turnout, industry, media                                      | Year-led; 3–4 columns; 4–6 benchmark years; units in the header                                |
| **Primary-source exhibit** | Catalog page, radio schedule, legal form, forecast graphic                   | A bordered box with a short introduction and a 2–4 column transcription table or numbered list |
| **Close reading**          | A document, object, image, or place whose meaning is in the details          | 150–250 words of prose with a citation note                                                    |
| **Prose**                  | A single comparison, a simple sequence, or a point that a sentence can carry | No visual                                                                                      |

A conversion is successful only if the chapter's argument survives. If you cannot say where the old
argument lives after the conversion, keep the visual or move the argument into prose.

---

## 3. The visual register

The book-specific register is each book's `bookNN/visuals.md`; the demonstration is
[`book01/visuals.md`](../book01/visuals.md). The outline records which chapter needs which visual;
the register records the production and rights state. The marketing cover is not an interior visual:
it is recorded in the book's `images/cover.md` (for example,
[`book01/images/cover.md`](../book01/images/cover.md)) and is excluded from the register and its
counts.

### Required fields

| Field         | Meaning                                                                            |
| ------------- | ---------------------------------------------------------------------------------- |
| `id`          | Stable planning ID, for example `ch08-map-01` or `ch16-figure-01`. Never reuse it. |
| `display`     | Printed number, for example `Map 5`, `Figure 2`, `Image 3`.                        |
| `type`        | `map`, `figure`, `image`, `diagram`, `chart`, or `facsimile`.                      |
| `owner`       | Owning part, chapter, appendix, or named back-matter file and section.             |
| `title`       | Short display title.                                                               |
| `claim`       | The argument the visual supports, in one sentence.                                 |
| `coverage`    | Geographic extent, period, and observation dates.                                  |
| `source_keys` | Note keys or production source keys for the data or object.                        |
| `rights`      | Rights basis, license, permission status, and required credit.                     |
| `asset`       | Publication asset path, for example `images/maps/map-05.png`.                      |
| `caption`     | The approved caption text.                                                         |
| `alt`         | The approved alt text, 140 characters or fewer.                                    |
| `status`      | `planned`, `sourced`, `produced`, or `verified`.                                   |
| `blocker`     | The next unresolved production or rights issue.                                    |

### Stable IDs and display numbers

- Use separate book-wide sequences for maps, figures, and images: “Map 12”, “Figure 3”, “Image 2”.
- Number tables within their owning part, chapter, appendix, or named back-matter file: “Ch. 16,
  Table 1”, “App. B, Table 2”, “Glossary, Table 1”.
- Use stable planning IDs such as `ch16-map-01` and `app-b-table-02`. They disambiguate records;
  they are not prose citations.
- Assign display numbers centrally in the outline, not independently in chapter drafts.
- Freeze released numbering. A necessary renumbering is a coordinated change to the register,
  manuscript, captions, and references.
- A shared visual has one owner and one number. Other uses are recorded in the register; they do not
  create a second visual.

### Status

| Status     | Meaning                                                                          |
| ---------- | -------------------------------------------------------------------------------- |
| `planned`  | Registered; no source or asset yet.                                              |
| `sourced`  | Data or object identified; rights basis recorded.                                |
| `produced` | Editable master and publication asset exist.                                     |
| `verified` | Caption, alt text, source line, credit, rights, and rendered check are complete. |

A visual is not `produced` because a draft image exists. It is `produced` when the publication asset
is final enough to build. It is not `verified` until a human has inspected the rendered page.

---

## 4. Numbering and file layout

### Directory layout

```text
images/
  cover.jpg
  cover.md
  source/                 # editable masters, source scans, QGIS projects, chart scripts
    map-05.qgz
    map-05.svg
    figure-01.py
  maps/
    map-05.png
  figures/
    figure-01.png
  photos/
    image-03.jpg
```

- **`images/source/`** holds editable masters and source material. It is not linked from the
  manuscript.
- **`images/maps/`**, **`images/figures/`**, and **`images/photos/`** hold publication assets. The
  manuscript links to these.
- **`images/cover.jpg`** is the marketing cover master. `images/cover.md` records its production and
  rights.
- Use lowercase file names, a two-digit sequence, and a hyphen: `map-05.png`, `figure-02.png`,
  `image-03.jpg`.
- The file name uses the display number, not the stable ID: `map-05.png` for `Map 5`.
- Keep the editable master and the publication asset paired by name: `map-05.svg` in `source/` and
  `map-05.png` in `maps/`.
- Do not put the final asset in `data/`. Data and assets have different lifecycles.
- Do not commit a raw restricted file just because it is needed to render the asset. See
  [§8](#8-rights-and-provenance).

### Manuscript reference

Use a relative path from the manuscript file. From `front/` or `back/`, the path is one level up;
from `body/NN-part/`, it is two levels up:

```markdown
<!-- front/ or back/ -->

![Alt text](../images/maps/map-05.png)

<!-- body/NN-part/ -->

![Alt text](../../images/maps/map-05.png)
```

or a Pandoc figure block / raw HTML `<figure>` with a `<figcaption>`. The build must resolve the
same path in EPUB, HTML, and PDF. Verify the rendered output; a path that works in one target may
fail in another.

---

## 5. Visual design standards

The hard KDP limits are in [Kindle §7](kindle.md#7-images-maps-and-charts). These are the house
design standards.

### All visuals

- **One claim.** If the visual needs a paragraph to explain what it shows, it is a table or a
  diagram.
- **One panel** unless two vertically stacked panels each stand alone.
- **Eight to twelve labels** maximum. Use a numbered key for more. A map with 30 labels fails at 3.5
  inches.
- **Four tones plus hatching.** White, 15% gray, 40% gray, black. Hatching for overlapping claims,
  grants, or uncertainty.
- **Line hierarchy.** Primary 4–6 px, secondary 3 px, uncertainty 2 px dotted at final size.
  Hairlines disappear on E-Ink.
- **No color-only encoding.** Use tone, pattern, line style, and labels.
- **No terrain, gradients, drop shadows, or 3D.** The argument is analytical, not pictorial.
- **Date every layer.** A boundary, route, or category is dated in the caption or a label. A visual
  without dates is a collage.
- **Distinguish evidence from inference.** Solid documented route, dashed inferred route; solid
  surveyed boundary, dashed claim; dotted uncertain. Explain the convention in the caption or
  legend.
- **No baked-in text.** Titles, captions, source lines, credits, and alt text are HTML. Map labels,
  legends, scale bars, axis labels, and data labels are part of the image.

### Maps

- **Crop to the theater.** Do not show a continent to explain a corridor.
- **Projection is an argument.** Use an equal-area projection for thematic maps; do not use Web
  Mercator for area comparisons. State the projection if scale matters.
- **Labels.** 44–56 px at 1,600 px wide; scale proportionally at 2,400 px. Lowercase “a” at least 6
  px. No rotated vertical labels if a horizontal label fits.
- **Scale bar and north arrow** only when they earn their space. A schematic flow diagram may need
  neither.
- **Historical boundaries have vintages.** Record the year and source of each boundary layer. Do not
  mix a 1850 boundary with a 2020 reference frame and call it “the map.”
- **Indigenous and community-held places.** Use nation-specific sources and review. A generic web
  map is not a boundary authority. See [§8](#8-rights-and-provenance).

### Charts

- **One claim per chart.** The slope, the gap, or the break is the argument.
- **One to three series.** More series become a table or small multiples.
- **No dual axes.** Two units on one frame invite a false comparison. Use two panels or a table.
- **Direct labeling.** Label the line at its end; use a legend only when direct labeling collides.
- **Show observations.** Do not smooth a series unless the method is stated and the raw observations
  remain visible.
- **State breaks.** A survey-house change, a definition change, or a missing year is part of the
  evidence.
- **Zero baseline for bars.** For indices, state the base year. For percentages, state the
  denominator.
- **Grayscale-safe.** Use line style, marker shape, and direct labels.

### Photographs and facsimiles

- **Tonal contrast.** A photograph works when the contrast carries the argument. A dense newspaper
  page or a legal form usually does not.
- **Legibility.** If the reader cannot read the text without pinching and zooming, use a
  transcription exhibit or a close reading.
- **Do not crop out the object's own captions** if they are part of the evidence. The book's caption
  is still HTML below the image.
- **Rights and credit.** Every photograph and facsimile needs an item-level rights basis and a
  credit.

### File specifications

| Visual type            | Format                        | Target                                                      | Notes                                                                                                             |
| ---------------------- | ----------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Maps**               | PNG, sRGB, flattened on white | 1,600 × 2,400 px minimum; 2,400 × 3,600 px for dense labels | Indexed PNG where it reduces size without harming labels. Target 150–300 KB; 400 KB hard ceiling for a dense map. |
| **Charts and figures** | PNG, sRGB                     | 1,600 × 1,000–2,400 px                                      | Indexed PNG. Target 80–150 KB.                                                                                    |
| **Photographs**        | JPEG, sRGB                    | 1,600–3,200 px on the long edge                             | Quality 80–85. Target 150–300 KB. Do not upscale a small image and call it high resolution.                       |
| **Cover**              | JPEG, RGB                     | 1,600 × 2,560 px                                            | Separate marketing upload. See [Kindle §3](kindle.md#3-cover).                                                    |

These are targets, not quotas. A simpler visual that passes the 3.5-inch test at 80–120 KB is better
than a dense visual that barely passes at 400 KB.

---

## 6. Production pipeline

```text
register row and claim
    ↓
source and rights record
    ↓
data or object acquisition (immutable, checksummed)
    ↓
normalized data or cleaned scan
    ↓
editable master (QGIS, Matplotlib, Inkscape, vector drawing)
    ↓
outlined / flattened render copy
    ↓
publication PNG or JPEG (1,600 px wide, 300 PPI, white, no alpha)
    ↓
QA: 3.5-inch, grayscale, labels, file size, caption, alt, rights
    ↓
chapter reference, register row, status record
```

### Tools

- **Maps:** QGIS for geographic maps; GDAL/OGR for conversion, clipping, and reprojection; Inkscape
  for cleanup and text-to-path.
- **Charts and diagrams:** Python and Matplotlib, R, or a vector drawing tool. Use deterministic
  plotting, not a generative image model, for data charts and historical maps.
- **SVG to PNG:** `resvg` or `rsvg-convert`; Inkscape as the text-to-path fallback.
- **Raster checks:** ImageMagick `identify`, `pngcheck`, `pngquant`, `optipng`.

### Reproducibility

- Keep the editable master, the source data, the script or project file, and the render settings.
- Record tool versions and source checksums in `images/source/` or the data record.
- Do not edit the publication PNG by hand. Fix the master or the data.
- Final PNGs and JPEGs are committed; `build/` is disposable.

---

## 7. Captions, source lines, and alt text

### Caption

The caption states:

- What the visual shows.
- The date or observation years.
- The geographic unit or coverage.
- The denominator, base year, or classification rule for a chart or thematic map.
- The limit or uncertainty the reader needs.

The caption does not repeat the title. It sits below the image in HTML.

### Source line

The source line names:

- The data series or object.
- The repository or institution.
- The identifier or locator.
- Any transformation or calculation.
- The credit, if required.

“Library of Congress” alone is not a source line. “Drawn for this volume from …” is a production
credit, not a rights statement.

### Alt text

- Every meaningful image needs an `alt` attribute; decorative images use `alt=""`.
- Keep alt text to 140 characters or fewer.
- Describe the subject and scope, not every label: “Map of the Ohio Valley, 1754–1763, showing
  campaign routes and the Proclamation Line.”
- A complex visual may need a longer description in the surrounding prose. The alt text is not the
  whole argument.
- The approved alt string lives in `visuals.md` and the manuscript. Do not invent a second version.

### Example

```html
<figure>
  <img
    src="../images/maps/map-05.png"
    alt="Map of the Ohio Valley, 1754–1763, showing campaign routes and the Proclamation Line."
  />
  <figcaption>
    <strong>Map 5. The Ohio Valley and the Proclamation Line, 1754–1763.</strong> Solid lines show
    documented campaign routes; the dashed line is the Proclamation claim, not a surveyed border.
    Source: drawn for this volume from … Credit: …
  </figcaption>
</figure>
```

The source line in the caption must point to the same source keys as the chapter notes.

---

## 8. Rights and provenance

### Rights workflow

1. **Identify the object and the digital surrogate.** A library scan of an old map is not the same
   rights object as the old map; the scan may have its own terms.
2. **Read the item-level rights statement.** A collection-level “public domain” tag is not a
   clearance for every item.
3. **Record the license, attribution string, and permission status** in `visuals.md` and, where
   needed, a production `sources.csv`.
4. **Decide whether the raw file may be committed.** If not, commit the citation, URL, checksum, and
   derived values only.
5. **Clear the visual as a whole.** A public-domain base with a copyrighted inset is not clear.
6. **Keep the permission record.** A permission email or license goes in a private `rights/` folder;
   the status and date go in the register.
7. **Credit the maker and the repository.** A public-domain object still needs a credit.

### License matrix

| License or terms               | Commercial book                          | Raw data in the repository        | What to do                                                                                  |
| ------------------------------ | ---------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------- |
| **U.S. federal public domain** | Yes                                      | Yes                               | Cite the agency; check item-level third-party content.                                      |
| **CC0**                        | Yes                                      | Yes                               | Keep the source record; credit is good practice.                                            |
| **CC BY**                      | Yes, with attribution                    | Yes, with attribution             | Record the attribution string and license URL.                                              |
| **CC BY-SA**                   | Yes, with share-alike                    | Yes, with share-alike             | Avoid for maps unless the share-alike is acceptable; isolate the licensed layer.            |
| **CC BY-NC / CC BY-NC-SA**     | No, without permission                   | No                                | Seek permission or use a public-domain alternative.                                         |
| **ODbL (OpenStreetMap)**       | Yes for a produced map, with attribution | Derivative databases must be ODbL | Use only as a modern reference; credit “© OpenStreetMap contributors” and link the license. |
| **All rights reserved**        | No                                       | No                                | Permission or a different source.                                                           |

This is a production policy, not legal advice. When a source's status is unclear, record the
ambiguity and choose a public-domain alternative. A visual that cannot be cleared does not ship.

### Community-held and Indigenous material

- A community-held object needs community authorization and review, not only a copyright clearance.
- Use nation-specific sources and tribal historic preservation offices. A generic web map is a
  finding aid, not a boundary authority.
- Do not draw a boundary the source does not support. If the evidence supports a labeled region
  rather than a line, draw a labeled region. If it supports only a table, use a table.
- Record the review in the register. Do not claim endorsement that was not given.

### AI-generated and AI-assisted visuals

- Do not use a generative image model for historical maps, routes, boundaries, labels, or data
  charts. Use deterministic cartography and plotting.
- If an AI-assisted tool is used for cleanup or layout, record it and classify it for KDP
  disclosure.
- The cover is a separate asset; record its generator, prompt, dimensions, and rights. See
  [Kindle §5.3](kindle.md#53-ai-disclosure).

---

## 9. Quality assurance

### The 3.5-inch test

View the publication asset at 3.5 inches wide, in grayscale, at the reader's default type size. Can
you understand the claim without zooming? If not, the visual fails, regardless of its pixel count.

### Checks

- **Label test:** eight to twelve labels; no collisions; no label smaller than 44 px at 1,600 px;
  lowercase “a” at least 6 px.
- **Line test:** primary lines survive; dotted uncertainty is visible; hatching is distinguishable
  from gray fill.
- **Grayscale test:** convert to grayscale; no two categories collapse into the same tone.
- **Photocopy test:** print at 100% black and white; the visual still reads.
- **Caption test:** the caption states date, unit, denominator, and limit; the image does not repeat
  the caption.
- **Alt test:** the alt text describes the subject and scope in 140 characters or fewer.
- **File test:** PNG or JPEG; sRGB; 8-bit; no alpha; 300 PPI metadata; 1,600 px wide or 2,400 px for
  dense labels; within the file-size target.
- **Render test:** the asset resolves in EPUB, HTML, and PDF; the image is not cropped; the caption
  and source line stay attached.
- **Integration test:** the chapter cites the visual by number; the number exists in `visuals.md`;
  the caption and alt text match the register. `make check BOOK=bookNN` verifies the asset path, alt
  presence and length, register presence, alt-text parity, and outline/register ID parity; the
  display number and caption remain a manual review.

### Output commands

```bash
# PNG properties
identify -format '%f %wx%h %[colorspace] %[depth] %[channels] %x x %y\n' images/maps/map-05.png
pngcheck -v images/maps/map-05.png

# File size
ls -lh images/maps/map-05.png

# SVG is well formed and free of external references
xmllint --noout images/source/map-05.svg
grep -E '<image|sodipodi:|inkscape:|<script|xlink:href' images/source/map-05.svg || true
```

`make imagecheck BOOK=bookNN` runs the ImageMagick probe over the publication folders, reports the
file size and the effective PPI at 3.5 inches, and uses `pngcheck` on PNGs when it is installed. It
is a convenience check; it does not replace the 3.5-inch and grayscale visual review.

---

## 10. Visual checklist

- [ ] The visual passes the six-question test; if not, it has been converted to a table, exhibit,
      close reading, or prose.
- [ ] The register row has an ID, display number, owner, claim, coverage, source keys, rights,
      asset, caption, alt, status, and blocker.
- [ ] The source and rights basis are recorded; restricted raw data is not committed.
- [ ] An editable master and a publication asset exist.
- [ ] The visual passes the 3.5-inch, grayscale, label, line, and photocopy tests.
- [ ] The asset is 1,600 px wide or 2,400 px for dense labels; 300 PPI; 8-bit; no alpha; within the
      size target.
- [ ] The caption, source line, credit, and alt text are in HTML, not baked into the image.
- [ ] The chapter cites the visual by number; the number exists in the register.
- [ ] The caption, alt text, and source line match the register.
- [ ] The visual resolves in EPUB, HTML, and PDF.
- [ ] The visual is produced or removed from the promise before release.
