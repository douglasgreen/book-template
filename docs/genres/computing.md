# Computing Conventions

**Purpose.** Define the conventions for a book about computer science and software development: the
modules a chapter uses, the standards for code and benchmark evidence, the treatment of systems and
specifications, and the failures that turn a demo into a claim.

**Audience.** The author, editor, and fact-checker of a computing book.

**Use this when.** The book's dominant genre is computing, or a chapter explains an algorithm, a
system, a program, a benchmark, or a software practice. For the generic book architecture, see
[book design](../book-design.md). For citation format, see [evidence](../evidence.md).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-code) · [Narrative](#4-narrative-conventions) ·
[Terms and listings](#5-terms-versions-and-listings) · [Numbers](#6-numbers-and-complexity) ·
[Visuals](#7-visuals) · [Pitfalls](#8-common-pitfalls) · [Checklist](#9-computing-checklist)

---

## 1. Core commitments

A computing book in this template explains how a computation, system, or practice works, for a
defined audience, with claims that can be reproduced or inspected.

1. **Specify the model.** State the language, machine, complexity model, or system. “Fast”,
   “correct”, and “secure” are meaningless without one.
2. **Specification versus implementation.** Distinguish what a system is supposed to do from what a
   particular program does. A bug is a mismatch between them.
3. **Reproducibility.** Give versions, environments, inputs, commands, and data. A claim about code
   is only as good as the ability to rerun it.
4. **Correctness and testing.** Tests, types, invariants, and proofs are different kinds of
   assurance. No finite test suite proves a universal claim.
5. **Complexity and performance.** Give the model, the input size, the constants where they matter,
   and the benchmark conditions.
6. **Security and failure.** State the threat model, the adversary, and the failure mode. A system
   is not secure in the abstract.
7. **Human and social context.** Software is used, maintained, and governed by people.
   Accessibility, labor, and ethics are part of the subject.
8. **Credit and licensing.** Code, data, and AI assistance have licenses and provenance. Disclose
   and comply.
9. **Maintenance.** Readability, debt, and evolution are part of the engineering claim, not a
   postscript.

---

## 2. Required chapter modules

A computing chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                      | Requirement                                         | Computing-specific rule                                                                                                                                                                                             |
| --------------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Title**                   | Required                                            | Name the algorithm, system, problem, or practice. A version or period is optional.                                                                                                                                  |
| **Epigraphs**               | Optional, normally two to four                      | A designer, a bug report, or a user can frame the problem. Attribute and cite each.                                                                                                                                 |
| **Opening**                 | Required                                            | A bug, program, benchmark, or design problem of 250–400 words. End with the chapter's guiding question. Do not invent a developer's thoughts or a user's session.                                                   |
| **Framing**                 | Required                                            | State the system, language, version, environment, and scope. Define what the reader is assumed to know.                                                                                                             |
| **Roadmap**                 | Required                                            | Match the actual numbered sections.                                                                                                                                                                                 |
| **Numbered sections**       | Required                                            | Usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. Open each section with its claim.                                                                                                           |
| **Feature box**             | Required                                            | A 150–250-word code walkthrough or architecture decision. Lead with **The code.** or **The tradeoff.**                                                                                                              |
| **Visuals and tables**      | Recommended                                         | Use an architecture diagram, sequence diagram, screenshot, plot, or listing where it carries the argument. Every promised item must exist.                                                                          |
| **Debate**                  | Required                                            | The last numbered section, with four subsections: what is settled; what is open; the lesson; the map of positions. Paradigm and design disputes qualify; language wars do not.                                      |
| **Implications**            | Required                                            | About 200–300 words on what follows for practice, safety, or policy. Supported by the chapter, not a language preference.                                                                                           |
| **Optional threads**        | Optional                                            | At most three short notes on maintenance, security, or distant chapter connections.                                                                                                                                 |
| **Summary**                 | Required                                            | One bullet per major claim already argued. No new evidence.                                                                                                                                                         |
| **Exercises**               | Required                                            | Ten to twenty exercises, graded from routine to open-ended. Include an implementation, a debugging task, an analysis task, and a test-design task.                                                                  |
| **Answer key**              | Required for self-study; optional for a course text | Worked answers, tested code, and the environment in the location stated in the outline. Every answer is solved and checked independently. See [book design §5](../book-design.md#exercise-and-answer-key-workflow). |
| **Further reading**         | Required                                            | A selective, tiered, annotated guide: papers, textbooks, specifications, and documentation. Give the version or edition and two sentences on each work's value and limits.                                          |
| **Closing note and bridge** | Required in a continuous narrative                  | The closing note reflects on what the chapter established; the bridge names the next chapter's opening. The final chapter has no bridge.                                                                            |
| **Notes**                   | Required when the chapter makes sourced claims      | One combined list at the end of the file.                                                                                                                                                                           |

A computing book may omit a module only if the outline records why. A chapter that omits the debate,
the implications, or the exercises is not a computing chapter in this system unless the book's genre
document says otherwise.

---

## 3. Evidence and code

### Code as evidence

- Cite code by repository, commit, file path, and line range. A link to a moving branch is not a
  stable citation.
- State the license when code is quoted or reused. Do not reproduce code beyond the license's terms.
- Test every code listing that the book presents as runnable. Give the language, version, and
  dependencies.
- Label pseudocode as pseudocode. Do not present it as a program that runs.
- A code snippet in a book is usually an excerpt. Say what was omitted and whether the omission
  changes the behavior.
- Disclose AI-assisted code and verify it. A generated snippet is a draft, not evidence.

### Specifications and documentation

- Distinguish a normative specification from informative documentation and from a tutorial.
- Cite the standard, RFC, or language specification by number, version, and clause.
- Check whether a claim is about the language, a particular implementation, a library, or a
  platform.
- Documentation can be wrong. Where a claim is load-bearing, test it or cite the specification.
- For historical systems, give the version and date. “UNIX” or “Python” without a version is not a
  specification.

### Tests, types, and proofs

- State what a test suite covers and what it does not. A passing suite is evidence, not a proof of
  correctness.
- Distinguish a unit test, an integration test, a property-based test, a fuzz test, and a formal
  verification.
- For a proof, state the logic, the model, and the assumptions. A machine-checked proof is only as
  good as its specification.
- Distinguish a type system's guarantee from a runtime check and from a convention.
- A benchmark is not a correctness test.

### Benchmarks and experiments

- Give the hardware, operating system, compiler or interpreter, version, flags, dataset, and number
  of repetitions.
- Report the distribution, not only the best or average run. Give variance or percentiles.
- State the workload and the input size. A microbenchmark is not a production workload.
- For human-subject experiments, give the participants, task, measures, and ethics review. Follow
  [science conventions](science.md#3-evidence-and-inference) for the statistical reporting.
- For a case study, state the selection criteria and what the case can and cannot establish.
- Do not compare results from different environments without saying so.

### Bug reports and failures

- Give the version, platform, configuration, steps to reproduce, expected behavior, and observed
  behavior.
- Distinguish a bug, a design limitation, a documentation error, and a misunderstanding.
- For an outage or security incident, use the incident report and give the timeline and the affected
  scope.
- Do not publish exploit details that would endanger systems or people. Follow responsible
  disclosure.

### Data, privacy, and licensing

- Give the provenance, license, and privacy status of any dataset.
- Do not publish personal data, credentials, or identifying logs.
- For scraped data, state the terms and the collection method.
- For model training data, state what is known and what is disputed.

---

## 4. Narrative conventions

- **Tense.** Use the present for how a program or system behaves. Use the past for development
  history and for what a specification said.
- **Precision.** Distinguish “the program”, “the language”, “the implementation”, “the
  specification”, and “the standard library”.
- **Define the terms.** “Bug”, “error”, “fault”, “failure”, “algorithm”, “program”, “process”,
  “thread”, “service”, and “platform” are not interchangeable.
- **No anthropomorphism.** A program does not want, decide, or understand. A model does not
  “hallucinate” unless the metaphor is defined and its limits are stated.
- **No “simply” or “just”.** A step that is simple for the author may be the chapter's hard problem.
- **Version-sensitive claims.** Say which version the claim applies to. A behavior that changed in a
  later release is a historical claim.
- **No language wars.** Compare languages on stated dimensions, with evidence. Do not use “better”
  without a criterion.
- **No demo as deployment.** A working prototype is not evidence of reliability, security, or scale.
- **No unexplained jargon.** Define “idempotent”, “monad”, “race condition”, “eventual consistency”,
  and similar terms at first use.

### Openings and bridges

- The opening should present a specific failure, program, benchmark, or design problem. A generic
  scene of “the digital age” is not an opening.
- The bridge should name the next chapter's system or question.
- The final chapter ends with what the book has shown about computation and its limits, not with a
  prediction about artificial general intelligence.

---

## 5. Terms, versions, and listings

### Terms

- Define terms at first use. Give the formal meaning and the ordinary-language contrast where they
  differ.
- Distinguish an algorithm from its implementation, and a specification from a model.
- Distinguish concurrency from parallelism, latency from throughput, and availability from
  reliability.
- Distinguish a vulnerability, an exploit, and a breach.
- Name the subfield when the term is contested: algorithms, programming languages, systems,
  security, human–computer interaction, software engineering.

### Versions and environments

- Give the language, runtime, library, operating system, and hardware version for any specific
  claim.
- For a package, give the package name and version. For a repository, give the commit hash.
- For a protocol, give the RFC or standard and the version.
- For a benchmark, give the full configuration. “On my machine” is not a method.

### Code listings

- Use a fenced code block with the language tag. Keep lines short enough for a small screen; wrap
  only where the language allows.
- Number lines only when the prose refers to them. Do not number every listing by default.
- Use syntax highlighting as an aid, not as the only marker of structure.
- Put a caption or lead-in before the listing and a note after it if needed. Refer to it by number.
- Remove secrets, personal data, and proprietary code. Give a minimal reproducible example.
- Keep listings short. Move a long program to an appendix or a repository and cite it.
- Test the listing in the stated environment. Record the test in `status.md` or the chapter note.

### Notation and pseudocode

- State the pseudocode conventions: assignment, equality, indexing, and control flow.
- Define the cost model for any complexity claim.
- Do not mix languages in one listing without saying so.
- Use a consistent font and indentation. Do not rely on color to distinguish tokens.

---

## 6. Numbers and complexity

- State the complexity model: RAM, word RAM, bit model, cache-aware, or another. Big-O without a
  model is incomplete.
- Give the input size and the resource measured: time, space, comparisons, messages, or energy.
- Distinguish worst case, average case, amortized, and expected case. Give the distributional
  assumption for expected case.
- Constants matter at the scale the chapter discusses. Do not use an asymptotic advantage to predict
  a benchmark result without measurement.
- Report benchmark distributions: median, percentiles, variance, and sample size. An average can
  hide the tail.
- For latency, give the percentile and the workload. For throughput, give the request size and
  concurrency.
- For memory, distinguish allocated, resident, and peak. Give the measurement method.
- For reliability, define availability and the period. Give the denominator for an error rate.
- For security, give the severity source, the affected versions, and the exploitability conditions.
  A count of vulnerabilities is not a measure of risk.
- Do not use lines of code as a measure of productivity or quality without a stated model and a
  denominator.
- For energy, state the boundary and the measurement method.

---

## 7. Visuals

Computing visuals explain structure, sequence, or evidence.

- **Architecture diagrams** need a boundary, a legend, and labeled connections. Distinguish logical
  from physical architecture.
- **Sequence diagrams** need participants, message order, and a time direction.
- **State machines** need states, transitions, guards, and an initial state.
- **Screenshots** need the product, version, date, and a note on what to notice. Remove personal
  data and credentials.
- **Code listings** are text, not images. Do not screenshot code when a listing will do.
- **Plots** need axes, units, scale, and a description of the error bars. Label a log scale.
- **Color** must not carry the only distinction. Test in grayscale.
- **No AI-generated diagrams or screenshots** presented as verified evidence. Label an illustration.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                             | What it looks like                                                      | Fix                                                      |
| ----------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------- |
| **Specification as implementation** | A language feature is assumed to behave as specified in every compiler. | Name the implementation and version; test the claim.     |
| **Benchmark cherry-picking**        | The best run under favorable conditions is the headline.                | Report the distribution and the full configuration.      |
| **“Works on my machine”**           | A single environment stands for all.                                    | State the environment and test the supported range.      |
| **Survivorship bias**               | Only successful projects are studied.                                   | Include failures and abandoned projects.                 |
| **Language wars**                   | One language is called better without a criterion.                      | State the dimension, the workload, and the evidence.     |
| **Cargo cult**                      | A practice is copied without its context or mechanism.                  | Explain the mechanism and the conditions.                |
| **Security theater**                | A measure is assumed to improve security without a threat model.        | State the adversary, the threat, and the evidence.       |
| **Maintenance omitted**             | The system is described only at launch.                                 | Include change, repair, and debt.                        |
| **Unverified performance**          | A complexity claim is used to predict a real benchmark.                 | Measure and report the conditions.                       |
| **Big-O misuse**                    | Asymptotic notation is applied without a model or input size.           | State the model and the range; measure where it matters. |
| **License violation**               | Code or data is reused without its license.                             | Identify the license and comply; attribute.              |
| **AI code without verification**    | Generated code is presented as tested.                                  | Test it, disclose the assistance, and check the license. |
| **Anecdote as evidence**            | One developer's experience is a general claim.                          | Give the sample, the setting, and the limits.            |
| **Screenshot without version**      | A UI is presented as timeless.                                          | Give the product, version, and date.                     |

---

## 9. Computing checklist

- [ ] The chapter states the system, language, version, and environment.
- [ ] The opening is documented; no invented developer or user session.
- [ ] Specification, implementation, and observed behavior are distinguished.
- [ ] Code is cited by repository, commit, and path; the license is respected.
- [ ] Every runnable listing is tested in the stated environment.
- [ ] Pseudocode is labeled and its conventions are defined.
- [ ] Tests and proofs are described with their scope and limits.
- [ ] Benchmarks give hardware, software, workload, repetitions, and variance.
- [ ] Complexity claims state the model and the case.
- [ ] Security claims state the threat model and the affected versions.
- [ ] Data provenance, privacy, and licensing are recorded.
- [ ] The debate section is a real technical dispute, not a language preference.
- [ ] Implications are supported and do not become a product endorsement.
- [ ] Exercises include implementation, debugging, analysis, and test design.
- [ ] The answer key is in the stated location; every answer and code listing is tested and checked
      independently.
- [ ] Further reading is selective, annotated, and version-aware.
- [ ] Every promised diagram, screenshot, or table exists and is registered.
- [ ] The combined note list is complete and the checker passes.
