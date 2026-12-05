# Education and Textbook Conventions

**Purpose.** Define the conventions for an education or textbook book: the modules a chapter uses,
the standards for learning objectives, worked examples, exercises, assessment, and accessibility,
and the failures that turn a textbook into a content dump.

**Audience.** The author, editor, subject reviewer, instructional designer, and accessibility
reviewer of a textbook, course text, or study guide.

**Use this when.** The book's dominant genre is education or a textbook, or a chapter teaches a
skill the reader must be able to perform. For the generic book architecture, see
[book design](../book-design.md). For citation format, see [evidence](../evidence.md). For the
answer-key workflow, see [book design §5](../book-design.md#exercise-and-answer-key-workflow).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-learning-design) · [Narrative](#4-narrative-conventions) ·
[Objectives and assessment](#5-objectives-assessment-and-answer-keys) ·
[Numbers and measures](#6-numbers-and-measures) · [Visuals](#7-visuals) ·
[Pitfalls](#8-common-pitfalls) · [Checklist](#9-education-and-textbook-checklist)

---

## 1. Core commitments

An education book in this template teaches a defined reader to do something measurable, with
objectives, examples, practice, assessment, and accessibility designed together.

1. **Learning, not coverage.** A chapter is judged by what the reader can do afterward, not by how
   many topics it mentions. Coverage without practice is a reference book, not a textbook.
2. **Alignment.** Every objective is taught, practiced, and assessed. An exercise that tests
   something the chapter did not teach is a trap; an objective with no assessment is a hope.
3. **Prerequisites.** Name the knowledge, tools, and access the reader needs. A chapter that assumes
   an unstated skill loses the reader at the first example.
4. **One new idea at a time.** Manage cognitive load. Introduce a concept, show it, practice it, and
   connect it before adding the next.
5. **Worked examples and errors.** Show a complete solution, including a common mistake and its
   correction. A polished example hides the reasoning the learner needs.
6. **Practice and feedback.** Retrieval, spacing, and interleaving are more effective than
   rereading. Give answers, rubrics, or feedback so the reader can check.
7. **Assessment validity.** An exercise should measure the objective, not an incidental trick. A
   grade is not evidence that the book taught well.
8. **Accessibility is a design requirement.** Headings, alt text, MathML, captions, contrast, and a
   logical reading order are part of the manuscript, not a remediation pass.
9. **Subject accuracy.** A subject expert reviews the content, the examples, and the answer key. A
   textbook's error becomes a learner's error.

---

## 2. Required chapter modules

An education chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                       | Requirement                                                         | Education-specific rule                                                                                                            |
| ---------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| **Title**                    | Required                                                            | Name the skill or concept, not only the topic. A level or course is optional.                                                      |
| **Learning objectives**      | Required                                                            | Three to six measurable objectives at the start. Use verbs the reader can demonstrate: solve, classify, explain, design, evaluate. |
| **Prerequisites**            | Required                                                            | The prior knowledge, tools, software, or access the chapter assumes.                                                               |
| **Opening**                  | Required                                                            | A concrete problem, worked result, or documented classroom case of 250–400 words. End with the chapter's guiding question.         |
| **Framing**                  | Required                                                            | State the audience, level, prior knowledge, standards, and what the chapter will not cover.                                        |
| **Roadmap**                  | Required                                                            | Match the actual numbered sections.                                                                                                |
| **Numbered sections**        | Required                                                            | Usually `## 1.` through `## 5.` or `## 6.`, with `### N.M` subsections. Open each section with its claim.                          |
| **Feature box**              | Recommended                                                         | A 150–250-word worked example, common error, or close reading. Lead with **Worked example.** or **Common error.**                  |
| **Visuals and tables**       | Required where a diagram, equation, or dataset carries the argument | Use a labeled diagram, a step table, or a worked solution. Every promised item must exist.                                         |
| **Worked examples**          | Required                                                            | At least one complete example per major objective, with the steps, the reasoning, and a common error.                              |
| **Exercises**                | Required                                                            | Graded from routine to open-ended. Include a retrieval item, an application item, and a transfer item.                             |
| **Answer key**               | Required                                                            | Worked answers, sample responses, or a rubric in the location stated in the outline. Every answer is independently checked.        |
| **Check your understanding** | Recommended                                                         | A short formative check after each major section, with answers or a pointer to them.                                               |
| **Summary**                  | Required                                                            | One bullet per major claim or skill already taught. No new material.                                                               |
| **Accessibility statement**  | Required                                                            | State the accessibility features and the known limitations, or point to the book's accessibility page.                             |
| **Further reading**          | Required                                                            | A selective, annotated guide for the next course or level. Give the edition and two sentences on each work's value and limits.     |
| **Closing note and bridge**  | Required in a continuous narrative                                  | The closing note reflects on what the reader can now do; the bridge names the next skill. The final chapter has no bridge.         |
| **Notes**                    | Required when the chapter makes sourced claims                      | One combined list at the end of the file.                                                                                          |

An education book may omit a module only if the outline records why. A chapter that omits the
objectives, the worked examples, the exercises, or the answer key is not an education chapter in
this system unless the genre document or outline says otherwise.

---

## 3. Evidence and learning design

### Subject evidence

- Cite the discipline's sources for factual claims, not only the textbook tradition. A textbook that
  cites only other textbooks compounds errors.
- Give the edition, version, or standard for a technical fact. A programming language, a statute, a
  diagnostic criterion, and a mathematical definition change.
- Have a subject expert review the examples, the exercises, and the answer key. Record the review.
- Check the units, notation, and significant figures against the discipline's convention.
- Do not simplify a fact into a falsehood. A useful simplification states what it omits.

### Learning evidence

- Use research on retrieval practice, spacing, interleaving, worked examples, and cognitive load
  where it fits the task. Cite the review, not only the popular book.
- Give the effect size and the conditions where it applies. An effect from a laboratory study may
  not transfer to a large lecture or a self-study reader.
- Distinguish a learning strategy from a study preference. “Learning styles” are not a validated
  basis for designing instruction.
- For a claim about a teaching method, state the population, the subject, the level, and the outcome
  measure.
- Do not promise that a method will raise every learner's grade. State the evidence and the limits.

### Assessment evidence

- Align each exercise with an objective. A recall item does not assess an application objective.
- Distinguish formative assessment (for feedback) from summative assessment (for a grade).
- Give the rubric for an open task. A single “model answer” for an essay or a design task is not a
  rubric.
- Check item difficulty and discrimination if the book reports them. A small sample makes both
  unstable.
- Do not use a trick question to test reading comprehension. Test the objective.
- Pilot the exercises with a learner who is not the author. Record what confused them.

### Answer keys

- Solve every exercise independently before writing the answer. Do not derive the answer from the
  exercise's intended solution.
- Check the answer for the stated assumptions, units, and precision.
- For a multi-step problem, show the steps and the common error, not only the final result.
- For an open task, give a sample response and a rubric. Say that other responses can be valid.
- Keep the answer key in the location stated in the outline. Do not promise an instructor-only key
  that the reader cannot access.
- Correct an error in the key with an errata note; do not silently change the exercise.

### Accessibility

- Structure headings, lists, tables, and reading order. Do not use a visual layout to imply a
  sequence that the markup does not carry.
- Give alt text for meaningful diagrams, charts, and screenshots; use `alt=""` for decoration.
- Use MathML or accessible text for equations. An image of an equation is not accessible.
- Caption video and audio; provide a transcript where the book includes one.
- Do not use color alone to distinguish categories. Test in grayscale.
- Check the reading order and the table headers with a screen reader or an accessibility checker.
- State the known limitations, such as a complex diagram that needs a textual description.

### AI and generated content

- Do not publish AI-generated exercises, explanations, or answer keys without solving and checking
  them.
- Disclose AI-generated text, images, or translations as KDP requires. AI-assisted editing does not
  need disclosure, but the accuracy check still applies.
- An AI-generated diagram or screenshot is an illustration, not evidence. Label it.

---

## 4. Narrative conventions

- **Voice.** Address the learner directly. “You will solve …” is clearer than “the student will be
  exposed to …”. Use the imperative for steps.
- **Tense.** Use the present for the skill and the explanation. Use the past for a historical case
  or a completed experiment.
- **Define before use.** Introduce a term, symbol, or tool before the first exercise that needs it.
- **Short sections.** A learner reads in short sessions. Keep a section to one objective where
  possible.
- **Show the reasoning.** Do not jump from the problem to the answer. The steps are the teaching.
- **Name the common error.** A learner who makes a mistake needs to recognize it, not only see the
  right answer.
- **No “obviously.”** What is obvious to the author is the chapter's job.
- **Inclusive examples.** Use names, contexts, and numbers that do not assume one gender, culture,
  income, or body.
- **No false friendliness.** Jokes and memes date quickly and can exclude. Warmth is not the same as
  filler.
- **No assessment by ambush.** The exercises should follow from the examples, not from untaught
  material.

### Openings and endings

- The opening should be a problem the reader cannot yet solve, a result that surprises, or a
  documented classroom case. A list of topics is not an opening.
- The ending should state what the reader can now do and what comes next. It should not introduce a
  new objective in the summary.
- A bridge names the next skill and the prerequisite it assumes.

---

## 5. Objectives, assessment, and answer keys

### Writing objectives

- Use an observable verb: **solve**, **classify**, **calculate**, **explain**, **compare**,
  **design**, **debug**, **evaluate**.
- Avoid unobservable verbs: **know**, **understand**, **appreciate**, **be aware of**.
- Give the condition and the criterion where they matter: “solve a linear equation with one
  variable, showing each step, with 80% accuracy.”
- Map each objective to a section, an example, an exercise, and an answer. A table is a useful
  planning record.
- Keep the number small. Three to six objectives per chapter is usually enough.

### Exercises

- Grade the exercises: recall, application, transfer, and open-ended.
- Give the estimated time and the difficulty where the book is used for self-study.
- Include at least one exercise that requires the reader to explain their reasoning.
- Include a retrieval item from an earlier chapter. Spacing is part of the design.
- For a computing exercise, give the environment and the test. For a mathematics exercise, state the
  permitted tools. For a writing exercise, give the rubric.

### Answer keys and rubrics

- Put the answer key in a separate appendix, at the end of the chapter, or in an instructor
  supplement. State which in the outline and the book.
- Number the answers exactly as the exercises are numbered.
- Show the work for a calculation. A final number without steps does not teach.
- For a proof, give the argument and the justification for each step. A proof sketch is not an
  answer key.
- For a design or essay task, give a rubric with criteria and levels, plus a sample response.
- Check every answer with a second solver. Record the check.
- Keep an errata page or a correction route for a published error.

### Assessment and grades

- State what is formative and what is summative.
- Give the rubric before the task, not after.
- Do not use a single score to represent a complex skill without saying what it measures.
- For a self-study book, do not promise a credential or a grade. A certificate is a separate claim.
- For a course adoption, state the instructor resources and their access conditions.

---

## 6. Numbers and measures

- Give the population, the level, the subject, the sample, and the outcome for any claim about a
  teaching method.
- Report the effect size and the confidence interval, not only statistical significance. A small
  effect in a large class may not change a learner's experience.
- Distinguish a raw score, a percentage, a grade, and a rubric level. They are not interchangeable.
- Give the assessment's total points, the cut score, and the rubric. A pass rate without the
  assessment is unreadable.
- For item difficulty and discrimination, give the sample size and the version of the test. Both are
  unstable in a small class.
- For time on task, state whether it is scheduled time, engaged time, or self-reported time.
- For completion, give the denominator: enrolled, started, completed, and assessed.
- Round scores for readability, but keep the raw values in the data record.

---

## 7. Visuals

Education visuals are teaching tools, not decoration.

- **Diagrams** need labels, a reading order, and a textual description. A diagram that only works in
  color fails.
- **Equations** need MathML or accessible text. Do not use an image of an equation as the only
  version.
- **Screenshots** need the product, version, date, and a note on what to notice. Remove personal
  data and credentials.
- **Step tables** can show a worked solution, but the steps must be readable in a linear order.
- **Charts** need axes, units, and a source. A chart used as an exercise should give the data or the
  source.
- **Photographs** need a caption, a credit, and a rights basis. A stock photo of students is not
  evidence of a teaching method.
- **No AI-generated diagrams, screenshots, or student work** presented as real. Label an
  illustration.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                    | What it looks like                                           | Fix                                                       |
| -------------------------- | ------------------------------------------------------------ | --------------------------------------------------------- |
| **Coverage over learning** | The chapter mentions everything and practices nothing.       | Cut topics; add examples and practice for the objectives. |
| **Objective mismatch**     | The exercise tests something the chapter did not teach.      | Align each exercise with an objective and a section.      |
| **Recall-only**            | Every question asks the reader to repeat a definition.       | Add application, transfer, and explanation items.         |
| **Unobservable objective** | “Students will understand …”                                 | Use an observable verb and a criterion.                   |
| **Answer-key error**       | One wrong answer undermines the book.                        | Solve independently; use a second solver; publish errata. |
| **Answer-key leak**        | The answer appears beside the exercise in a self-study book. | Put the key in the stated location and point to it.       |
| **Inaccessible equation**  | An equation is an image with no text alternative.            | Use MathML or accessible text.                            |
| **Color-only diagram**     | Two categories differ only by color.                         | Add labels, patterns, and a textual description.          |
| **Cognitive overload**     | Five new concepts before the first example.                  | Introduce one concept; show it; practice it.              |
| **Unevidenced pedagogy**   | A method is promoted as “brain-based.”                       | Cite the review and state the conditions.                 |
| **Outdated screenshot**    | A software screenshot no longer matches the product.         | Give the version and date; update or remove.              |
| **AI-generated exercise**  | A generated problem is wrong or unsolvable.                  | Solve and check it; disclose if required.                 |
| **Assessment by ambush**   | The exam tests untaught material.                            | Teach, practice, then assess.                             |

---

## 9. Education and textbook checklist

- [ ] The chapter states three to six measurable learning objectives.
- [ ] The prerequisites and audience are stated.
- [ ] Every objective is taught, practiced, and assessed.
- [ ] The opening presents a problem or result the chapter will resolve.
- [ ] At least one complete worked example per major objective is included.
- [ ] A common error and its correction are shown.
- [ ] Exercises are graded from routine to open-ended and include retrieval and transfer.
- [ ] The answer key is in the stated location and every answer is independently checked.
- [ ] Open tasks have a rubric and a sample response.
- [ ] The summary introduces no new material.
- [ ] The accessibility statement and features are accurate.
- [ ] Equations use MathML or accessible text; images have alt text.
- [ ] Headings, lists, tables, and reading order are structured.
- [ ] A subject expert has reviewed the content, examples, and answer key.
- [ ] No AI-generated exercise or answer is published without verification.
- [ ] Visuals have a source, a date, a caption, and a rights basis.
- [ ] The combined note list is complete and the checker passes.
