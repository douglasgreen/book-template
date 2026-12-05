# Technology Conventions

**Purpose.** Define the conventions for a book about technology: the modules a chapter uses, the
evidence standards for artifacts and systems, the treatment of design and use, and the failures that
turn history into hype or critique into technophobia.

**Audience.** The author, editor, and fact-checker of a technology book.

**Use this when.** The book's dominant genre is technology, or a chapter explains an artifact,
system, infrastructure, design decision, or technological change. For the generic book architecture,
see [book design](../book-design.md). For citation format, see [evidence](../evidence.md).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-systems) · [Narrative](#4-narrative-conventions) ·
[Terms and versions](#5-terms-boundaries-and-versions) · [Numbers](#6-numbers-and-performance) ·
[Visuals](#7-visuals) · [Pitfalls](#8-common-pitfalls) · [Checklist](#9-technology-checklist)

---

## 1. Core commitments

A technology book in this template explains how an artifact or system works, why it was built and
adopted, and what it did to the people who use, maintain, and live with it.

1. **Artifact and system.** Define the artifact, the system boundary, the users, and the
   environment. “The technology” is not a single thing.
2. **Sociotechnical.** Technology is designed, funded, regulated, used, repaired, and contested. The
   book does not treat it as an autonomous force.
3. **Constraints and tradeoffs.** Function, cost, safety, standards, labor, energy, and environment
   interact. There is no free lunch, and the book says who pays.
4. **Evidence of operation.** Specifications, tests, field data, and failure reports are different
   kinds of evidence. Distinguish prototype, product, deployment, and scale.
5. **Contingency.** Alternatives existed. The book shows the choices, the path dependence, and the
   interests that closed them.
6. **Maintenance.** Repair, supply chains, standards, and disposal are part of the technology, not
   an afterthought.
7. **Users and labor.** Actual use differs from intended function. Workers, maintainers, and
   affected communities are part of the story.
8. **Failure and risk.** Normal accidents, error, misuse, and security are designed in. The book
   says who bears the risk.
9. **No hype and no doom.** Neither the promise nor the catastrophe is assumed. The book argues from
   evidence about what changed.

---

## 2. Required chapter modules

A technology chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                      | Requirement                                    | Technology-specific rule                                                                                                                                                             |
| --------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Title**                   | Required                                       | Name the artifact, system, or design problem, not only the era. A date range is optional.                                                                                            |
| **Epigraphs**               | Optional, normally two to four                 | A designer, a critic, and a user can frame the problem. Attribute and cite each.                                                                                                     |
| **Opening**                 | Required                                       | An artifact, system, failure, or design decision of 250–400 words. End with the chapter's guiding question. Do not invent a scene in a factory or a user's home.                     |
| **Framing**                 | Required                                       | State the period, system boundary, users, geography, and evidence. Define what counts as inside and outside the system.                                                              |
| **Roadmap**                 | Required                                       | Match the actual numbered sections.                                                                                                                                                  |
| **Numbered sections**       | Required                                       | Usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. Open each section with its claim.                                                                            |
| **Feature box**             | Required                                       | A 150–250-word teardown, standard, patent, or design decision. Lead with **The design.** or **The standard.**                                                                        |
| **Visuals and tables**      | Recommended                                    | Use a system diagram, timeline, photograph, screenshot, or test table where it carries the argument. Every promised item must exist.                                                 |
| **Debate**                  | Required                                       | The last numbered section, with four subsections: what is settled; what is open; the lesson; the map of positions. Technological determinism and social shaping are the usual poles. |
| **Implications**            | Required                                       | About 200–300 words on consequences for users, labor, safety, or policy. Supported by the chapter, not a manifesto.                                                                  |
| **Optional threads**        | Optional                                       | At most three short notes on infrastructure, maintenance, or distant chapter connections.                                                                                            |
| **Summary**                 | Required                                       | One bullet per major claim already argued. No new evidence.                                                                                                                          |
| **Study questions**         | Required                                       | Eight to twelve analytical questions. Include a design analysis, a stakeholder analysis, and a failure analysis.                                                                     |
| **Further reading**         | Required                                       | A selective, tiered, annotated guide: histories, ethnographies, standards, manuals, and engineering studies. Give the edition and two sentences on each work's value and limits.     |
| **Closing note and bridge** | Required in a continuous narrative             | The closing note reflects on what the chapter established; the bridge names the next chapter's opening. The final chapter has no bridge.                                             |
| **Notes**                   | Required when the chapter makes sourced claims | One combined list at the end of the file.                                                                                                                                            |

A technology book may omit a module only if the outline records why. A chapter that omits the
debate, the implications, or the study questions is not a technology chapter in this system unless
the book's genre document says otherwise.

---

## 3. Evidence and systems

### Primary sources for artifacts

- **Patents and standards** establish a design claim, not a shipped product. Give the number, date,
  jurisdiction, and status.
- **Manuals, specifications, and data sheets** state intended function. They do not establish actual
  use or reliability.
- **Test reports, certifications, and recalls** are evidence of performance and failure. Give the
  test conditions, the version, and the issuing body.
- **Trade press and advertising** establish what was promised and how it was sold. They are not
  independent evidence of performance.
- **Corporate archives and internal documents** need provenance, date, and context. A leaked
  document is a source, not the whole policy.
- **Oral histories and interviews** need consent, date, and position. Do not invent a worker's or
  user's voice.

### Prototype, product, and deployment

- Distinguish a laboratory demonstration, a prototype, a manufactured product, a deployment at
  scale, and a maintained service. A prototype is not evidence of a product's cost, reliability, or
  social effect.
- State the version, model, and configuration for any technical claim. A screenshot of one version
  is not a claim about all versions.
- Distinguish a design intention from an outcome. The gap between them is often the chapter's
  subject.
- For infrastructure, state the boundary: the device, the network, the platform, the supply chain,
  the institution.

### Users and use

- Observe or document actual use. A design's intended function is not a description of what people
  do with it.
- Interview users as people with expertise about their own practice, not as passive recipients.
- Report who was excluded: people with disabilities, non-users, late adopters, people who cannot
  afford the product, and people whose labor supports it.
- Distinguish a user, a consumer, an operator, a maintainer, and an affected bystander. Their
  interests differ.
- Do not treat a product's adoption curve as proof of its benefit.

### Failure and risk

- Use incident reports, outage records, accident investigations, and recalls. Give the denominator
  and the period.
- Distinguish a fault, an error, a failure, and an accident.
- State the threat model for security claims. A system is not “secure” without a model of the
  adversary.
- “Normal accidents” and systemic risk are arguments about design, not excuses for fatalism.
- Say who bears the risk: users, workers, bystanders, future generations, or the environment.

### History and economics

- Date the invention, the innovation, the diffusion, and the adoption separately. They are not the
  same event.
- Give the cost, price, subsidy, and market structure in the currency and year. A technology that is
  cheap in one country may be expensive in another.
- Avoid whig history: the successful design is not the only one that could have worked, and the
  losers are part of the evidence.
- Standards and regulation are part of the explanation, not background noise.

---

## 4. Narrative conventions

- **Tense.** Use the past for development and adoption, and the present for how a system operates
  and how people use it. Use the future only for a forecast, labeled as such.
- **Agency.** People design, fund, sell, use, repair, and regulate. Do not write “the technology
  wants”, “the market demands”, or “the machine decides”.
- **No “revolutionary” or “disruptive” without a definition.** Say what changed, for whom, at what
  scale, and compared with what.
- **No inevitability.** Show the alternatives and the choices that closed them.
- **Define the system boundary.** A claim about “the internet” or “AI” is usually a claim about a
  particular service, model, or institution.
- **Name the users and workers.** Do not use “users” as an undifferentiated mass or “workers” as a
  backdrop.
- **Explain the mechanism.** A black-box description (“the algorithm decides”) is not an explanation
  unless the opacity is the point.
- **No nostalgia and no solutionism.** The old system had costs; the new system has limits.
- **No anachronism.** Do not apply later categories, standards, or expectations to an earlier design
  without saying so.

### Openings and bridges

- The opening should present a specific artifact, failure, or decision. A generic scene of “the
  modern world” is not an opening.
- The bridge should name the next chapter's system or question.
- The final chapter ends with what the book has shown about technology and its limits, not with a
  prediction of the singularity or the collapse.

---

## 5. Terms, boundaries, and versions

### Terms

- Define terms at first use: “technology”, “system”, “infrastructure”, “platform”, “innovation”,
  “diffusion”, “automation”, “algorithm”, “standard”.
- Distinguish an invention from an innovation, and an innovation from a product.
- Distinguish “digital” from “computerized”, “online” from “networked”, and “automated” from
  “autonomous”.
- Name the discipline that owns a technical term when the book borrows it: reliability engineering,
  human factors, security, economics.

### System boundaries

- State what is inside the system and what is in its environment. A diagram without a boundary is a
  mood board.
- Name the actors: designer, manufacturer, regulator, operator, user, maintainer, bystander.
- State the scale: device, household, firm, city, region, global supply chain.
- State the time window: design, launch, adoption, maturity, decline, disposal.

### Versions and configurations

- Give the product name, model, version, firmware, and date for any specific technical claim.
- For software, give the operating system, dependencies, and configuration where they affect the
  claim.
- For standards, give the edition, date, and clause.
- For a patent, give the number, filing date, grant date, and jurisdiction.
- Do not generalize from one configuration to a family of products without evidence.

### Measurement and testing

- State the test conditions: workload, environment, duration, and hardware.
- Distinguish a laboratory benchmark from a field measurement.
- Give the metric's definition: latency, throughput, availability, reliability, energy, cost.
- Report variance and sample size. A single run is an anecdote.

---

## 6. Numbers and performance

- Give the unit, the measurement conditions, and the source for every performance number.
- For latency, state the percentile and the workload. An average hides the tail that users
  experience.
- For throughput, state the request or transaction size and the concurrency.
- For reliability, define availability and the period: uptime percentage, mean time between
  failures, or incident count.
- For adoption, distinguish units shipped, installed base, active users, and accounts. These are not
  interchangeable.
- For cost, state the currency and year, whether it is nominal or real, and whether it is capital or
  operating cost.
- For energy and emissions, state the boundary and the grid or fuel mix. A device's energy use is
  not the system's energy use.
- For benchmarks, give the hardware, software, version, compiler flags, dataset, and number of
  repetitions. Report the distribution, not only the best run.
- Do not compare benchmarks run under different conditions without saying so.

---

## 7. Visuals

Technology visuals explain structure, sequence, or evidence.

- **System diagrams** need a boundary, a legend, and labeled flows of material, energy, data, or
  money.
- **Timelines** separate invention, patent, product, adoption, and regulation. A single arrow hides
  the history.
- **Photographs** need a date, place, credit, and caption that identifies the object and the moment.
  A stock photo of “technology” is not evidence.
- **Screenshots** need the product, version, date, and a note on what the reader should see. Remove
  personal data.
- **Patent drawings** need the number, date, and a caption that explains what the drawing claims.
- **Charts** need units, a source, and a stated test condition. Do not use a 3D chart or a truncated
  axis without a warning.
- **Color** must not carry the only distinction. Test in grayscale.
- **No AI-generated artifact images** presented as documentary evidence. Label an illustration.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                       | What it looks like                                              | Fix                                                                   |
| ----------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------------- |
| **Technological determinism** | A technology causes a social outcome by itself.                 | Show the actors, institutions, and choices that mediated the outcome. |
| **Hype**                      | The promise is reported as the result.                          | Separate the claim, the demonstration, and the deployed evidence.     |
| **Whig history**              | The successful design is treated as the obvious winner.         | Show the alternatives and why they lost.                              |
| **Prototype as product**      | A lab demo is described as a shipped capability.                | State the stage and the evidence for each.                            |
| **Vendor-spec credulity**     | A data sheet becomes an independent finding.                    | Use independent tests and give the conditions.                        |
| **Missing users**             | The design is described without its actual use.                 | Observe or document use; include non-users and affected people.       |
| **Maintenance omitted**       | The system works only on launch day.                            | Include repair, standards, supply chains, and disposal.               |
| **Benchmark cherry-picking**  | The best run under favorable conditions is the headline.        | Report the distribution and the test conditions.                      |
| **Anachronism**               | Later standards or categories are applied to an earlier design. | Date the claim and name the retrospective judgment.                   |
| **“Revolutionary”**           | The adjective replaces the comparison.                          | Say what changed, for whom, at what scale, and compared with what.    |
| **Black-box explanation**     | “The algorithm does it” stands in for a mechanism.              | Explain the mechanism or make the opacity the argued point.           |
| **Ignoring labor**            | Workers and maintainers are absent from the system.             | Name the labor and its conditions.                                    |
| **Risk omitted**              | Benefits are counted and harms are not.                         | State the risk, who bears it, and the evidence.                       |
| **Solutionism**               | A technical fix is assumed to solve a social problem.           | State the problem, the mechanism, and the limits of the fix.          |

---

## 9. Technology checklist

- [ ] The chapter defines the artifact, system boundary, users, and environment.
- [ ] The opening is documented; no invented factory, office, or household scene.
- [ ] Prototype, product, deployment, and maintenance are distinguished.
- [ ] Design claims are separated from performance claims and from use.
- [ ] The version, configuration, and date are given for technical claims.
- [ ] The evidence includes users, workers, and affected communities.
- [ ] Failure, risk, and who bears it are stated.
- [ ] Costs, performance, and adoption have units and conditions.
- [ ] Alternatives and path dependence are shown.
- [ ] The debate section states the determinism and social-shaping positions fairly.
- [ ] Implications are supported and do not become a manifesto.
- [ ] Study questions include design, stakeholder, and failure analysis.
- [ ] Further reading is selective, annotated, and bibliographically verified.
- [ ] Diagrams and screenshots have boundaries, versions, and credits.
- [ ] Every promised visual or table exists and is registered.
- [ ] The combined note list is complete and the checker passes.
