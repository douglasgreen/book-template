# Mathematics Conventions

**Purpose.** Define the conventions for a mathematics book: the modules a chapter uses, the
standards for proof and computation, the notation rules, and the failures that turn a theorem into a
slogan or a sketch into a proof.

**Audience.** The author, editor, and fact-checker of a mathematics book.

**Use this when.** The book's dominant genre is mathematics, or a chapter makes a mathematical
claim, uses a formal model, or teaches a proof. For the generic book architecture, see
[book design](../book-design.md). For citation format, see [evidence](../evidence.md).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-proof) · [Narrative](#4-narrative-conventions) ·
[Terms and notation](#5-terms-notation-and-proof) · [Numbers](#6-numbers-and-computation) ·
[Visuals](#7-visuals) · [Pitfalls](#8-common-pitfalls) · [Checklist](#9-mathematics-checklist)

---

## 1. Core commitments

A mathematics book in this template establishes mathematical claims through definitions and proofs,
for a defined audience, with every assumption and dependency visible.

1. **Definitions first.** Every object is defined before it is used. A term borrowed from another
   field is defined in this book's sense.
2. **Proof is the evidence.** A theorem is established by a proof, not by examples, authority, or a
   computer output alone. A computer-assisted proof is a proof only when its computation and its
   logic are specified and checkable.
3. **Precision.** Quantifiers, domains, hypotheses, and the order of quantifiers are explicit. “For
   every” and “there exists” are not interchangeable.
4. **Examples and counterexamples.** Examples illustrate and motivate; counterexamples refute. Both
   are part of the argument, not decoration.
5. **Abstraction with motive.** The book explains why a definition, generalization, or structure is
   needed. Abstraction without motivation is a wall.
6. **Dependency.** The reader can see what is assumed, what is proved here, and what is cited from
   elsewhere.
7. **Honest boundaries.** Theorem, proposition, lemma, conjecture, and proof sketch are labeled. An
   open problem is not presented as solved.
8. **Accessibility.** Notation is explained, intuition is offered, and “clearly” is not used to skip
   a step.
9. **Applications with assumptions.** A mathematical model of the world states its assumptions and
   its limits. The model is not the world.

---

## 2. Required chapter modules

A mathematics chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                             | Requirement                                         | Mathematics-specific rule                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Title**                          | Required                                            | Name the object, theorem, or problem. A date range is rarely useful.                                                                                                                           |
| **Epigraphs**                      | Optional, normally two to four                      | A mathematician's statement about the problem can frame the chapter. Attribute and cite it. Do not use an epigraph as a substitute for a definition.                                           |
| **Opening**                        | Required                                            | A concrete problem, example, paradox, or construction of 250–400 words. End with the chapter's guiding question.                                                                               |
| **Framing**                        | Required                                            | State the definitions, conventions, prerequisites, notation, and scope. Say what the reader is assumed to know.                                                                                |
| **Roadmap**                        | Required                                            | Match the actual numbered sections.                                                                                                                                                            |
| **Numbered sections**              | Required                                            | Usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. Open each section with its claim.                                                                                      |
| **Feature box**                    | Required                                            | A 150–250-word proof, construction, or counterexample. Lead with **The proof.** or **The construction.**                                                                                       |
| **Visuals and tables**             | Recommended                                         | Use a diagram, graph, phase portrait, or table of values where it carries geometric or numerical intuition. A diagram is not a proof.                                                          |
| **Open problems and perspectives** | Required                                            | The last numbered section, with four subsections: what is settled; what is open; why it matters; the map of approaches. This replaces the generic debate module.                               |
| **Implications**                   | Required                                            | About 200–300 words on connections, applications, and limits. State the assumptions of any application.                                                                                        |
| **Optional threads**               | Optional                                            | At most three short notes on history, neighboring fields, or distant chapter connections.                                                                                                      |
| **Summary**                        | Required                                            | One bullet per theorem or conclusion already established. No new claims.                                                                                                                       |
| **Exercises**                      | Required                                            | Ten to twenty exercises, graded from routine to open-ended. Include a proof, a counterexample hunt, a computation, and a problem with a hidden assumption.                                     |
| **Answer key**                     | Required for self-study; optional for a course text | Worked answers or solutions in the location stated in the outline. Every answer is solved independently and checked. See [book design §5](../book-design.md#exercise-and-answer-key-workflow). |
| **Further reading**                | Required                                            | A selective, tiered, annotated guide: textbooks, monographs, papers, and online notes. State the prerequisites and two sentences on each work's value and limits.                              |
| **Closing note and bridge**        | Required in a continuous narrative                  | The closing note states what the chapter established and what it did not. The final chapter has no bridge.                                                                                     |
| **Notes**                          | Required when the chapter makes sourced claims      | One combined list at the end of the file.                                                                                                                                                      |

A mathematics book may omit a module only if the outline records why. A chapter that omits the
open-problems section, the implications, or the exercises is not a mathematics chapter in this
system unless the book's genre document says otherwise.

---

## 3. Evidence and proof

### The structure of a proof

- State the theorem before proving it, with all hypotheses and the domain of quantification.
- A proof begins from definitions, previously established results, and explicitly stated
  assumptions. It does not begin from the conclusion.
- Each step is justified: by definition, by a cited theorem, by an algebraic manipulation, or by a
  logical rule. A reader should be able to fill in the gaps without guessing.
- Label a proof sketch as a sketch. A sketch can be useful, but it does not establish the theorem.
- Separate the forward and reverse directions of an “if and only if”. A common failure is proving
  one direction and asserting both.
- Check the edge cases: zero, one, the empty set, the empty product, degenerate cases, infinite
  cases, and boundary values.

### Cited results

- Cite a theorem by its standard name and a precise statement, not only by a page number. A citation
  that omits a hypothesis can make a true theorem false in the context.
- Give the edition and numbering of the source. Theorem numbers change between editions.
- Distinguish a result the book proves, a result it cites, and a result it assumes as a background
  fact.
- Do not appeal to “well known” or “standard” without a citation when the result is load-bearing.
- If a proof depends on a deep theorem, say so and state what the theorem requires.

### Examples, counterexamples, and conjectures

- Verify every example. A wrong example undermines the exposition more than a missing one.
- A single counterexample refutes a universal claim. State the claim precisely enough that the
  counterexample is a genuine counterexample.
- Examples do not prove a universal claim. A pattern in the first ten cases is evidence for a
  conjecture, not a proof.
- Label a conjecture as a conjecture and give its status and date. Do not present a numerical
  pattern as a theorem.
- Distinguish a conjecture that is open, one that is resolved, and one that is false.

### Computation

- Numerical evidence can suggest a theorem; it cannot prove one unless the computation is part of a
  certified proof.
- For computer-assisted proofs, state the algorithm, the precision, the exhaustive range, the
  verification method, and the code availability. Interval arithmetic and proof assistants change
  what the computation establishes.
- For simulations, state the model, parameters, and error. A simulation is an experiment on a model,
  not a proof about the world.
- Give the software and version. Floating-point results are not exact unless the analysis says so.

### Literature and priority

- Attribute a theorem to its source and give the precise statement. A textbook's paraphrase may
  weaken or strengthen the hypotheses.
- Distinguish the first proof, a simplified proof, and a generalization. Cite the version the book
  uses.
- Check the status of a result before relying on it. A claimed proof that has not been verified is
  not a theorem.
- Do not use a preprint as settled consensus without saying so.

---

## 4. Narrative conventions

- **Tense.** Use the present for mathematical statements and proofs. Use the past for history and
  for what a mathematician proved.
- **“We.”** The first-person plural is conventional in mathematical exposition. Define the
  audience's role in the Introduction, and do not use “we” to assert a step the reader has not been
  given.
- **Precision.** Use “if and only if”, “necessary”, “sufficient”, “implies”, “equivalent”, and “well
  defined” in their technical senses.
- **No “clearly”.** If a step is immediate, give the one-line reason. If it is not, prove it.
- **No “it can be shown”.** Cite the result or show it.
- **Motivation before abstraction.** Give the problem the definition is meant to solve, or the
  example it generalizes.
- **Proof architecture.** Use a visible statement–proof structure. End a proof with a marker and do
  not let the next paragraph look like part of it.
- **Equations.** Display an equation that is referenced or too long for the line. Number it if the
  text refers to it. Punctuate the equation as part of the sentence.
- **No rhetorical mathematics.** A symbol is not an argument, and a diagram is not a proof.

### Openings and bridges

- The opening should present a concrete problem, a special case, or a construction that makes the
  chapter's question urgent. A historical anecdote is acceptable only if it bears on the
  mathematics.
- The bridge should name the next chapter's question or construction.
- The final chapter ends with what the book established and the open problem it leaves, not with a
  claim that mathematics has solved everything.

---

## 5. Terms, notation, and proof

### Definitions

- Number definitions and reference them by number. A definition is not a theorem and should not be
  introduced as one.
- State the type of every object: set, function, relation, space, structure, or number.
- Define a function's domain and codomain, not only its rule.
- Distinguish a definition from a characterization. A characterization needs proof.
- Do not redefine a standard symbol silently. If the book uses a nonstandard convention, say so at
  first use.

### Notation

- Provide a notation table in the front matter or the chapter's framing, and keep it current.
- Define quantifiers, set-builder notation, functions, composition, inverse, restriction, and
  subscript conventions.
- Do not overload a symbol. If the same letter denotes two objects, rename one.
- Use consistent notation across chapters. A reader who returns after a chapter should not have to
  relearn the symbols.
- Distinguish a matrix from its determinant, a vector from its components, and a set from its
  elements.
- For applied mathematics, state units with the symbols and keep dimensions consistent.

### Theorem environments

- Use a consistent hierarchy: definition, theorem, proposition, lemma, corollary, example, remark,
  conjecture.
- A lemma is a result proved for later use; a corollary follows quickly; a proposition is a result
  of independent interest. Do not inflate a definition into a theorem.
- State the converse separately. Do not imply it by the wording of the theorem.
- A remark is not a proof and does not carry the main argument.

### Proof writing

- State the method: direct, contrapositive, contradiction, induction, construction, or exhaustion.
- For induction, state the base case, the inductive hypothesis, and the step. Do not skip the base
  case.
- For contradiction, state the negation of the conclusion precisely.
- For a construction, show that the object exists, is well defined, and has the required property.
- For an exhaustion, show that the cases are exhaustive.
- For a diagram, state what the diagram is meant to establish and why the visual inference is valid.

### Accessibility of mathematics

- Explain the idea of a proof before the formal details when the proof is long.
- Give a worked example after a definition and a non-example where the definition is subtle.
- Avoid notation that cannot be rendered in the book's EPUB pipeline. Use text or MathML where
  possible; test equations in the reading system.
- Provide alt text or a verbal description for a diagram that carries an argument.

---

## 6. Numbers and computation

- Distinguish an exact value from an approximation. Use “=” for exact equality and “≈” for
  approximation, and say what the approximation is.
- State the rounding convention. Do not print more digits than the computation supports.
- For numerical methods, give the precision, tolerance, convergence criterion, and error bound.
- For floating-point computation, note that the result is not exact and give the precision of the
  representation.
- For computer-assisted proofs, state what the program verified and what a human proof still needs
  to establish.
- For statistics in applied mathematics, follow
  [science conventions](science.md#6-numbers-and-uncertainty) and [data](../data.md). A mathematical
  model of uncertainty is not a substitute for data.
- For asymptotics, state the regime: which variable grows, which constants are fixed, and what
  “large” means.
- For applications, give units and check dimensional consistency. A dimensionless quantity is a
  claim, not an accident.

---

## 7. Visuals

Mathematics visuals build intuition; they do not replace proof.

- **Geometric diagrams** need labels, a stated construction, and a caption that says what is given
  and what is to be shown. Do not draw a general triangle as if it were a proof.
- **Graphs of functions** need labeled axes, units, and a stated domain and range. A graph is not a
  proof of a limit.
- **Phase portraits and vector fields** need a legend and a description of the qualitative features.
- **Tables of values** distinguish exact from rounded entries and give the computation rule.
- **Proof diagrams** such as commutative diagrams need every arrow labeled and every object defined.
- **Color** must not carry the only distinction. Test in grayscale.
- **No AI-generated mathematical diagrams** presented as verified constructions.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                         | What it looks like                                                  | Fix                                                                    |
| ------------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| **Proof by example**            | A few cases are treated as a universal proof.                       | Give a proof or label the claim as a conjecture with evidence.         |
| **Converse error**              | “If P then Q” is used as “if Q then P”.                             | State and prove the converse separately, or do not use it.             |
| **Necessary versus sufficient** | A condition is described as both when it is only one.               | Name the condition precisely and prove the direction claimed.          |
| **Undefined terms**             | An object is used before its definition.                            | Define it, or cite the definition.                                     |
| **Notation overload**           | One symbol carries several meanings.                                | Rename one object and add a notation table.                            |
| **Hand-waving**                 | “Clearly”, “obviously”, or “it follows” hides a step.               | Give the reason or cite the result.                                    |
| **Edge cases omitted**          | Zero, one, the empty set, or infinity is excluded silently.         | Check and state the degenerate cases.                                  |
| **Unstated assumptions**        | A theorem is used outside its hypotheses.                           | Restate the hypotheses and verify them.                                |
| **Appeal to authority**         | A famous theorem is cited without its conditions.                   | State the theorem and check that its hypotheses hold.                  |
| **Numerical evidence as proof** | A computation over finite cases establishes a universal claim.      | Label it as evidence; give a proof or a certified exhaustive argument. |
| **Diagram as proof**            | A figure is treated as establishing a general result.               | Give the argument the diagram illustrates.                             |
| **Misstated citation**          | A cited theorem is weaker or stronger than the source.              | Quote the statement and verify the hypotheses and numbering.           |
| **Overgeneralized application** | A model's conclusion is asserted for the world without assumptions. | State the model, the assumptions, and the limits.                      |

---

## 9. Mathematics checklist

- [ ] Every object is defined before use; definitions are numbered.
- [ ] The theorem statements include all hypotheses and the domain.
- [ ] Each proof step is justified; no “clearly” or “it can be shown” hides a gap.
- [ ] Cited theorems are stated precisely, with edition and numbering.
- [ ] Examples are verified; counterexamples are genuine.
- [ ] Conjectures are labeled and their status is current.
- [ ] Computation is distinguished from proof; computer-assisted proofs state their verification.
- [ ] Notation is defined, consistent, and tabulated.
- [ ] Edge cases and degenerate cases are checked.
- [ ] Applications state their assumptions and units.
- [ ] The open-problems section says what is settled, what is open, and why it matters.
- [ ] Exercises include proof, counterexample, computation, and a hidden assumption.
- [ ] The answer key is in the stated location; every answer is solved and checked independently.
- [ ] Further reading states prerequisites and is bibliographically verified.
- [ ] Equations and diagrams render in the EPUB and have alt text.
- [ ] Every promised visual or table exists and is registered.
- [ ] The combined note list is complete and the checker passes.
