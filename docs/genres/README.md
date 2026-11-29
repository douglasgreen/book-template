# Genre Conventions

**Purpose.** Index the genre documents in this directory and explain how to choose one, combine two, and add another.

**Audience.** The author, editor, or AI agent choosing the conventions for a book.

**Use this when.** Setting up a book, writing its outline, or deciding which chapter modules are required.

**Related documents.** [Book design](../book-design.md) · [Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) · [Data](../data.md) · [Writing process](../writing-process.md) · [AGENTS §10](../../AGENTS.md#10-adding-a-genre-document).

**Contents.** [Choosing a genre](#1-choosing-a-genre) · [Available documents](#2-available-genre-documents) · [Mixed books](#3-mixed-and-adjacent-genres) · [Adding a genre](#4-adding-a-genre-document)

---

## 1. Choosing a genre

A genre document selects the required modules from the generic chapter architecture and adds conventions for evidence, voice, terminology, numbers, and visuals. The genre is a tool for the book's argument, not a marketing category.

1. **Choose by the dominant argument.** A book about the history of economic thought may be history, economics, or philosophy. The dominant question decides: what happened, how does the mechanism work, or what is the argument?
2. **Record the choice in `outline.md`.** Name the genre document and list the modules it requires. A chapter that omits a required module is incomplete, even if the prose reads well.
3. **Read the genre document before the outline.** Its module table and evidence rules shape the chapter entries, the visual register, and the data plan.
4. **Use one dominant genre.** Add a second genre only for a defined part or chapter, and record the exception in the outline. A book that follows two genres everywhere usually follows neither.
5. **Do not edit a genre document to fit one book.** If the book needs a different convention, record the exception in `outline.md` or write a new genre document.

The default architecture is in [book design §3](../book-design.md#3-chapter-architecture). Every genre keeps the title, opening, framing, roadmap, numbered sections, summary, and notes; the differences are in the additional modules and the evidence rules.

---

## 2. Available genre documents

| Genre | Document | Use when the book argues about | Required modules beyond the default |
|---|---|---|---|
| **History** | [history.md](history.md) | What happened, why, and how we know | Epigraphs, debate, legacies, study questions, further reading |
| **Philosophy** | [philosophy.md](philosophy.md) | What is true, right, meaningful, or justified | Epigraphs, feature box, debate, implications, study questions, further reading |
| **Religion** | [religion.md](religion.md) | A tradition, text, practice, or religious claim | Epigraphs, feature box, debate, legacies, study questions, further reading |
| **Language** | [language.md](language.md) | How a language or language faculty works | Feature box, debate, implications, study questions, further reading |
| **Science** | [science.md](science.md) | How the natural world works and how we know | Feature box, visuals where data carry the argument, debate, implications, study questions, further reading |
| **Mathematics** | [math.md](math.md) | What follows from definitions and proofs | Feature box, open problems and perspectives, implications, exercises, further reading |
| **Technology** | [technology.md](technology.md) | How an artifact or system works, and with what effects | Feature box, debate, implications, study questions, further reading |
| **Computing** | [computing.md](computing.md) | How computation, software, or a system works | Feature box, debate, implications, exercises, further reading |
| **Politics** | [politics.md](politics.md) | How power, institutions, and policy work | Epigraphs, feature box, debate, implications, study questions, further reading |
| **Economics** | [economics.md](economics.md) | How resources, incentives, and markets produce outcomes | Epigraphs, feature box, debate, implications, study questions, further reading |

The required modules listed here are a summary. The genre document's module table is authoritative: it also states the genre-specific rule for each module, including the opening, the feature box, and the debate.

**History** is the worked example and the reference point for the other documents. The other documents follow its structure: commitments, required modules, evidence, narrative, terms, numbers, visuals, pitfalls, and a checklist.

---

## 3. Mixed and adjacent genres

- **History of science, technology, or economics.** Use history for the narrative architecture and the source discipline of the field for the technical claims. Record the split in `outline.md`: which chapters use which genre's requirements.
- **Philosophy of language, mind, or science.** Use philosophy for the argument architecture and cite the empirical field under its own conventions. Do not let a philosophical conclusion carry an uncited empirical premise.
- **Science and technology.** Use science when the question is about the natural world; use technology when the question is about design, use, and consequences. A chapter on a laboratory instrument may need both.
- **Computing and mathematics.** Use mathematics when the claim is a theorem; use computing when the claim is about a program, system, or practice. A proof about an algorithm belongs to mathematics; a benchmark belongs to computing.
- **Politics and economics.** Use politics when the question is about power and institutions; use economics when the question is about resource allocation and incentives. Policy evaluation often needs both, with one owning the chapter's claim.
- **Religion and history.** Use religion for the tradition's own categories and internal debates; use history for chronology and source criticism. Do not let either discipline answer the other's question by itself.
- **Language and philosophy.** Use language for the empirical analysis of a variety; use philosophy for questions about meaning, reference, and the normativity of language. Cite the linguistic data under the language conventions.

For a mixed book, state the dominant genre in `outline.md`, name the chapters that use the other genre, and list the modules that change. The Introduction should explain the method and why the book crosses genres.

---

## 4. Adding a genre document

Follow [AGENTS §10](../../AGENTS.md#10-adding-a-genre-document). In brief:

1. Copy the closest existing genre document, not necessarily `history.md`. Keep the nine-section structure and replace the genre-specific content.
2. Answer the questions every genre document must answer:
   - Which modules are required, and what does each contribute?
   - What counts as evidence, and what does each kind of source establish?
   - What voice, tense, and terminology are conventional?
   - Which numbers, notation, or formal apparatus need rules?
   - Which visuals earn their place, and what are their constraints?
   - What are the characteristic failures, and how are they fixed?
   - What does a finished unit look like, and which modules may it omit?
3. Add the document to the table in this file, to the genre list in the document map row in [AGENTS.md](../../AGENTS.md), and to the documentation table in [README.md](../../README.md).
4. Link it from [book design §10](../book-design.md#10-genre-conventions) if it expands the available list.
5. Do not edit an existing genre document to serve a different genre.
6. Run `make check` after the change; the checker covers the manuscript, not the documentation, so verify the links in the new document by hand.
