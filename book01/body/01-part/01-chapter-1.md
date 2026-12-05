# Chapter 1. The Shape of a Chapter

> [Epigraph: a quotation that frames the chapter’s problem.]
>
> — [Speaker, work, date][^ch01-epigraph]

Open the repository and three files compete for attention. `outline.md` says what the book is
supposed to become. `status.md` says where it actually stands. The first chapter file says almost
nothing yet. The distance between the plan and the state is the work.

A writer can close the gap in one of two ways. The first is to keep everything in one document: the
outline, the status, the evidence, the style rules, and the build notes. That document grows until
no one can tell which sentence is a promise, which is a fact, and which is an instruction. The
second is to give each kind of content its own file and link the files. The outline stays a plan.
The status record stays current. The evidence stays beside the claim. The build instructions stay
out of the manuscript.

This chapter is a demonstration. It does not describe a historical event or a real writing session.
It uses the template itself as its subject so that the architecture can be seen in a short file. The
claims are about the system in this repository. The two external citations support the statements
about the build and the Kindle cover; their access dates are placeholders to replace when the
sources are checked.

The chapter proceeds in four movements. §1 separates the plan from the state. §2 explains the module
catalog and how a genre chooses from it. §3 shows how a chapter refers to evidence, a table, and a
visual without duplicating them. §4 states the debate over whether architecture constrains or
enables good prose.

## 1. The plan and the state

### 1.1 The outline is a promise

The outline is the book’s plan. It says what the book argues, which chapters exist, what each
chapter covers, which appendices support it, which tables and visuals are promised, and how long
each unit should be. It is written before the manuscript files are seeded. When the plan changes,
the outline changes first, and the affected files follow in the same pass.

An outline is not a table of contents. A table of contents lists what exists. An outline lists what
the book is supposed to become, including the parts that do not exist yet. That is why the outline
can be complete while the manuscript is empty.

### 1.2 The status record is evidence

The status record is the book’s current state. It says which stage the book is in, which files are
seeded, researched, drafted, or checked, which data tables are verified, which visuals are produced,
and which blockers remain. It is updated more often than the outline, and it is allowed to be
unflattering.

Separating the two records prevents a common failure. A single document that is both plan and status
becomes ambiguous: a chapter that is described in detail may look finished, and a chapter that is
finished may still be described as a plan. The reader cannot tell whether the document is describing
an intention or a result. Two records make the difference explicit.

Table 1 summarizes the stages and the output each one leaves behind. The table is a summary, not the
process document; the full stage rules are in `docs/writing-process.md`.

| Stage         | Saved output                                                                                            | Gate                                                          |
| ------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| **Set up**    | A configured repository with metadata, README, outline, status, and visual register.                    | The project has a title, author, genre, and plan.             |
| **Plan**      | A complete outline with part, chapter, appendix, and back-matter entries, budgets, tables, and visuals. | Every manuscript file has an entry; the budget reconciles.    |
| **Seed**      | One file per unit, each containing its outline entry and architecture.                                  | Every file exists and passes the structural check.            |
| **Research**  | A researched outline with a citation trail in each unit.                                                | Every substantive claim has a source and locator.             |
| **Draft**     | Full prose for each unit.                                                                               | The architecture is present; citations remain attached.       |
| **Data**      | A ledger, cell records, and verified tables.                                                            | Every printed cell is verified or explicitly unavailable.     |
| **Visuals**   | Publication assets and register rows.                                                                   | Every promised visual exists or is removed from the promise.  |
| **Check**     | A review record for each unit.                                                                          | Evidence, argument, references, language, and rendering pass. |
| **Integrate** | A whole-book reconciliation.                                                                            | The units, appendices, data, visuals, and status agree.       |
| **Release**   | EPUB, proofs, validated package, and metadata.                                                          | Builds and Kindle-specific checks pass.                       |

**Caption.** Table 1. The writing stages and their saved outputs.

**Source.** This repository’s `docs/writing-process.md`, stage map.

**Notes.** The stages are a summary; `docs/writing-process.md` is authoritative.

## 2. The modules

### 2.1 Core modules

A chapter is not a container for everything known about a topic. It is an argument with a shape. The
core modules give that shape a minimum: a title, an opening, a framing, a roadmap, numbered
sections, a summary, and a note list. The opening makes the problem concrete. The framing states the
scope and the limits. The roadmap tells the reader how the argument will move. The numbered sections
make the argument. The summary tells the reader what the chapter established. The notes let the
reader check the evidence.

The core is deliberately small. A chapter can be a single sustained argument without epigraphs, a
feature box, a debate, study questions, or further reading. Those modules are useful when they do
work, not because a template says every chapter must have them.

### 2.2 Optional modules and genre choices

The optional modules are a menu:

- **Epigraphs** frame the problem with voices that disagree.
- **A feature box** reads one document, object, image, place, or dataset closely.
- **Visuals and tables** carry an argument that prose cannot make as clearly.
- **A debate** states the strongest rival interpretations and what would settle them.
- **Legacies** connect the chapter to later developments or other cases.
- **Study questions** turn the chapter into a teaching text.
- **Further reading** guides a reader who wants to go deeper.
- **A closing note and bridge** give the chapter a reflective end and hand the reader to the next
  unit.

A genre document chooses which modules are required. A history chapter, for example, normally uses
epigraphs, a documented opening scene, a debate, legacies, study questions, and further reading. A
how-to chapter may replace the debate with common objections and replace further reading with a
checklist. The architecture stays; the genre explains the substitution.

The outline records the choice. A chapter file that omits a required module is incomplete even if
the prose is elegant.

## 3. The linked records

### 3.1 One note list

A chapter’s evidence lives in one combined note list at the end of the file. Citations,
explanations, qualifications, and editorial questions share the list. The list is ordered by first
reference, and each note has a descriptive key such as `[^ch01-pandoc]`, not a number.

The combined list prevents a false separation between evidence and commentary. A note can say what a
source supports and what it cannot establish in the same place. It can also carry an unresolved
question without pretending that the question is a source. When the question is resolved, the note
is revised or replaced; the permanent citation stays.

The build uses Pandoc to turn the Markdown into an EPUB, an HTML proof, and a print
proof.[^ch01-pandoc] Named notes are expanded by the build, so a key referenced more than once needs
a rendering check. The structural checker verifies that each key has one definition and at least one
reference; it does not verify that the note supports the sentence. That is a separate evidence
check.

### 3.2 Tables, visuals, and the register

A table is a view of a record. The values live in a data file, where each cell has a source key, a
locator, and a status. The manuscript table prints the verified values with a caption, a source
line, and notes. If the table changes, the data record changes first.

A visual is a promise. It has a register row with an ID, a display number, an owner, a claim, a
source, a rights basis, a caption, alt text, and a status. The chapter refers to it by number. The
register is the single place where the visual’s production state is recorded. A visual that is
described in the prose but absent from the register is a plan, not an asset.

**In Focus.** The register is also a test of scope. A book with forty promised maps and no produced
assets is not a book with forty maps; it is a book with forty promises. The register makes that
visible before release. A smaller program of legible visuals is easier to finish, easier to clear,
and easier to read on a small screen. The same logic applies to tables: a narrow table with verified
values is stronger than a wide table with cells no one has checked.

The same logic applies to the cover. The KDP edition omits it because KDP adds the marketing cover
during title setup.[^ch01-kdp]

## 4. The Debate

### 4.1 What is settled

A chapter needs an argument, evidence, and a shape. A file that collects notes without a claim is
not a chapter. A file that makes claims without a citation trail is not checked. A file that has
both but no structure is hard to read and hard to verify. These points are settled by the practice
of the template, not by a universal law of writing.

### 4.2 What is open

How much architecture a chapter needs is open. A short essay may need only a title, an opening, and
sections. A long narrative chapter may need epigraphs, a feature box, a debate, and a bridge. The
right answer depends on the genre, the audience, and the argument. The template provides a menu, not
a mandate.

A second question is whether the outline should specify every section before drafting. Too little
planning produces a chapter that wanders. Too much planning produces prose that fills slots. The
template takes a middle position: the outline specifies the argument and the section claims, and the
draft is allowed to discover the transitions.

### 4.3 The lesson

Architecture is a constraint that enables. A sonnet’s rules do not write the poem, but they make
certain kinds of attention possible. A chapter’s modules do not write the argument, but they make
the argument visible to the writer and the reader. The constraint is useful only when it is chosen
for the job, not applied as a formula.

### 4.4 The map of positions

Table 2 states the two positions in their strongest form.

| Position      | Core claim                                                        | Weakness                                                          |
| ------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| **Container** | A chapter is a place to put everything the outline lists.         | The chapter can become a survey with no argument.                 |
| **Argument**  | A chapter is a claim that selects what belongs and what does not. | The claim can become a thesis that ignores inconvenient evidence. |

**Caption.** Table 2. Two positions on the chapter as a form.

**Source.** This repository’s `docs/book-design.md` §3 and the chapter’s discussion of the two
positions.

**Notes.** The positions are analytical simplifications, not full intellectual schools.

The template adopts the second position with a qualification: the argument selects the evidence, and
the evidence is allowed to revise the argument. A chapter that never changes its claim after reading
the sources is probably not reading them closely enough.

## Legacies

The separation of plan, state, evidence, and production is not unique to books. It is the same
discipline that makes a research project reproducible, a software build inspectable, and a dataset
auditable. The book is a small case of a larger habit: keep the promise, the state, and the evidence
in records that can be compared.

## Summary

- A chapter is an argument with a shape, not a container for a topic.
- The outline is the plan; the status record is the current state.
- The core modules are a minimum; the optional modules are chosen by the genre and recorded in the
  outline.
- Evidence, explanations, and editorial questions share one combined note list.
- Tables come from data records; visuals come from a register.
- Architecture enables good prose when it is chosen for the job.

## Study Questions

1. Which of the chapter modules in this chapter does the strongest work? Which one could be removed
   without weakening the argument?
2. How would the chapter change if it were written for a how-to book instead of a general
   non-fiction book?
3. What is the difference between an outline entry and a table of contents entry?
4. Why does a citation note need a locator rather than only a source title?
5. What does the status record tell a reader that the outline cannot?
6. How would you decide whether a table should be a table or a paragraph?
7. What would count as evidence that a chapter’s architecture is too rigid?
8. Choose one claim in this chapter and describe the evidence that would change your mind about it.

## Further Reading

- **The writing process in this repository.** `docs/writing-process.md` gives the full stage rules,
  status vocabulary, and acceptance checklist.
- **The chapter architecture.** `docs/book-design.md` gives the module catalog, length guidance, and
  file conventions.
- **The evidence standard.** `docs/evidence.md` gives the citation-note format, source hierarchy,
  and quotation rules.

## Closing note and bridge

_A closing note._ A chapter is finished when its argument is visible, its evidence is traceable, and
its shape helps the reader rather than displaying itself. The modules are a means to that end.

_And a bridge._ The part conclusion gathers the chapter’s lesson and hands the reader to the back
matter. Appendix A then takes the chapter brief as its document and shows how the same architecture
looks when it is written as a reusable form.

[^ch01-epigraph]:
    Editorial check — replace this placeholder with a documented epigraph, its attribution, and a
    citation note at the researched stage.

[^ch01-pandoc]:
    Pandoc, _Pandoc User’s Guide_, version 3.1.11.1, section on EPUB output.
    [Consulted text](https://pandoc.org/MANUAL.html). Accessed November 29, 2026. Used for: §3.1,
    the statement that Pandoc converts the Markdown source into EPUB, HTML, and print outputs.
    Limitations: the exact output depends on the installed Pandoc version and the project’s flags.

[^ch01-kdp]:
    Amazon, _Amazon Kindle Publishing Guidelines_, version 2026.3, §4.2.
    [Consulted text](https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf).
    Accessed November 29, 2026. Used for: the chapter’s reference to KDP adding the marketing cover
    rather than requiring it in the manuscript. Limitations: KDP’s rules can change; recheck before
    upload.
