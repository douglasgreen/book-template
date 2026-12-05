# Genre Conventions

**Purpose.** Index the genre documents in this directory and explain how to choose one, combine two,
and add another.

**Audience.** The author, editor, or AI agent choosing the conventions for a book.

**Use this when.** Setting up a book, writing its outline, or deciding which chapter modules are
required.

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Data](../data.md) · [Writing process](../writing-process.md) ·
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Choosing a genre](#1-choosing-a-genre) ·
[Available documents](#2-available-genre-documents) · [Mixed books](#3-mixed-and-adjacent-genres) ·
[Adding a genre](#4-adding-a-genre-document)

---

## 1. Choosing a genre

A genre document selects the required modules from the generic chapter architecture and adds
conventions for evidence, voice, terminology, numbers, and visuals. The genre is a tool for the
book's argument, not a marketing category.

1. **Choose by the dominant argument.** A book about the history of economic thought may be history,
   economics, or philosophy. The dominant question decides: what happened, how does the mechanism
   work, or what is the argument?
2. **Record the choice in `outline.md`.** Name the genre document and list the modules it requires.
   A chapter that omits a required module is incomplete, even if the prose reads well.
3. **Read the genre document before the outline.** Its module table and evidence rules shape the
   chapter entries, the visual register, and the data plan.
4. **Use one dominant genre.** Add a second genre only for a defined part or chapter, and record the
   exception in the outline. A book that follows two genres everywhere usually follows neither.
5. **Do not edit a genre document to fit one book.** If the book needs a different convention,
   record the exception in `outline.md` or write a new genre document.

The default architecture is in [book design §3](../book-design.md#3-chapter-architecture). Every
genre keeps the title, opening, framing, roadmap, numbered sections, summary, and notes; the
differences are in the additional modules and the evidence rules. A practical genre may replace the
debate, study questions, and legacies with objections, an action checklist, and next steps; the
genre document and the outline record the substitution.

---

## 2. Available genre documents

A genre document selects the required modules from the generic chapter architecture and adds
conventions for evidence, voice, terminology, numbers, and visuals. The list is split into the
academic and humanities documents that the template began with, and the trade and practical
documents that answer a reader's “what should I do?” question.

### 2.1 Academic and humanities genres

| Genre            | Document                           | Use when the book argues about                                     | Required modules beyond the default                                                                                                         |
| ---------------- | ---------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| **History**      | [history.md](history.md)           | What happened, why, and how we know                                | Epigraphs, debate, legacies, study questions, further reading                                                                               |
| **Philosophy**   | [philosophy.md](philosophy.md)     | What is true, right, meaningful, or justified                      | Epigraphs, feature box, debate, implications, study questions, further reading                                                              |
| **Religion**     | [religion.md](religion.md)         | A tradition, text, practice, or religious claim                    | Epigraphs, feature box, debate, legacies, study questions, further reading                                                                  |
| **Language**     | [language.md](language.md)         | How a language or language faculty works                           | Feature box, debate, implications, study questions, further reading                                                                         |
| **Science**      | [science.md](science.md)           | How the natural world works and how we know                        | Feature box, visuals where data carry the argument, debate, implications, study questions, further reading                                  |
| **Mathematics**  | [math.md](math.md)                 | What follows from definitions and proofs                           | Feature box, open problems and perspectives, implications, exercises, answer key, further reading                                           |
| **Technology**   | [technology.md](technology.md)     | How an artifact or system works, and with what effects             | Feature box, debate, implications, study questions, further reading                                                                         |
| **Computing**    | [computing.md](computing.md)       | How computation, software, or a system works                       | Feature box, debate, implications, exercises, answer key, further reading                                                                   |
| **Politics**     | [politics.md](politics.md)         | How power, institutions, and policy work                           | Epigraphs, feature box, debate, implications, study questions, further reading                                                              |
| **Economics**    | [economics.md](economics.md)       | How resources, incentives, and markets produce outcomes            | Epigraphs, feature box, debate, implications, study questions, further reading                                                              |
| **Law**          | [law.md](law.md)                   | What legal rules are, how they apply, and what they should be      | Epigraphs, feature box, debate, implications, study questions, further reading                                                              |
| **Psychology**   | [psychology.md](psychology.md)     | How mind and behavior work, and how we know                        | Feature box, visuals where data carry the argument, debate, implications, study questions, further reading                                  |
| **Medicine**     | [medicine.md](medicine.md)         | What health, disease, and care are, and what the evidence supports | Feature box, visuals where data carry the argument, debate, implications, study questions, further reading                                  |
| **Art**          | [art.md](art.md)                   | What a work is, how it was made and seen, and what it means        | Feature box, visuals where the argument depends on the work, debate, implications, study questions, further reading                         |
| **Music**        | [music.md](music.md)               | How music is made, heard, and understood                           | Feature box, visuals, tables, or audio examples where the argument depends on sound, debate, implications, study questions, further reading |
| **Architecture** | [architecture.md](architecture.md) | How a building or place is designed, built, used, and changed      | Feature box, visuals where the argument is spatial, debate, implications, study questions, further reading                                  |
| **Literature**   | [literature.md](literature.md)     | What a literary work is, how it works, and what it means           | Feature box, debate, implications, study questions, further reading                                                                         |

### 2.2 Trade and practical genres

| Genre                            | Document                                   | Use when the book argues about                              | Required modules beyond the default                                                                                  |
| -------------------------------- | ------------------------------------------ | ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Biography and memoir**         | [biography.md](biography.md)               | What a life shows about its time, place, or institution     | Memory-and-record section, life-and-time section, what-the-life-shows, further reading                               |
| **Business and management**      | [business.md](business.md)                 | What an organization should do                              | Decision, evidence, implementation, risks and countercases, objections, action checklist                             |
| **Self-help and how-to**         | [self-help.md](self-help.md)               | What the reader should do next                              | Why-this-works, do-this, what-to-expect, when-it-does-not-work, safety and scope, action checklist                   |
| **Personal finance**             | [personal-finance.md](personal-finance.md) | How a household should allocate money under uncertainty     | The math, tradeoffs, scenarios, fees and taxes, action checklist, professional referral                              |
| **Sociology and anthropology**   | [sociology.md](sociology.md)               | How groups live, organize, and change                       | Methods and access, categories and power, what-the-case-shows, comparison, debate                                    |
| **Nature and environment**       | [nature.md](nature.md)                     | What lives where, and what is changing                      | Where-and-when, what-is-changing, how-we-know, visuals, debate when recommending                                     |
| **Education and textbooks**      | [education.md](education.md)               | What the reader will be able to do                          | Learning objectives, prerequisites, worked examples, exercises, answer key, accessibility statement                  |
| **Journalism and true crime**    | [journalism.md](journalism.md)             | What happened, who is accountable, and what remains unknown | What-is-established, what-is-alleged, what-is-unknown, accountability, right of reply, chronology, methods           |
| **Health and wellness**          | [health.md](health.md)                     | What habits improve outcomes, and at what dose and risk     | Evidence, do-this, dose, risks and contraindications, behavior change, clinician referral, objections                |
| **Travel and guidebooks**        | [travel.md](travel.md)                     | How to navigate a place now                                 | At-a-glance facts, routes, practicalities, safety and access, update log, maps                                       |
| **Cooking and food**             | [cooking.md](cooking.md)                   | How to make this reliably                                   | Recipe block, technique, troubleshooting, variations, make-ahead and storage, safety and allergens                   |
| **Spirituality and mindfulness** | [spirituality.md](spirituality.md)         | What practice helps, and what it can and cannot claim       | The practice, the tradition, claimed-versus-known, safety and contraindications, common difficulties, daily practice |

The required modules listed here are a summary. The genre document's module table is authoritative:
it also states the genre-specific rule for each module, including the opening, the feature box, and
the debate or its replacement.

The genre governs the chapter modules, not the appendix count.
[Sizing §5](../sizing.md#5-appendix-types-by-genre) maps each genre to the appendices and named
back-matter files it commonly needs and gives a usual appendix count; those are planning defaults,
not requirements. A history book without a chronology can be right; a philosophy book with no
glossary can be right if the terms are defined at first use. The outline decides the appendix and
back-matter program, and the estimator sizes it.

**History** is the worked example and the reference point for the academic documents. The trade
documents follow the same nine-section structure but replace the academic debate, study questions,
and legacies with the decision, action, safety, and update modules their readers need. Do not force
an academic module into a practical chapter, and do not let a practical genre drop the evidence and
limits that make the advice responsible.

---

## 3. Mixed and adjacent genres

- **History of science, technology, or economics.** Use history for the narrative architecture and
  the source discipline of the field for the technical claims. Record the split in `outline.md`:
  which chapters use which genre's requirements.
- **Philosophy of language, mind, or science.** Use philosophy for the argument architecture and
  cite the empirical field under its own conventions. Do not let a philosophical conclusion carry an
  uncited empirical premise.
- **Science and technology.** Use science when the question is about the natural world; use
  technology when the question is about design, use, and consequences. A chapter on a laboratory
  instrument may need both.
- **Computing and mathematics.** Use mathematics when the claim is a theorem; use computing when the
  claim is about a program, system, or practice. A proof about an algorithm belongs to mathematics;
  a benchmark belongs to computing.
- **Politics and economics.** Use politics when the question is about power and institutions; use
  economics when the question is about resource allocation and incentives. Policy evaluation often
  needs both, with one owning the chapter's claim.
- **Religion and history.** Use religion for the tradition's own categories and internal debates;
  use history for chronology and source criticism. Do not let either discipline answer the other's
  question by itself.
- **Language and philosophy.** Use language for the empirical analysis of a variety; use philosophy
  for questions about meaning, reference, and the normativity of language. Cite the linguistic data
  under the language conventions.
- **Law and history.** Use law for authority, doctrine, and the holding–dictum distinction; use
  history for chronology and source criticism. A legal history chapter needs both.
- **Law and politics.** Use law for doctrine and authority; use politics for power, institutions,
  and implementation. Public-law chapters should say which owns the claim.
- **Law and philosophy.** Use law for what the authority decides; use philosophy for the
  justification of the rule. Do not infer the law from a theory of justice.
- **Psychology and science.** Use psychology for claims about mind and behavior; use science for the
  underlying biology, neuroscience, or measurement. Keep the level of explanation explicit.
- **Psychology and philosophy.** Use philosophy for conceptual and normative questions about mind;
  use psychology for empirical claims. Do not let a philosophical conclusion carry an uncited
  empirical premise.
- **Psychology and law.** Use law for the rule and procedure; use psychology for the behavioral
  evidence. State the legal question and the psychological evidence separately.
- **Psychology and economics.** Use economics for models of choice and incentives; use psychology
  for the measures and the behavioral evidence. State which discipline owns the claim.
- **Medicine and science or history.** Use medicine for clinical questions, evidence, and health
  systems; use science for the underlying biology, or history for disease and practice over time.
  State which owns the claim.
- **Art and history or philosophy.** Use art for the work, medium, and provenance; use history for
  context and reception, or philosophy for aesthetics and interpretation. Do not let context replace
  visual analysis.
- **Music and history or technology.** Use music for the work, performance, and notation; use
  history for context and reception, or technology for recording and instruments. Do not treat a
  recording as the work.
- **Architecture and technology or art.** Use architecture for the building, site, and use; use
  technology for structures and systems, or art for representation and style. The drawing is not the
  building.
- **Literature and history or philosophy.** Use literature for form, text, and interpretation; use
  history for context and reception, or philosophy for theory and value. Do not let context or
  theory replace close reading.
- **Biography and history.** Use biography for the life as a lens and history for chronology,
  context, and source criticism. A biography that explains a period through one life must say what
  the life can and cannot represent.
- **Memoir and literature.** Use memoir for the author's own experience and literature for form and
  reception. A memoir is evidence of a life as remembered, not a novel with a factual alibi.
- **Business and economics.** Use business for the organization's decision and implementation; use
  economics for the market mechanism and the counterfactual. A case is not a general equilibrium.
- **Business and psychology.** Use business for the organization and the outcome; use psychology for
  the behavioral evidence. Do not turn a popular psychology study into a management law.
- **Self-help and health or psychology.** Use self-help for the method and the reader's action; use
  health or psychology for the effect, the dose, and the clinical boundary. A habit book is not a
  treatment manual.
- **Self-help and spirituality.** Use self-help for the practical routine; use spirituality for the
  tradition and the practice's context. Do not strip a practice into a productivity hack.
- **Personal finance and economics.** Use personal finance for the household decision and the
  constraints; use economics for the market theory and the historical series. A backtest is not a
  forecast.
- **Personal finance and law.** Use personal finance for the allocation; use law for the tax,
  estate, and contract rules. Give the jurisdiction and the year.
- **Sociology and history or politics.** Use sociology for the group, the method, and the category;
  use history for chronology, or politics for the institution and the policy. Do not let one case
  stand for a nation.
- **Nature and science.** Use nature for the place, the observation, and the change; use science for
  the mechanism and the experiment. A range map is not a population model.
- **Nature and travel.** Use nature for the ecology and the season; use travel for the access, the
  route, and the safety. Do not send readers to a sensitive site.
- **Education and the discipline.** Use education for the objectives, the practice, and the
  assessment; use the discipline's genre for the accuracy and the evidence. A textbook still has to
  be true.
- **Journalism and history or law.** Use journalism for the current record and accountability; use
  history for the longer chronology, or law for the legal standard. A live case is not a closed
  historical question.
- **Health and medicine or psychology.** Use health for habits, fitness, and prevention; use
  medicine for diagnosis and treatment, or psychology for mental health. State which one owns the
  claim.
- **Travel and history or nature.** Use travel for the current practicalities; use history for the
  place's past, or nature for the ecology. A guidebook is not a history.
- **Cooking and science or culture.** Use cooking for the tested method; use science for the food
  safety and the mechanism, or cultural history for the origin and the meaning. A recipe is not a
  laboratory protocol.
- **Spirituality and religion or psychology.** Use spirituality for the practice and the
  first-person account; use religion for doctrine and history, or psychology for the clinical
  evidence. Do not let one discipline answer the other's question.

For a mixed book, state the dominant genre in `outline.md`, name the chapters that use the other
genre, and list the modules that change. The Introduction should explain the method and why the book
crosses genres.

---

## 4. Adding a genre document

Follow [AGENTS §13](../../AGENTS.md#13-adding-a-genre-document). In brief:

1. Copy the closest existing genre document, not necessarily `history.md`. For a practical book,
   start from the closest trade document; for an academic book, start from the closest humanities or
   social-science document. Keep the nine-section structure and replace the genre-specific content.
2. For a practical genre, use the practical chapter template in
   [outline §4.5](../../book01/outline.md#45-template-for-a-practical-chapter). Do not copy the
   academic debate and study-question modules into a how-to chapter; the genre document names the
   replacements.
3. Answer the questions every genre document must answer:
   - Which modules are required, and what does each contribute?
   - What counts as evidence, and what does each kind of source establish?
   - What voice, tense, and terminology are conventional?
   - Which numbers, notation, or formal apparatus need rules?
   - Which visuals earn their place, and what are their constraints?
   - Which appendices and named back-matter files the genre commonly needs, with
     [sizing keys](../sizing.md#4-appendix-type-menu), and which central defaults it uses.
   - What are the characteristic failures, and how are they fixed?
   - What does a finished unit look like, and which modules may it omit?
4. Add the document to the correct table in this file, to the genre list in the document map row in
   [AGENTS.md](../../AGENTS.md), and to the documentation table in [README.md](../../README.md).
5. Link it from [book design §10](../book-design.md#10-genre-conventions) if it expands the
   available list.
6. Do not edit an existing genre document to serve a different genre.
7. Run `make check BOOK=bookNN` after the change; the checker covers the manuscript, not the
   documentation, so verify the links in the new document by hand.
