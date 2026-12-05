# Introduction: A Book Is a System

A book looks like a single object. It is not. It is a plan, a set of promises, a body of evidence, a
stack of files, a build, and a reader’s experience. When those parts are kept in one
undifferentiated document, the writer has to hold all of them at once. When they are separated into
linked records, each part can be checked on its own.

This book is a demonstration of that separation. It is not a history, a memoir, or a how-to guide to
a particular subject. It is a short working model of the system in this series: a plan in
`outline.md`, a state record in `status.md`, a visual register in `visuals.md`, a manuscript in
`front/`, `body/`, and `back/`, data records in `data/`, and a build in `Makefile` and `tools/`.

## The problem

A book project accumulates two kinds of content. Some of it changes with the book: the argument, the
chapter titles, the evidence, the data, the images, the cover, the status. Some of it does not: the
stages of writing, the citation format, the house style, the Kindle requirements, the build
commands. Mixing the two creates a document that is neither a plan nor a manual. Every new book
starts by editing instructions that should have been reusable.

The template separates the two. The invariant documents live in `docs/` and `AGENTS.md`. The
book-specific documents live in one book directory, `book01/`: `outline.md`, `status.md`,
`visuals.md`, `metadata.yaml`, and the `front/`, `body/`, `back/`, `data/`, and `images/` folders. A
new book gets a new directory and leaves the invariant system alone.

## The method

The writing process has stages: set up, plan, seed, research, draft, build the data tables, produce
the visuals, check each unit, integrate the book, and release. Each stage has a saved output and a
gate. The stages are not a rigid sequence. Data and visual production can run alongside research and
drafting, but their outputs must exist before the book is checked and released.

The method also has a rule about claims. Every sourced assertion has a named citation note with a
precise locator. The note says what the source supports and what it cannot establish. The citation
list is combined with explanatory notes and editorial questions, so the reader and the checker see
one evidence trail rather than several.

## How to read this book

Part 1 frames the demonstration and introduces Chapter 1, which describes the chapter architecture
and the linked records that support it. Appendix A shows a document appendix and a model chapter
brief. Appendix B shows a table built from a data record. The glossary defines the system’s terms as
named back matter, not as an appendix.

The demonstration is intentionally small. A real book may have up to 50 chapters in up to 12 parts.
The part directories, file prefixes, note prefixes, and appendix letters are designed to stay stable
as the book grows.

## A note on terms

This book uses **unit** for one manuscript file: a requested preface, the Introduction, a part
introduction or conclusion, a chapter, an appendix, or a named back-matter file. It uses **stage**
for a step in the writing process, **gate** for the condition that must be met before the next
stage, and **register** for the book-specific record of visuals or data.

The demonstration is current as of November 2026. A real book must record its own research cutoff
and treat later events accordingly.[^intro-scope]

[^intro-scope]:
    Editorial check — replace this demonstration scope note with the real book’s research cutoff,
    source limits, and any events excluded from the narrative.
