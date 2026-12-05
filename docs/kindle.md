# Kindle and KDP Requirements

**Purpose.** Collect the Amazon Kindle Direct Publishing (KDP) rules that shape a reflowable ebook,
so the book can be designed for Kindle from the first outline rather than repaired at upload.

**Audience.** The author, editor, and production lead. This is a production reference, not a
restatement of the entire KDP manual.

**Use this when.** Planning the book's format, cover, typography, visuals, tables, notes,
accessibility, or release. For the design decisions that follow from these rules, see
[book design](book-design.md).

**Related documents.** [Book design](book-design.md) · [Sizing](sizing.md) · [Visuals](visuals.md) ·
[Data](data.md) · [Writing process](writing-process.md) · [House style](style.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Source versions.** The comprehensive source is Amazon's _Amazon Kindle Publishing Guidelines_,
version 2026.3 (cited as **KPG 2026.3**). The KDP Help pages in
[§13](#13-sources-and-recheck-policy) were compiled for this template from the project's November
2026 KDP reference. **Source snapshot:** 2026-11; this template has not rechecked the live pages
since compilation. Recheck the sources before upload and record the date in `status.md` and
[§13](#13-sources-and-recheck-policy). When the comprehensive PDF and a current KDP Help page
differ, the more specific or more recent Help page usually describes what the upload system does;
the difference is noted where it matters.

**Not legal advice.** Rights, public-domain, and royalty classifications need the author's own
review. Confirm with KDP and, where the stakes warrant, counsel.

**Contents.** [Decisions](#1-the-kindle-first-decisions) · [Format](#2-format-and-package) ·
[Cover](#3-cover) · [Navigation](#4-navigation) · [Metadata](#5-metadata-and-title-setup) ·
[HTML/CSS](#6-html-and-css) · [Images](#7-images-maps-and-charts) · [Tables](#8-tables) ·
[Notes](#9-notes-cross-references-and-links) · [Accessibility](#10-accessibility) ·
[QA](#11-quality-assurance-and-the-release-gate) · [Royalties](#12-royalties-delivery-and-rights) ·
[Sources](#13-sources-and-recheck-policy) · [Quick reference](#14-kdp-quick-reference)

---

## 1. The Kindle-first decisions

| Decision          | KDP rule or recommendation                                                                                                                         | Design response                                                                                               |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| **Format**        | Upload a reflowable EPUB 3 (EPUB 2 is also accepted). KDP converts it to Kindle delivery formats. MOBI is no longer accepted for reflowable books. | Build EPUB 3 with Pandoc. Upload the EPUB, not the PDF, MOBI, or KPF.                                         |
| **Layout**        | Reflowable for text-heavy books; fixed layout and Print Replica are fallbacks for image-heavy or exact-layout books.                               | Reflowable only. No fixed page, spread, or absolute layout.                                                   |
| **Cover**         | A marketing cover is required. KDP's manuscript guide says not to include the cover in the manuscript; KDP adds it during title setup.             | Build the KDP EPUB without a cover. Build a separate with-cover EPUB for wide distribution.                   |
| **Body text**     | Body text must use defaults: no forced font, size, line height, color, background, or justification.                                               | The EPUB stylesheet sets no body font, size, line height, color, background, or alignment.                    |
| **Images**        | JPEG/PNG; 300 PPI at display size; maps and charts with text at 80% screen width; alt text; HTML captions.                                         | A small, high-value visual program; 1,600 px wide or 2,400 px for dense labels; no text baked into the image. |
| **Tables**        | HTML tables, not images; under 100 rows and 11 columns; captions and headers; test at font size 3.                                                 | A stricter house standard: usually four columns and 24 rows, split into panels before they fail.              |
| **Notes**         | Bidirectional hyperlinks; `aside` plus `epub:type="footnote"` preferred; notes at the end of a chapter or book.                                    | One combined note list per manuscript unit; test pop-ups and return links.                                    |
| **Navigation**    | A logical TOC near the front; two levels maximum; no page numbers.                                                                                 | A flat or two-level linked TOC; no page numbers.                                                              |
| **Accessibility** | Language, headings, lists, table headers, alt text, contrast, and MathML for math.                                                                 | Structure the HTML and EPUB metadata for accessibility from the first build.                                  |
| **Validation**    | Kindle Previewer 4 compiles the EPUB and flags errors and warnings.                                                                                | EPUBCheck is necessary but not sufficient; run a Kindle Previewer or KDP Online Previewer pass.               |
| **AI disclosure** | Disclose AI-generated text, images, and translations. AI-assisted work does not require disclosure.                                                | Classify each asset and the manuscript; record the decision.                                                  |
| **Rights**        | Public-domain works may be limited to the 35% royalty option and are not eligible for KDP Select.                                                  | Choose the publishing-rights selection deliberately; do not contradict the book's license.                    |

---

## 2. Format and Package

### 2.1 What to upload

KDP accepts EPUB, DOCX, KPF, HTML, RTF, TXT, and PDF for ebook manuscripts, but recommends EPUB for
books produced with third-party tools. EPUB files must meet the Kindle Publishing Guidelines. Amazon
accepts EPUB 2.0 and EPUB 3.0 files that meet the guidelines.

- **EPUB is the source.** This project builds EPUB 3 with Pandoc.
- **Do not upload the PDF proof as the ebook manuscript.** A PDF interior may become a Print Replica
  or convert poorly. It will not reflow, support the reader's type settings, or be accessible in the
  same way.
- **Do not produce KFX by hand.** KDP converts the uploaded EPUB. Whether the converted book
  supports Enhanced Typesetting is shown in Kindle Previewer under **View → Book Information**.

### 2.2 Reflowable, fixed layout, or Print Replica

KDP's format comparison is clear:

- **Reflowable** is for text-heavy titles. It supports all Kindle devices and apps, adjustable
  orientation and font settings, dictionary lookup, highlighting, word search, X-Ray, screen
  readers, refreshable braille, and Enhanced Typesetting.
- **Fixed layout** is for image-heavy books with little text. It gives up text selection, dictionary
  lookup, user font settings, and screen-reader support.
- **Print Replica** preserves an exact print layout but is not compatible with Kindle e-readers and
  lacks text resizing and screen-reader support.

A narrative or general non-fiction book with notes, tables, and quotations is a reflowable book.
Maps and charts should be designed to work inside a reflowable column, not used as an excuse to
switch to fixed layout.

### 2.3 Package limits

| Limit                      | KDP rule                                                               | Design response                                                                                                                                                    |
| -------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **EPUB file size**         | 650 MB maximum.                                                        | Far below the practical limit; file size matters for delivery fees and download time.                                                                              |
| **Manuscript page count**  | 8,000 pages or fewer.                                                  | Measure the text-page count and reconcile it with the outline budget. Use [sizing](sizing.md) for the planning allowance and the PDF proof for the measured count. |
| **HTML files in the EPUB** | Fewer than 300.                                                        | One file per manuscript unit plus title page and navigation; keep the unit count well below the limit.                                                             |
| **Size of one HTML file**  | Less than 30 MB.                                                       | Far below.                                                                                                                                                         |
| **Marketing cover image**  | 50 MB maximum in the upload criteria; 5 MB or fewer in the guidelines. | Use a 1,600 × 2,560 px JPEG; keep the master at high quality and use an 80% derivative for proofs.                                                                 |
| **Cover in the EPUB**      | Not required for KDP; KDP adds the marketing cover.                    | Omit the cover from the KDP EPUB. Use a separate with-cover edition for wide distribution.                                                                         |

The 650 MB ceiling is not the practical limit for an illustrated book. Delivery fees, the
file-size-based minimum list price, and download time impose a much lower working budget. See
[§12](#12-royalties-delivery-and-rights).

### 2.4 Validation

- **`epubcheck`** validates the EPUB package against the EPUB specification. It does not emulate
  Kindle conversion or test Kindle-specific layout, Enhanced Typesetting, pop-up notes, or the
  cover's on-device appearance.
- **Kindle Previewer 4** is KDP's own gate. It compiles the EPUB and checks for common errors. KDP
  states that errors or warnings can prevent a title from becoming available.
- **KDP Online Previewer** is the browser fallback when the desktop Previewer is unavailable (for
  example, on Linux).
- A successful EPUBCheck is necessary, not sufficient. Run both the package validation and a
  Kindle-specific visual pass.

---

## 3. Cover

### 3.1 Two cover jobs

- **Marketing cover.** Uploaded separately; appears on the Amazon detail page. Required.
- **Internal content cover.** The image inside the book. The Kindle Publishing Guidelines'
  internal-cover section says it does not apply to KDP ebooks. KDP's manuscript guide states
  plainly: do not include the cover image in the manuscript; KDP adds the marketing cover during
  title setup.

For a KDP-only EPUB, omit the cover. Do not add an HTML cover page on top of a cover image; KDP
warns that this can duplicate the cover or fail conversion.

Wide distribution is different. Apple Books, Kobo, Google Play, and direct EPUB readers expect the
cover inside the file. Build a separate with-cover EPUB for those channels.

Do not paste the cover into a chapter or another front-matter page. KDP's quality guide treats a
cover image inserted into the manuscript as a cover issue.

### 3.2 Marketing cover specifications

| Specification          | KDP requirement or recommendation                                                                                                                                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Formats**            | JPEG, PNG, GIF (non-animated), or TIFF. JPEG preferred. SVG is not supported.                                                                                                                                                     |
| **Ideal dimensions**   | 2,560 px height × 1,600 px width.                                                                                                                                                                                                 |
| **Minimum dimensions** | At least 1,000 px height and 625 px width; at least 500 px on the longest side for website display.                                                                                                                               |
| **Maximum dimensions** | 10,000 px or fewer on each side.                                                                                                                                                                                                  |
| **Aspect ratio**       | Ideal height/width ratio of at least 1.6:1.                                                                                                                                                                                       |
| **Resolution**         | 300 PPI recommended; 72 dpi is the minimum in one criteria table. Treat 300 PPI as the quality target.                                                                                                                            |
| **File size**          | 50 MB maximum in the upload criteria; 5 MB or fewer in the guidelines. KDP asks for minimal compression.                                                                                                                          |
| **Color**              | RGB. CMYK is not supported; KDP converts CMYK to RGB.                                                                                                                                                                             |
| **Alignment**          | Centered vertically and horizontally; proportional to the source within ±15%.                                                                                                                                                     |
| **Content**            | Title and author/contributor; no spine, bar code, back cover, or inside flap; no pricing or temporary promotions; no typos, watermarks, or placeholder text; language matches the book; text must not contradict the detail page. |

The 5 MB versus 50 MB difference is a real inconsistency between official sources. Upload a
high-quality master under the 50 MB hard limit; keep an 80% derivative for proofs, the with-cover
EPUB, and a strict 5 MB fallback.

KDP requires the publisher to hold the rights to the cover art and forbids cover images that
infringe another publisher's or artist's copyright. Keep the cover production record, the
generator's terms, and the prompt history with the project files.

### 3.3 Cover metadata in the EPUB

The KDP EPUB should contain no `cover.xhtml`, no image item with `properties="cover-image"`, and no
legacy `<meta name="cover">`. This is deliberate. EPUBCheck passes without a cover.

The optional with-cover EPUB uses Pandoc's `--epub-cover-image` flag. That writes a cover document,
declares the image in the OPF with the EPUB 3 `cover-image` property, adds the legacy
`<meta name="cover">`, and puts the cover first in the spine.

The older `<meta name="cover" content="..."/>` method is also accepted. Pandoc emits both, which is
acceptable; do not add a separate HTML cover page on top of them.

Cover alt text is not reliably propagated by every Pandoc version. For wide distribution, verify the
cover document has alt text or rely on the following title page. The KDP EPUB has no cover to
describe.

### 3.4 Cover production record

Record at least:

- Master file, dimensions, aspect ratio, resolution, color space, and file size.
- Format, JPEG quality, and whether metadata was stripped.
- Generator, prompt, date, and rights basis.
- AI-generated or AI-assisted classification.
- Build derivative settings and intended uses.
- The KDP marketing-cover upload and the with-cover edition policy.
- A SHA-256 checksum of the master.

Store the record with the asset, for example `images/cover.md`.

---

## 4. Navigation

### 4.1 What KDP requires

- A logical table of contents.
- An HTML TOC near the beginning, not at the end.
- Entries must be links.
- No page numbers.
- The TOC must not be built as an HTML table.
- Entries should be in chronological or reading order.
- Kindle devices and applications support two levels of nesting.
- The NCX must follow the book's order and must not omit or duplicate chapters.
- Guide items or landmarks for the cover (when the EPUB has one) and the TOC are optional but
  recommended.

If the TOC includes a list of maps or illustrations, each entry should link to the item.

### 4.2 Design response

- A flat TOC with one entry per manuscript unit is valid and usable.
- A preface is not included unless specifically requested. When one is requested
  (`front/00-preface.md`), it is a level-one entry at the front of the TOC and does not renumber the
  chapters; the Introduction is then `front/01-introduction.md`.
- Mandatory part introductions are level-one entries. A flat TOC with a part introduction followed
  by its chapters is valid and ordered. A two-level Part/Chapter TOC would require a different
  heading hierarchy; do not simply raise `--toc-depth`, because that adds every level-two section
  and floods the TOC. The default `--toc-depth=1` is correct for the current structure.
- Test every TOC link in Kindle Previewer. A TOC that resolves in the browser may fail in the
  converted book.
- Do not put page numbers in the TOC or the body. Inline page numbers are a critical KDP quality
  issue.

### 4.3 Index

A back-of-book index with page numbers is not a Kindle artifact. Reflowable text has no fixed pages,
and the reader cannot use a printed page number. A book has no index unless the author specifically
requests one. When an index is requested, the book has three choices:

1. **No index.** Rely on search, the linked TOC, and X-Ray. This is the default and the assumed
   choice when the outline says nothing.
2. **HTML index.** A curated back-matter page of entries linked to headings or anchors. Add one only
   when specifically requested, for reference works, textbooks, and guides. It is named back matter
   (`back/NN-index.md`), not an appendix, so it is in the manuscript manifest, linked from the TOC,
   and tested like any other internal link.
3. **Print index.** Build it from print page proofs only when a separate print edition specifically
   needs one. Do not insert page numbers into the EPUB.

Record the decision in `outline.md`; “No index” is the default. Do not generate an index
mechanically from every word; a concordance is not an index. Do not promise an index in the
description or the front matter unless it exists.

---

## 5. Metadata and Title Setup

### 5.1 EPUB metadata

A reflowable EPUB does not need a `book-type` meta element. `<dc:language>` and `<dc:title>` are
required. A complete OPF should include:

- `dc:identifier` — a UUID or other unique identifier.
- `dc:title` — the full title, including subtitle if the book uses one.
- `dc:language` — for example, `en-US`.
- `dc:creator` — the author.
- `dc:rights` — the rights statement.
- Optional: `dc:description`, `dc:subject`, `dc:publisher`, and accessibility metadata.

The title, author, and language in the file must match the values entered during KDP title setup.

### 5.2 KDP book details

| Field                      | Rule                                                                                                                                    | Check                                                          |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| **Title**                  | The actual title as it appears on the cover; no keywords, promotional language, URLs, or HTML.                                          | Matches the cover and EPUB.                                    |
| **Subtitle**               | Optional; title plus subtitle must be fewer than 200 characters; no HTML.                                                               | Split the fields in KDP if the EPUB title combines them.       |
| **Series**                 | Optional; only if the book belongs to a series.                                                                                         | Do not invent a series.                                        |
| **Description**            | May use HTML. No URLs, reviews, testimonials, pricing, availability, time-sensitive promotions, or requests for reviews.                | Describes the book's argument and scope.                       |
| **Author**                 | Primary contributor; no HTML.                                                                                                           | Matches the cover and EPUB.                                    |
| **Contributors**           | Credit editors, illustrators, translators, and others who worked on the book. All contributors to a public-domain book must be entered. | Add mapmakers, image editors, and other credited contributors. |
| **Publisher**              | Optional; must not name Amazon, Kindle, KDP, another publisher, or a website.                                                           | Omit or use the author's imprint.                              |
| **Keywords**               | Up to seven relevant phrases; no misleading or unrelated terms.                                                                         | Match the book's central subject.                              |
| **Categories**             | Must match the book's central subject.                                                                                                  | Do not use unrelated high-traffic categories.                  |
| **Language**               | Must match the book and the EPUB `dc:language`.                                                                                         | `en-US` if that is the book's language.                        |
| **ISBN**                   | Not required for ebooks; KDP assigns an ASIN. If an ISBN is entered, it must be unique to the ebook and match the file.                 | No ISBN unless the project has one.                            |
| **Accessibility features** | KDP asks during title setup; answers appear on the detail page.                                                                         | Answer after the accessibility pass.                           |
| **AI content**             | Disclose AI-generated text, images, and translations; AI-assisted work does not require disclosure.                                     | Classify each asset and the manuscript.                        |
| **Publishing rights**      | Choose copyright or public domain. Public-domain works are eligible only for the 35% royalty option and not for KDP Select.             | Choose deliberately; do not contradict the book's license.     |

### 5.3 AI disclosure

KDP defines:

- **AI-generated** content as text, images, or translations created by an AI-based tool, even if
  substantially edited afterward.
- **AI-assisted** content as content the author created and then edited, refined, checked, or
  improved with AI tools. AI-assisted content does not require disclosure.

AI-generated images include cover and interior images and artwork. The distinction should be
recorded per asset. If a map is drawn by a human with AI assistance, it is AI-assisted; if it is
generated by an image model, it is AI-generated.

### 5.4 Public-domain and CC0 status

KDP allows public-domain content but may ask for proof and may refuse content already available
through Amazon or other sites. If a free version of a public-domain title is already in the Kindle
Store, KDP may allow only a differentiated version with “(Translated)”, “(Annotated)”, or
“(Illustrated)” in the title and a short bullet summary at the start of the description.

A CC0 dedication places the book in the public-domain exception, but the author should keep proof of
authorship and the license record ready if KDP asks.

The commercial consequence is significant: KDP states that works in the public domain, or consisting
primarily of public-domain content, are eligible only for the 35% royalty option and are not
eligible for KDP Select. If the author instead selects “I own the copyright,” the book may qualify
for the 70% option, but that selection must be consistent with the license and the author's actual
rights. This is a legal and business decision, not a formatting one.

---

## 6. HTML and CSS

### 6.1 KDP's HTML and CSS rules

- KDP supports most HTML5, but not forms, frames, or JavaScript; scripts are stripped.
- Avoid nested `<p>` tags.
- File references must match the case and spelling of the source.
- Use UTF-8 and ordinary spaces. Supported spaces are the normal space, non-breaking space, and
  zero-width non-joiner.
- Layout should be single-column. Do not use the CSS `position` property for alignment.
- Avoid negative values for positioning and margins. If a negative text-indent is used, add
  compensating padding.
- Avoid fixed values in points and pixels for font-size, width, height, margin, padding, and
  text-indent; use ems or percentages.
- Body text must use the default font size and line height. It must not be forced bold, italic,
  colored, background-colored, or set in a forced font family.
- Body text must not use non-breaking spaces in place of normal spaces, and must not have imposed
  left or right margins or padding.
- Paragraphs may use a text-indent of no more than 4 ems or a margin, but not double spacing.
- Left and right margins on special blocks should be percentages, not ems, so they do not grow too
  wide at large font sizes.
- Headings should specify their alignment because reflowable text is justified by default. Avoid
  forced right or center alignment of body text.
- Page breaks after chapters and sections are supported. `page-break-inside: avoid` and
  `break-inside: avoid` are supported for keeping images with captions and headings with paragraphs.

### 6.2 A compliant body rule

```css
body {
  margin: 0;
  padding: 0;
}
```

Set no font family, font size, line height, text alignment, color, or background on `body`. Let the
Kindle's type and theme settings win.

### 6.3 A compliant figure rule

```css
figure {
  margin: 1.2em 0;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}

figure img {
  display: block;
  width: 100%;
  height: auto;
  margin: 0 auto;
}

figcaption {
  margin-top: 0.5em;
  font-size: 0.85em;
  text-align: left;
  text-indent: 0;
}
```

### 6.4 CSS audit

- Body line height and alignment: left to the reader, not forced.
- Blockquote and list margins: percentages, not ems.
- Table and note text: test at font size 3; 0.8em may be too small. Consider 0.85–0.9em if the
  content still fits.
- Figure images: `width: 100%; height: auto`; one dimension only.
- Links: `color: inherit; text-decoration: underline`; long URLs wrap.
- No JavaScript, forms, frames, or `position:` rules.
- Table borders: `currentColor` or a neutral gray; check dark mode.
- Embedded fonts: avoid unless the publisher holds the license and follows KDP's embedded-font
  rules.

KDP normalizes some body styles at upload, but relying on that normalization is not a substitute for
clean CSS. The remaining checks are visual: table and note text at font size 3, long URLs in the
notes, and border colors in dark mode.

### 6.5 Code, recipes, and checklists

- **Code blocks** must wrap, not scroll. A Kindle reader cannot pan horizontally, and a fixed-width
  block that overflows the screen is a cut-off issue. Use `white-space: pre-wrap` and
  `overflow-wrap: break-word`; never `white-space: nowrap` or a fixed pixel width. The EPUB sheet
  sets a monospace family for `pre` and `code` only; body typography remains reader-controlled.
- **Keep code lines short.** A line that wraps is harder to read than two short lines. Break at a
  natural point and indent the continuation. Do not put two commands on one line to save space.
- **Recipe blocks** are headings, an ingredient list, and a numbered method. Yield, time, equipment,
  oven temperature, internal temperature, and allergens belong in text, not in a table. A recipe
  table is hard to follow on a small screen and easy to cut off.
- **Checklists** are ordinary lists. One action per item, verb first, no nested tables. A checklist
  that requires horizontal panning has failed.
- **Screenshots of code or recipes** are not substitutes for text. They cannot reflow, cannot be
  searched, and cannot be read by assistive technology. Use text.
- **Test at font size 3.** Check that the longest line, the longest ingredient, and the longest
  checklist item wrap without hiding content.

---

## 7. Images, Maps, and Charts

### 7.1 KDP's image rules

| Rule                        | Detail                                                                                                                                                                                                                                |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Formats**                 | JPEG and PNG are supported. TIFF, multi-frame GIFs, and images with transparency are not. Transparent backgrounds are converted to white; flatten every image onto white and remove the alpha channel.                                |
| **Color**                   | Use RGB. The current KDP image page recommends sRGB and says CMYK is converted to sRGB. The guidelines contain a contradictory sentence that Kindle does not support sRGB; use sRGB as the practical target and verify in Previewer.  |
| **Resolution**              | 300 PPI at the intended display size. A full-page image after margins, running heads, page numbers, and captions is treated as 4 × 6 inches, or 1,200 × 1,800 px. At 80% width the minimum is 960 × 1,440 px; at 60%, 720 × 1,080 px. |
| **Display width**           | Pictorial images should occupy at least 60% of the screen width; images with text, charts, or maps should occupy at least 80%. Important images should not be laid out below 40%.                                                     |
| **High-resolution devices** | KDP recommends images display clearly at 2× magnification; a full-width image should be captured at 3,200 px wide.                                                                                                                    |
| **Minimum photographs**     | Photographs below 300 × 400 px may be scaled and blurred. Images below 72 PPI can fail conversion.                                                                                                                                    |
| **Line art and text**       | Use PNG for charts, maps, diagrams, and line art. Text in an image should have a lowercase “a” at least 6 px high.                                                                                                                    |
| **Text as image**           | Do not render paragraphs or captions as images. Prefer HTML. Captions and table text should be HTML.                                                                                                                                  |
| **Captions**                | Put captions below the image, in HTML, using a separate block or `<figcaption>`. Do not raster the caption.                                                                                                                           |
| **Alt text**                | Every meaningful image needs an `alt` attribute; keep it to 140 characters or fewer; decorative images use `alt=""` or `role="presentation"`.                                                                                         |
| **Aspect ratio**            | Set either width or height to a percentage, not both, and set the other to `auto`.                                                                                                                                                    |
| **SVG**                     | SVG has minimal support. `viewBox` is mandatory; SVG `<text>` is not supported; `preserveAspectRatio="slice"` is not supported; books with more than 25 SVG images are not supported in Enhanced Typesetting.                         |
| **Accessibility**           | Text inside images cannot be read by screen readers or braille displays. Use real text where possible; describe complex images in the surrounding prose.                                                                              |

### 7.2 Production specifications

These house targets are above KDP's floor so labels survive zoom and grayscale.

| Visual type                    | Format                        | Target size                                                 | Notes                                                                                                                                                                                                                               |
| ------------------------------ | ----------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Maps**                       | PNG, sRGB, flattened on white | 1,600 × 2,400 px minimum; 2,400 × 3,600 px for dense labels | At 100% width this is above the 300 PPI minimum on the 4 × 6 canonical page. Labels should remain legible on a phone. Use patterns and labels, not color alone, so the map survives grayscale. Target 150–300 KB as an indexed PNG. |
| **Charts and figures**         | PNG, sRGB                     | 1,600 × 2,400 px; 2,400 × 3,600 px if labels are small      | Line art should be PNG, not JPEG. Keep the lowercase “a” at least 6 px high in the final image. Target 80–150 KB as an indexed PNG.                                                                                                 |
| **Photographs and facsimiles** | JPEG, sRGB                    | 1,600–3,200 px on the long edge                             | Use the highest-quality source available. Do not upscale a small image and call it high resolution. JPEG quality around 80–85; target 150–300 KB. Check rights and credit.                                                          |
| **Cover**                      | JPEG, RGB                     | 1,600 × 2,560 px                                            | Separate marketing upload; no cover in the KDP EPUB. See [§3](#3-cover).                                                                                                                                                            |

Every visual needs:

1. A figure number and caption in HTML, below the image.
2. A source line and credit.
3. Alt text of 140 characters or fewer.
4. A fuller prose description in the surrounding text when the image carries an argument that a
   short alt cannot convey.
5. A rights basis recorded in `visuals.md`.

For maps, the caption must state the date and the area covered and must distinguish boundaries,
claims, and uncertain reconstructions. For charts, state units, denominators, and base years. Put
all of that text in HTML below the image; never bake the title, caption, source line, or credit into
the PNG.

### 7.3 File size and delivery

KDP sets no separate count limit on maps and charts. The constraints are the 650 MB package, the
delivered file size, and legibility on a phone.

KDP's 70% royalty option deducts a delivery fee based on the file size KDP determines, at **US$0.15
per MB** on Amazon.com. The 35% option does not deduct delivery costs. KDP reports the “file size
after conversion” in the pricing tab, and that converted size, not the raw EPUB, is what the
delivery fee uses. KDP also recompresses images during conversion. Measure the converted book in KDP
or Kindle Previewer; do not assume the EPUB byte count is the billing size.

A practical image budget:

- A text-only 400,000-word book may compress to roughly 1–2 MB.
- A small visual program at 150–300 KB per visual adds only a few megabytes.
- A large raster program at 1 MB per visual can add tens of megabytes, changing the delivery fee and
  the minimum list price.

Produce the visuals at the resolution standard, keep each map or chart in the target range where the
labels allow it, measure the converted file, and then decide whether more compression is needed. Do
not optimize to a byte count before the visuals exist.

---

## 8. Tables

### 8.1 KDP's table rules

- Use HTML `<table>` markup, not images of tables. An image table cannot paginate, cannot be read by
  assistive technology, and cannot be navigated cell by cell.
- Keep tables below **100 rows and 11 columns** for devices of all sizes.
- Use simple tables with standard rows and columns. `thead`, `tbody`, and `tfoot` are best practice.
- Include column and row headings and a table caption.
- Avoid nested tables and merged cells where possible; Enhanced Typesetting does not support nested
  tables.
- Split a table that is too wide or too long rather than shrinking the type.
- Test every table at **font size 3**. A table with content cut off at the bottom of the screen is a
  critical quality issue.
- For books with Enhanced Typesetting, tables with more than three columns get an enhanced table
  viewer with panning, zooming, and text lookup. But books with large tables might not support
  Enhanced Typesetting at all. Check **Book Information** in Kindle Previewer.

### 8.2 House table standard

The KDP ceiling is not the design target. A 6-inch screen collapses a five-column table into roughly
0.6 inches per column. The house standard is stricter:

- **Four columns maximum, including the leading label column.** Five are allowed only for a short
  numeric matrix that passes the font-size-3 test; otherwise split into panels.
- **24 rows maximum per table block.** Split at a natural break or move the full series to a data
  appendix.
- **Twelve words maximum per cell.** Move definitions and caveats to the caption and notes.
- **No merged cells, no nested tables, no images of tables.** Use lettered panels if a matrix needs
  two levels.
- **One table, one job.** A table that tries to show election results, legal status, and chronology
  at once will fail.
- **Bold leading cell.** In Markdown, keep the house caption paragraph after the table and bold the
  first cell of each body row.
- **Caption, source line, notes.** The caption states what the table shows, the date or period, the
  unit, the universe, and the limit. The source line names the series, repository, identifier, and
  transformation. The notes carry cell-specific caveats.

### 8.3 Table accessibility in the build

Pandoc produces `<thead>` and `<th>` header cells for column headers, which is good. The template
closes the two remaining gaps with
[`tools/table-accessibility.lua`](../tools/table-accessibility.lua):

1. **Captions.** The filter moves a following `**Caption.**` paragraph into the table's caption, so
   Pandoc emits a `<caption>` element.
2. **Row headers.** The filter promotes a bold leading body cell to `<th scope="row">` for screen
   readers.

The Markdown source stays readable: the caption paragraph follows the table, and the leading cell
stays bold. The filter applies to HTML, PDF, and EPUB builds. Verify the rendered page: the caption
should appear above the table, and the leading cells should remain visually identifiable. If a
table's leading bold cell is not a row label, do not bold it; the house table standard uses the
leading cell as the row label.

### 8.4 Table actions

- Test every table at font size 3 on a phone profile and a 6-inch e-reader profile.
- Split any table that is cut off or requires horizontal panning.
- Confirm that the table-accessibility filter produced `<caption>` semantics and row headers; do not
  hand-edit the generated EPUB.
- Do not rasterize tables to solve layout problems; that trades a layout issue for an accessibility
  failure.
- Check that table text is not split across cells or cut off at the right edge.
- Check that a data appendix's source lines and notes remain attached to the right panel after any
  split.

---

## 9. Notes, Cross-References, and Links

### 9.1 KDP's note rules

- KDP strongly recommends the HTML5 `aside` element with `epub:type="footnote"` for notes.
- Regardless of the element, KDP requires **bidirectional hyperlinks**: the text links to the note
  and the note links back to the text.
- On some devices, bidirectionally linked notes appear in a pop-up.
- KDP recommends placing note text at the end of the chapter or book.
- Non-footnote internal links should not be bidirectional. Use A → B and B → C, not A ↔ B, to avoid
  unintended pop-ups.
- Cross-references to chapters, tables, figures, and charts should link to the relevant location
  when the book says “see Chapter 11” or “see Table 2”.
- External links should be present only when they directly enhance the reader experience. KDP
  recommends archiving them. Prohibited links include pornography, other commercial ebook stores,
  forms that request customer information, illegal or harmful content, and malicious links. Link
  text should be self-describing; avoid “click here” and “see more”.

### 9.2 What Pandoc emits

Pandoc emits each note as an `aside` element with `epub:type="footnote"`, an ID, and a backlink:

```html
<aside epub:type="footnote" id="fn1">
  <p><a href="#fnref1" class="footnote-back" role="doc-backlink">1</a>. …</p>
</aside>
```

The reference is an `epub:type="noteref"` link. This is close to KDP's preferred method. The notes
sit at the end of each manuscript unit, which is within KDP's “end of chapter or book”
recommendation.

### 9.3 The repeated-note problem

Pandoc expands a named note at every reference. The default build does not deduplicate notes: each
reference keeps its own note, `epub:type="noteref"` link, and return link. That is the safe KDP
choice, at the cost of repeating note text.

An optional [`tools/dedupe-notes.lua`](../tools/dedupe-notes.lua) can print each distinct note once
in each chapter and replace later references with a link to it. If enabled with
`make DEDUPE_NOTES=1 epub`, the later reference is a plain internal link without
`epub:type="noteref"`, and the note's backlink returns to the first reference only. KDP requires
bidirectional links for notes; this is a potential compliance gap for any key referenced more than
once. The filter keys on rendered note body text and resets at each level-one heading in the EPUB,
so repeats in different chapters stay separate there; the single-document HTML and print proofs
share one scope, so two different keys with identical bodies can still merge in those outputs.

Two choices:

1. **Keep the default: do not dedupe.** Pandoc prints a separate note for each reference and
   preserves a one-to-one backlink.
2. **Opt in and test.** Enable `DEDUPE_NOTES=1` only after extending the filter to add a matching
   backlink per reference and testing the pop-up behavior in Kindle Previewer. Keep note bodies
   distinct across chapters.

### 9.4 Cross-references and external links

- The book uses cross-references such as “Ch. 11, §2.2” and “App. B, Table 2”. In the EPUB, link the
  most important ones to the relevant location.
- A Lua filter can map a chapter number to the split XHTML file and a section number to the heading
  ID. It needs a stable map of chapter files and section anchors. The template does not ship an
  auto-link filter: Pandoc's split filenames and heading IDs are derived from the manuscript, and a
  naive matcher can link “Ch. 1” in a sentence to the wrong chapter or section. Add explicit anchors
  and a tested filter if the book needs automatic links; otherwise link the important references by
  hand and keep the textual form as the print fallback.
- Before release, run a link checker over the note URLs; `make linkcheck BOOK=bookNN` runs the
  configured checker over `front/`, `body/`, and `back/`. Save the report. For each failure, open
  the cited passage in an archived copy before replacing the URL; do not bulk-rewrite to an archive
  that may not contain the passage.
- Replace dead links with archived copies, or mark them “(URL inactive)” as KDP recommends. Record
  the archive URL and the access date in the note.
- Make link text more specific than a repeated “Consulted text” label where possible.
- Remove or replace links to prohibited categories.
- Keep URLs in the notes, not in the KDP product description.
- KDP can remove external links at its discretion and treats broken or incorrect links as quality
  issues. A book with hundreds of source links needs a link check as part of the release gate.

---

## 10. Accessibility

KDP's accessibility guidance asks for:

- The primary language and any language changes defined in the content.
- Well-structured headings, lists, tables, captions, and row/column headings.
- Text alternatives for meaningful images and null alt text for decorative images.
- Self-describing link titles.
- Sufficient contrast and no reliance on thin or light type.
- MathML for mathematical content.

A useful EPUB 3 accessibility metadata block includes, at minimum:

```xml
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessibilityFeature">structuralNavigation</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">A reflowable book with a linked table of contents, structured headings, HTML tables, and alt text for maps and figures.</meta>
```

Do not copy that block blindly. If a map's argument is not fully available in the alt text and
surrounding prose, `accessModeSufficient` should not claim that text alone is sufficient. The
template keeps the block in [`tools/epub-metadata.xml`](../tools/epub-metadata.xml) and injects it
into the package document with [`tools/epub_metadata.py`](../tools/epub_metadata.py); Pandoc 3.1.11
does not emit arbitrary accessibility `meta` elements itself. The script also adds the package
`xml:lang` and the DPUB ARIA roles that Pandoc omits for the TOC, note references, and notes. Update
the file before release. Run the DAISY Consortium's ACE accessibility checker on the EPUB
(`make ace BOOK=bookNN` when it is installed), as KDP recommends, and reconcile its findings with
the metadata.

KDP asks about accessibility features during title setup. Choose the answers after the accessibility
pass, not before, and make sure they match the EPUB metadata.

---

## 11. Quality Assurance and the Release Gate

### 11.1 KDP's quality categories

KDP's content-quality guide divides problems into **critical**, **destructive**, and **distracting**
issues. A critical issue can remove a book from sale until corrected; excessive destructive or
distracting issues can produce a quality warning or removal.

The critical issues most relevant to a text-heavy book are:

- Body text rendered throughout as bold, italicized, underlined, or hyperlinked, rather than
  selectively emphasized.
- Body text with more than a quarter-screen of extra margin or padding.
- Body text not in the default color, or forced white text or black background that becomes
  unreadable in another theme.
- In-line page numbering.
- A table with content cut off at font size 3.
- A missing image section that the description or contents promise.
- A repeated chapter or duplicated text.
- An unlinked footnote, a broken internal link, a broken external link, a missing NCX, or a TOC out
  of order.
- A missing, blurry, oversized, or wrongly inserted cover.
- Metadata that does not match the file.
- Unsupported characters.
- Missing content or wrong content.

The release gate is not the place to discover that a promised visual was never produced or that a
table does not fit.

### 11.2 Release checklist

| Check                      | Tool or evidence                                                       | Pass condition                                                                                                                                 |
| -------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| **Structural checker**     | `make check BOOK=bookNN`                                               | Passes, or every remaining finding is a declared blocker.                                                                                      |
| **Data parity**            | `make check-data BOOK=bookNN`                                          | Passes, or every remaining finding is a declared blocker.                                                                                      |
| **Unit tests**             | `make test`                                                            | Passes.                                                                                                                                        |
| **EPUB build**             | `make epub BOOK=bookNN`                                                | Produces the KDP EPUB without a cover.                                                                                                         |
| **With-cover EPUB**        | `make epub-with-cover BOOK=bookNN`                                     | Produces the wide-distribution edition when a cover exists.                                                                                    |
| **EPUBCheck**              | `make epubcheck BOOK=bookNN` / `make epubcheck-with-cover BOOK=bookNN` | 0 fatals, 0 errors, 0 warnings, or every remaining finding is declared.                                                                        |
| **Accessibility metadata** | `tools/epub-metadata.xml` and the package document                     | `schema:accessMode`, `accessModeSufficient`, `accessibilityFeature`, `accessibilityHazard`, and the summary match the book and the ACE report. |
| **Kindle conversion**      | Kindle Previewer 4 or KDP Online Previewer                             | Converts without errors; Enhanced Typesetting status checked.                                                                                  |
| **Cover**                  | KDP cover criteria and Previewer                                       | Dimensions, ratio, resolution, color, file size, content, and one-cover behavior.                                                              |
| **TOC links**              | Previewer, Go To menu                                                  | Every entry resolves and is in order.                                                                                                          |
| **NCX/landmarks**          | EPUBCheck and Previewer                                                | Present and correct.                                                                                                                           |
| **Notes**                  | Previewer pop-ups and return links                                     | Every note opens; every return link lands on the right reference; repeated notes work.                                                         |
| **Images**                 | Previewer, font size 3, device profiles                                | Every promised image exists, is legible, has alt text, and is not cropped.                                                                     |
| **Tables**                 | Previewer, font size 3, phone and e-reader                             | Every table fits or is split; headers and captions are present.                                                                                |
| **Background themes**      | White, black, mint, sepia                                              | Text, borders, and links remain readable.                                                                                                      |
| **Font settings**          | Change size and typeface                                               | Body reflows; no forced font, size, or line height.                                                                                            |
| **External links**         | Link checker and archive                                               | No broken or prohibited links.                                                                                                                 |
| **Budget**                 | `make budget-check BOOK=bookNN` and the measured PDF                   | Body words and text pages reconcile with the outline; images and notes are accounted for separately.                                           |
| **Accessibility**          | ACE checker                                                            | Findings reconciled with the EPUB metadata and KDP answers.                                                                                    |
| **Metadata**               | KDP title setup                                                        | Title, subtitle, author, language, description, keywords, categories, and rights match the file.                                               |
| **KDP sources**            | The book's `status.md` and this document                               | The source snapshot is recorded and still labeled un-rechecked; recheck the KDP Help pages and guidelines before upload.                       |
| **AI disclosure**          | KDP title setup                                                        | Every AI-generated asset and text is disclosed; AI-assisted work is classified.                                                                |
| **Rights**                 | KDP publishing rights                                                  | The selection matches the license and the author's actual rights.                                                                              |
| **Missing content**        | Outline, `visuals.md`, `data/`, manuscript                             | No promised visual, table, appendix, or section is absent.                                                                                     |
| **Typos and characters**   | Spell check, manual proof, Previewer                                   | No unresolved typos or unsupported characters.                                                                                                 |

### 11.3 What EPUBCheck does not prove

EPUBCheck passing is necessary, not sufficient. It does not prove that:

- Kindle Previewer will accept the conversion.
- Tables fit at font size 3.
- Notes pop up and return correctly.
- Images are legible or in the right place.
- The cover looks right on a device.
- Internal and external links resolve.
- The book meets KDP's content-quality standards.

The release gate requires both the structural and EPUB checks and the Kindle-specific visual and
behavioral checks.

---

## 12. Royalties, Delivery, and Rights

This section is context for design decisions, not a royalty quote or legal advice. KDP can change
its terms; verify before pricing.

### 12.1 The two royalty options

KDP offers a 35% royalty option and a 70% royalty option. The 70% option is available only for list
prices in a defined band (US$2.99–US$12.99 on Amazon.com as of the 2026 sources). The 70% royalty is
70% of the list price after VAT and delivery costs are subtracted:
`0.70 × (list price − VAT − delivery)`. The 35% royalty is 35% of the list price after VAT, with no
delivery-cost deduction.

Delivery costs on Amazon.com are **US$0.15 per MB** of the file size KDP determines, rounded up to
the nearest kilobyte, with a US$0.01 minimum. The 70% option is available only in certain
territories; sales outside those territories earn 35%.

The 35% option also has a file-size-based minimum list price on Amazon.com: under 3 MB, $0.99; 3 MB
to under 10 MB, $1.99; 10 MB or more, $2.99. The 70% option's minimum is $2.99 regardless of size.
These tiers matter for an illustrated book.

### 12.2 The public-domain problem

KDP states that books consisting primarily of public-domain content are eligible only for the 35%
royalty option. KDP Select requires exclusive rights and states that public-domain content is not
eligible. A CC0 dedication means others may copy and distribute the book, which is incompatible with
the exclusivity KDP Select requires.

The likely outcome for a CC0 book:

- 35% royalty only, if KDP treats it as public domain.
- No KDP Select enrollment, and therefore no Kindle Unlimited inclusion through KDP Select.
- No delivery-fee deduction under the 35% option.
- The 650 MB package ceiling still applies, but there is no per-MB royalty penalty.

If the author instead selects “I own the copyright” and qualifies for the 70% option, the delivery
fee applies and the image budget becomes a royalty decision. The author should not select a rights
option that contradicts the license merely to reach 70%.

### 12.3 Practical image budget

- A text-only book may compress to roughly 1–2 MB.
- A small visual program at 150–300 KB per visual adds only a few megabytes.
- A large raster program at 0.5–1 MB per visual can add tens of megabytes.
- At 35%, delivery is not deducted; the main size penalties are the minimum list price tiers and
  download time.
- At 70%, every 10 MB of delivered file size costs about US$1.50 in delivery on Amazon.com. Measure
  the converted file and model the price before choosing a royalty option.

Do not optimize the book to a byte count before the visuals exist. Produce the visuals at the
resolution standard, keep each map or chart in the target range where the labels allow it, measure
the converted file, and then decide whether more compression is needed.

### 12.4 DRM, ISBN, and print

- **DRM** is optional. KDP says royalty rates and payment structure are unchanged by the DRM choice.
  A DRM-free book lets verified purchasers download EPUB and PDF files, which is consistent with an
  open license. DRM would restrict that. This is an author decision, not a formatting requirement.
- **ISBN** is not required for a Kindle ebook; KDP assigns an ASIN. If an ISBN is entered, it must
  be unique to the ebook and match the metadata. A print edition needs its own ISBN and a separate
  wraparound cover.
- **Print** is a separate workflow. A print edition needs a trim size, a wraparound cover with spine
  and back, and a separate KDP print setup. The ebook's front cover is not a print cover.

---

## 13. Sources and Recheck Policy

All web sources in this table were compiled for the template from the project's November 2026 KDP
reference. The Kindle Publishing Guidelines PDF is version 2026.3. **Source snapshot:** 2026-11;
live pages have not been rechecked since compilation. KDP changes its rules; recheck the sources
before upload and update this line and the matching entry in the book's
[`status.md`](../book01/status.md).

| Key     | Source                                                                                                                                         | Used for                                                                                                                     |
| ------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **S1**  | Amazon, _Amazon Kindle Publishing Guidelines_, version 2026.3. [PDF](https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf). | Comprehensive rules for formats, covers, navigation, HTML/CSS, images, tables, notes, accessibility, QA, and package limits. |
| **S2**  | Amazon KDP, “Cover Image Guidelines for Kindle eBooks.” [Page](https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX).                      | Marketing and internal cover requirements; dimensions; file size; OPF methods; no duplicate HTML cover.                      |
| **S3**  | Amazon KDP, “What criteria does my eBook's cover image need to meet?” [Page](https://kdp.amazon.com/help/topic/G200645690).                    | Cover dimensions, ratio, resolution, color, and file size.                                                                   |
| **S4**  | Amazon KDP, “Image Guidelines — Reflowable.” [Page](https://kdp.amazon.com/help/topic/G75V4YX5X8GRGXWV).                                       | Image formats, sRGB, display width, alt text, captions, figure markup, no text as images.                                    |
| **S5**  | Amazon KDP, “Text Guidelines — Reflowable.” [Page](https://kdp.amazon.com/en_US/help/topic/GH4DRT75GWWAGBTU).                                  | Body defaults, paragraph formatting, margins, page breaks, fonts, page numbers, footnotes.                                   |
| **S6**  | Amazon KDP, “Navigation Guidelines.” [Page](https://kdp.amazon.com/en_US/help/topic/GY3AD8C6C6GAG42N).                                         | HTML TOC, NCX/`toc nav`, two-level nesting, guide items.                                                                     |
| **S7**  | Amazon KDP, “Metadata Guidelines for Books.” [Page](https://kdp.amazon.com/help/topic/G201097560).                                             | Title, subtitle, description, author, contributors, publisher, keywords, categories.                                         |
| **S8**  | Amazon KDP, “Content Guidelines.” [Page](https://kdp.amazon.com/en_US/help/topic/G200672390).                                                  | AI-generated versus AI-assisted disclosure; public-domain and poor-experience policies.                                      |
| **S9**  | Amazon KDP, “Publishing Public Domain Content.” [Page](https://kdp.amazon.com/help?topicId=G200743940).                                        | Public-domain proof, differentiation rules, publishing-rights selection.                                                     |
| **S10** | Amazon KDP, “KDP Select Enrollment.” [Page](https://kdp.amazon.com/en_US/help/topic/GD9PMU58BV24QFZ7).                                         | Exclusivity requirement; public-domain ineligibility.                                                                        |
| **S11** | Amazon KDP, “Digital Book Pricing Page.” [Page](https://kdp.amazon.com/en_US/help/topic/G200634500).                                           | 35%/70% royalty formulas; delivery costs; public-domain 35% limitation.                                                      |
| **S12** | Amazon KDP, “eBook List Price Requirements.” [Page](https://kdp.amazon.com/help/topic/G200634560).                                             | 70% price band; 35% minimum list price by file size.                                                                         |
| **S13** | Amazon KDP, “eBook Royalties.” [Page](https://kdp.amazon.com/help/topic/G200644210).                                                           | Royalty mechanics; public-domain 35% limitation.                                                                             |
| **S14** | Amazon KDP, “Kindle Previewer.” [Page](https://kdp.amazon.com/help/topic/G202131170).                                                          | Previewer 4, supported platforms, EPUB support, Enhanced Typesetting check.                                                  |
| **S15** | Amazon KDP, “Accessibility for eBooks.” [Page](https://kdp.amazon.com/help/topic/GBPE3QVZ2J3HLQ4B).                                            | Accessibility best practices for images, language, headings, tables, color; ACE recommendation.                              |
| **S16** | Amazon KDP, “Guide to Kindle Content Quality.” [Page](https://kdp.amazon.com/en_US/help/topic/G200952510).                                     | Critical, destructive, and distracting issues; tables, images, links, notes, formatting, metadata.                           |
| **S17** | Amazon KDP, “What file formats are supported for eBook manuscripts?” [Page](https://kdp.amazon.com/en_US/help/topic/G200634390).               | EPUB, DOCX, KPF, and MOBI status.                                                                                            |
| **S18** | Amazon KDP, “MOBI Support for eBooks Frequently Asked Questions.” [Page](https://kdp.amazon.com/help/topic/GULSQMHU5MNH4EZM).                  | EPUB 2/3 acceptance; end of MOBI support.                                                                                    |
| **S19** | Amazon KDP, “Digital Rights Management.” [Page](https://kdp.amazon.com/en_US/help/topic/GDDXGH9VR22ACM8U).                                     | Optional DRM; DRM-free downloads; royalties unchanged.                                                                       |
| **S20** | Amazon KDP, “Get an ISBN.” [Page](https://kdp.amazon.com/help/topic/GTJ8LBXL6Z4WV5QX).                                                         | No ISBN required for ebooks; ASIN.                                                                                           |
| **S21** | Amazon KDP, “Upload and Preview Book Content.” [Page](https://kdp.amazon.com/help/topic/G200641240).                                           | KDP Online Previewer and upload workflow.                                                                                    |
| **S22** | Amazon KDP, “Attributes and Tags Supported by Enhanced Typesetting.” [Page](https://kdp.amazon.com/en_US/help/topic/GB5GDY7WAJDN9GFK).         | Supported CSS/HTML values for Enhanced Typesetting.                                                                          |
| **S23** | Amazon KDP, “Advanced Macintosh Techniques.” [Page](https://kdp.amazon.com/help/topic/A1NXD7HGI9Q8K3).                                         | 650 MB and 8,000-page outer limits.                                                                                          |
| **S24** | Amazon KDP, “eBook Manuscript Formatting Guide.” [Page](https://kdp.amazon.com/help/topic/G200645680).                                         | Cover image: do not include it in the manuscript; KDP adds the marketing cover.                                              |

**Note on conflicts.** The official sources disagree in places:

- The guidelines recommend a 5 MB marketing cover, while the cover upload criteria allow 50 MB.
- The guidelines contain a sentence saying Kindle does not support sRGB, while the current image
  page recommends sRGB and describes automatic CMYK conversion.
- The guidelines say the internal-cover guidance does not apply to KDP ebooks, while the KDP cover
  help page repeats the generic internal-cover requirement; the manuscript guide separately says not
  to put the cover in the manuscript.
- The cover criteria list 72 dpi in one table and 300 PPI in another; treat 300 PPI as the quality
  target and 72 dpi as the floor.

In each case, follow the stricter or more current operational rule and verify in Kindle Previewer.
When KDP's upload system and this summary disagree, the upload system controls.

---

## 14. KDP Quick Reference

| Topic                         | Rule                                                                                                                                                                        |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Upload format**             | EPUB 2 or 3; EPUB recommended for third-party tools.                                                                                                                        |
| **Layout**                    | Reflowable for text-heavy books; fixed layout and Print Replica are fallbacks.                                                                                              |
| **Package size**              | 650 MB; 8,000 pages; fewer than 300 HTML files; each under 30 MB.                                                                                                           |
| **Cover**                     | 1,600 × 2,560 ideal; 1.6:1; 300 PPI; RGB; JPEG; ≤5 MB preferred; separate marketing upload; omit from the KDP manuscript.                                                   |
| **Metadata**                  | `dc:title` and `dc:language` required; title, author, and language must match KDP setup.                                                                                    |
| **Navigation**                | HTML TOC near the front; NCX or `toc nav`; two levels maximum; no page numbers.                                                                                             |
| **Body text**                 | Defaults only; no forced font, size, line height, color, background, or justification.                                                                                      |
| **Images**                    | JPEG/PNG; RGB/sRGB; 300 PPI; 1,200 × 1,800 full page; 80% width for text-bearing images; alt text.                                                                          |
| **Tables**                    | HTML, not images; under 100 rows and 11 columns; captions and headers; test at font size 3.                                                                                 |
| **Code, recipes, checklists** | Text, not screenshots; `pre-wrap`; no horizontal scrolling; one action or step per line.                                                                                    |
| **Index**                     | No index by default; add a linked HTML index only when specifically requested. No page-number index in a reflowable book; a print-only index belongs to a separate edition. |
| **Notes**                     | `aside` plus `epub:type="footnote"`; bidirectional links; one note per reference by default; end of chapter or book.                                                        |
| **Accessibility**             | Language, headings, lists, table headers, alt text, contrast, ACE check, and EPUB accessibility metadata.                                                                   |
| **Validation**                | Kindle Previewer 4; EPUBCheck is necessary but not sufficient.                                                                                                              |
| **AI**                        | Disclose AI-generated text, images, and translations; AI-assisted does not require disclosure.                                                                              |
| **Public domain**             | May require proof; 35% only; not KDP Select eligible; differentiation rules if a free store version exists.                                                                 |
| **Royalty**                   | 35% or 70%; 70% band US$2.99–US$12.99; US$0.15/MB delivery fee on the 70% option.                                                                                           |
| **ISBN**                      | Not required for ebooks; ASIN assigned.                                                                                                                                     |
