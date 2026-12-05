# Evidence and Citations

**Purpose.** Define what counts as evidence, how to read and verify a source, how to record it in
the book's combined note list, and how to handle consent, privacy, and legal risk when the evidence
is a person.

**Audience.** The author, researcher, fact-checker, and editor.

**Use this when.** Researching a unit, drafting a sourced claim, checking a quotation, reconciling
statistics, interviewing a person, or reviewing a chapter's notes and legal risk.

**Related documents.** [Writing process](writing-process.md) · [Book design](book-design.md) ·
[House style](style.md) · [Data](data.md) · [Visuals](visuals.md) ·
[Genre conventions](genres/README.md)

**Book scope.** Book paths in this document are relative to one book directory, `bookNN/` (for
example, `book01/`). Shared system paths are relative to the repository root.

**Contents.** [Principles](#1-principles) · [Source hierarchy](#2-source-hierarchy) ·
[Reading and verification](#3-reading-and-verification) · [Citation notes](#4-citation-notes) ·
[Quotations](#5-quotations) · [Numbers](#6-numbers) · [Editorial notes](#7-editorial-notes) ·
[Search and AI tools](#8-search-and-ai-tools) · [Access failures](#9-access-failures) ·
[Ethics and legal risk](#10-ethics-consent-and-legal-risk) · [Checklist](#11-evidence-checklist)

---

## 1. Principles

1. **Evidence before assertion.** A claim is not ready because it sounds right or because a search
   result agrees. It is ready when a consulted source supports it at a precise locator.
2. **A source is not a vibe.** Judge the particular document, its provenance, its context, and its
   limits. A prestigious domain does not verify a sentence.
3. **Primary evidence for what was said or counted; scholarship for interpretation and context.** A
   primary source can establish that someone made a claim without establishing that the claim was
   true.
4. **Distinguish discovery, reading, and verification.** `discovered` means a lead exists. `read`
   means the text was consulted. `verified for this claim` means the exact passage supports the
   sentence. Only the last supports a checked assertion.
5. **Do not invent.** Never invent an author, title, URL, page number, quotation, access date,
   dataset, or verification result. A link that opens is not proof that its contents support the
   sentence.
6. **Keep the evidence trail reader-facing.** The note must take the reader to the citation and its
   locator, not merely to a source key that requires a second lookup.

---

## 2. Source hierarchy

Use sources in this order. Record why a lower tier was necessary.

1. **Primary records and official data.** Statutes, treaties, census returns, agency reports, court
   records, military records, election canvasses, archival maps, contemporary newspapers, letters,
   diaries, and speeches. These establish what a document said, what a record counted, or what an
   actor claimed.
2. **Authoritative compilations and scholarly editions.** Documentary editions, statistical
   compendia, historical atlases, curated datasets, and peer-reviewed reference works. These
   establish series, boundaries, and texts with documented transformations.
3. **Scholarly monographs and articles.** These establish interpretation, context, and the limits of
   the data. They do not replace the underlying record for a number or a quotation.
4. **Reference works and finding aids.** Encyclopedias, bibliographies, library catalogs, and
   subject guides. Use these to find sources, not to settle a contested claim.
5. **Commercial aggregators and general web summaries.** Use only when the underlying source is
   inaccessible or the aggregation is itself the evidence. Cite the aggregator and, where possible,
   the upstream series.

### Preferred sources

- Accessible, stable, document-specific URLs from archives, libraries, museums, government
  repositories, scholarly publishers, and reputable research organizations.
- Digitized editions and open scholarly texts where the edition and locator are clear.
- Print or restricted sources only when actually consulted. Identify the edition and locator, and
  state the access limitation.

### What a source can and cannot establish

| Source type                   | Can establish                                                | Cannot establish by itself                                                         |
| ----------------------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| **Statute or treaty**         | The text in force, its stated terms, its date                | How it was enforced, how it was understood, whether it achieved its purpose        |
| **Census or official series** | What the record counted, under its definitions               | That the categories are natural, complete, or comparable across years              |
| **Contemporary newspaper**    | That a claim was published, and how it was framed            | That the claim was true                                                            |
| **Letter or diary**           | What the writer said to a particular reader                  | That the writer believed it, that it was typical, or that it happened as described |
| **Scholarly monograph**       | An interpretation and its evidence                           | That the interpretation is settled or that every cited source was read             |
| **Museum label or catalog**   | The object's identification and provenance as recorded       | The object's full history or the meaning it had for its makers                     |
| **Dataset**                   | Values under the dataset's definitions and collection method | That the definitions are neutral or that missing values are zero                   |

---

## 3. Reading and verification

### The workflow

1. **Discover.** Find candidate sources through bibliographies, catalogs, scholarly reviews, and
   search. A search result is a lead, not evidence.
2. **Read.** Open the actual source. Read enough context to understand the passage, not only the
   sentence that matched the query.
3. **Verify.** Identify the exact page, passage, document, table, dataset variable, or timestamp
   that supports the claim. Check the edition and the locator.
4. **Record.** Write the citation note in the manuscript's combined list. Include what the source
   supports and what it cannot establish.
5. **Check.** At Stage 7, reopen the source and compare it to the sentence again. A note written
   during research is not a substitute for the check.

### Corroboration

- Corroborate disputed, consequential, or surprising claims with independent evidence where
  possible.
- Repeated copies of one report are not independent sources. Trace the claim to its origin.
- A source that cites another source verifies what the citing source reports, not the unread
  original. Say “as cited in” and identify the intermediary.
- When sources disagree, state the disagreement and the range. Do not average incompatible estimates
  without explaining the method.

### What not to do

- Do not cite a book you have only seen described in a publisher's blurb, a review, or a search
  snippet as if you read it.
- Do not use an AI summary as a source. Use it to find a source, then read the source.
- Do not treat a catalog record as evidence that the object says what you need it to say.
- Do not treat a dataset's availability as proof that its categories are valid for the book's
  argument.

---

## 4. Citation notes

### One combined list

All source citations, explanatory notes, scholarly qualifications, and working editorial questions
use the same named-footnote system and appear in one list at the end of the manuscript unit. Do not
split a unit's citations into a separate `## Sources`, `## References`, or bibliography list. A
citation note can also explain uncertainty; there is no need for two notes for one evidentiary
problem. A dedicated back-matter works list (`back/NN-bibliography.md`, `NN-references.md`, or
`NN-further-reading.md`) is a reader's guide, not a substitute for the unit's citation notes.

### Named references

- Use descriptive named references such as `[^ch01-migration-evidence]` or
  `[^ch01-white-sands-study]`, not numbered keys such as `[^1]`.
- Prefix keys with the unit: `intro-`, `ch01-`, `ch12-`, `app-a-`, `app-b-`.
- Give each key exactly one definition and at least one reference.
- Place the reference immediately after the assertion, quotation, statistic, or caption it supports.
- Reuse a key when the same source passage and the same qualification support more than one
  occurrence. If another claim needs a different page, passage, version, or qualification, create a
  distinct descriptive key rather than silently changing what the existing note supports.
- Do not use “ibid.”, hard-coded note numbers, or footnote references nested inside note
  definitions.
- After the closing block, place all definitions together at the very end of the file as plain
  Markdown footnote definitions. Do not add a manual heading, bullets, or numbering; separate
  definitions with blank lines and indent continuation paragraphs when needed. Leave note numbering
  and any rendered heading to the build.

### Required fields

The first full citation of each work or version includes:

1. **Author or responsible institution.**
2. **Exact title**, formatted by type.
3. **Original date and publication or hosting institution.**
4. **Edition, translator or editor, document or collection identifier, and other bibliographic
   details** needed to identify the version actually used.
5. **A direct URL or DOI** to the consulted text or data, and the date actually accessed. For an
   offline source, give its full print or archive locator and state that it was consulted offline;
   do not invent a URL.
6. **The exact page, passage, document, table, dataset variables, or timestamp** supporting the
   attached claim. An entire website or a book title without a usable locator is insufficient.
7. **Used for:** a concise description of the specific claim, quotation, epigraph, dataset, or
   visual supported, with section or visual IDs where useful. “Background” or “general reference”
   alone is inadequate.
8. **Limitations:** conflicting versions, uncertain attribution, translation issues, incomplete
   data, or restricted access.

Each shortened citation still needs its own precise locator, a clear “Used for” description, and any
qualification particular to that claim. A note citing several sources must distinguish their
contributions.

### Template

Use the following as a structural template only. Bracketed fields and the example URL are
placeholders, not real citations.

```markdown
[A claim supported by a consulted source].[^ch01-study]

[An unresolved question about the claim's context].[^ch01-context-check]

[Another claim supported by the same passage and qualification].[^ch01-study]

[A claim supported by a different page of that work].[^ch01-study-dating]

[^ch01-study]:
    [Author or institution], [title formatted by type], [date; edition/publication details], [exact
    locator]. [Consulted text](https://example.org/replace-with-source). Accessed [actual date].
    Used for: §2.1, [specific claims supported]. Limitations: [if applicable].

[^ch01-context-check]:
    Editorial check — [specific unresolved question and the evidence needed to resolve it].

[^ch01-study-dating]:
    [Author], [short title], [different exact locator]. Used for: §3.2, [specific dating claim].
    [Any qualification particular to this claim].
```

### Shortened citations

- Give the first citation of a work or version in the unit its full details.
- Later notes may use author, short title, and the new exact locator if the full citation is
  unambiguous within that unit.
- If the first full citation is removed or moved later, promote the earliest remaining citation so
  the details are not lost.
- Do not use a shortened citation that could refer to two works in the same unit.

### Further reading

Further reading is a selective, annotated reader's guide, not a second citation ledger or a
substitute for citation notes. A work may appear there as a recommendation and also be cited in a
footnote. Further reading does not need a “Used for” annotation unless it makes a factual claim.

### What not to do

- Do not add a separate `## Sources` or `## References` heading. The checker reports
  `separate-sources`.
- Do not leave a citation note with a URL but no “Used for” annotation. The checker reports
  `note-used-for`.
- Do not use a numeric key. The checker reports `note-numeric-key`.
- Do not define the same key twice. The checker reports `note-duplicate-definition`.
- Do not reference a key with no definition. The checker reports `note-missing-definition`.
- Do not leave a definition unreferenced. The checker reports `note-unused-definition`.
- Do not put content after the definitions. The checker reports `content-after-notes`.

---

## 5. Quotations

- Quote exactly from the consulted edition. Check spelling, capitalization, punctuation, and
  omissions character by character.
- Record a page or equivalent locator for every quotation, including epigraphs and appendix
  excerpts.
- Use square brackets for insertions: “the committee [members] voted”.
- Use a spaced ellipsis for omissions: “the committee … voted”.
- If you modernize or translate a passage, say so and identify the version or translator.
- Never silently repair the source. If the source has an error, reproduce it and explain in the
  note, or paraphrase and cite.
- Distinguish a quotation's words from a paraphrase. Do not put quotation marks around a paraphrase
  to make it sound authoritative.
- Check the quotation against the edition the note cites, not a different edition or a web excerpt
  that may have been modernized.

### Epigraphs and captions

- An epigraph is a quotation. It needs an attribution, a locator, and a citation note.
- A caption that quotes a document needs the same treatment.
- A visual's source line is not a citation note; if the visual reproduces a document or object, the
  evidence details belong in the note and the register.

---

## 6. Numbers

Statistics carry:

- The source series or table.
- The observation year or period.
- The unit and, where relevant, the currency.
- The population, denominator, or universe.
- The definition of any category that changed over time.
- The rounding and any calculations.
- The uncertainty, estimate, or range.
- The exact locator.

Rules:

- Do not combine incompatible estimates or change definitions without explanation.
- Do not treat a missing value as zero. Use `n.a.` for not available and `—` for not applicable in
  tables.
- State whether a percentage is a share of a total, a change in percentage points, or a percent
  change. They are not interchangeable.
- Supply per-capita comparisons where absolute figures would mislead.
- Inflation-adjusted money must name the price index and the base year.
- A chart or table that uses a series must point to the same source and definition as the prose.
- If the source revised a series, say which vintage the book uses and why.

---

## 7. Editorial notes

Use an editorial note for a specific unresolved question, a planned check, or a source that has been
discovered but not yet consulted. Editorial notes are tasks, not support.

```markdown
[An unresolved question about the claim's context].[^ch01-context-check]

[^ch01-context-check]:
    Editorial check — [specific unresolved question and the evidence needed to resolve it].
```

- Put the editorial note beside the claim or outline item it concerns, in the same combined list.
- Use `Editorial check —` at the start so the checker recognizes it as an editorial note.
- Resolve the note before calling the unit `checked`. If the question cannot be resolved, convert it
  into a permanent limitation in the prose and the note, or declare it as a blocker.
- Do not leave `discovered — not yet consulted` in a checked unit as if it were evidence. It is a
  task.
- Remove an editorial note only when its question is actually resolved. Retain the evidence
  citation.

---

## 8. Search and AI tools

- Search and fetch tools are for discovery and reading. They are not sources.
- A search snippet, an AI summary, or a generated answer may guide the next search. It does not
  verify a quotation, a page number, or a claim.
- Read the actual source before citing it. If the source is inaccessible, find an accessible
  authoritative edition or declare the check blocked.
- Record the consulted edition, locator, and actual access date in the note, not just in a tool
  transcript.
- Do not paste a tool transcript into the manuscript as evidence. Convert what you learned into a
  citation note that a reader can check.
- If a tool returns a paywall, a block, or an extraction failure, record the limitation and try
  another accessible edition. Do not claim to have read the inaccessible source.
- Do not use a generative model to invent a source, a quotation, a page number, or a dataset value.
  If you cannot verify it, do not print it.

---

## 9. Access failures

- If a page blocks automated access, try the publisher, the archive, a library copy, or a different
  edition.
- If a PDF does not extract, consult the page image or another edition. Record that the text layer
  failed.
- If a source is behind a paywall or available only in print, state the limitation in the note. A
  citation to an unread source is not a check.
- If a source has disappeared, cite an archived copy with the archive URL and date, or mark the
  original URL inactive.
- If an edition is uncertain, say which edition was used and what remains uncertain.
- Record access failures in `status.md` or the data checks so they are not lost.

---

## 10. Ethics, consent, and legal risk

Copyright clearance is not the same as ethical or legal clearance to publish. A document can be in
the public domain and still contain private information; a quotation can be accurate and still
defame; a life story can be authorized and still harm a family.

### Consent and interviews

- **Informed consent.** Explain the project, the audience, the likely publication, the risks, and
  the person's right to withdraw. Record the consent; do not rely on a conversational yes.
- **Specific consent.** Consent to an interview is not consent to publish a photograph, a medical
  detail, or a private message. Ask separately for each use.
- **Ongoing consent.** A subject may withdraw before publication. Decide in advance what happens to
  material already woven into the argument; do not promise a veto you cannot honor.
- **Vulnerable people.** Minors, people with cognitive impairments, prisoners, refugees, and people
  in dependent relationships need extra protection and, where applicable, a guardian or ethics
  review.
- **Power.** A subject who depends on the author for employment, housing, immigration help, or care
  cannot freely refuse. Say how the relationship was managed.
- **Oral history.** Use a release or deed that states the archive, the permitted uses, the credit,
  and any restrictions. Return the transcript or recording for correction where the agreement
  provides it. An oral history is testimony, not a verified fact; corroborate what the argument
  needs.

### Privacy and anonymization

- Collect only what the argument needs. A vivid detail that identifies a private person is not worth
  the harm.
- Anonymize at the level the promise requires: names, places, occupations, dates, relationships, and
  combinations of details can all identify.
- Do not promise anonymity you cannot keep. A distinctive story in a small community may be
  identifiable even without a name.
- Distinguish a public figure's public conduct from a private person's private life. Newsworthiness
  is an argument, not a label.
- Do not publish addresses, account numbers, credentials, health records, immigration status, or
  images of children without a clear basis.
- Store consent forms, recordings, and identifying keys in a private folder outside the repository.
  Record only the status and the access route in the project record.

### Libel, privacy, and live cases

- **Libel** turns on jurisdiction, publication, identification, defamatory meaning, falsity, and
  fault. A true statement can still be actionable if it implies something false, and a quotation can
  defame even when accurately reported.
- **Right of reply.** Give the person or institution a fair opportunity to respond to the specific
  allegation, with enough detail to answer. Record the request, the deadline, and the response. If
  no response arrives, say so.
- **Live cases.** Do not publish material that prejudges a criminal trial, identifies a protected
  complainant, or violates a reporting restriction. Legal rules differ by country and change; get
  current local advice.
- **True crime.** The accused is presumed innocent until convicted. Victims and families are not
  characters. Avoid gratuitous detail, copycat risk, and the disclosure of a survivor's identity.
- **Legal review.** A book that makes allegations against named people or organizations needs a
  legal read before publication. Record the reviewer, the date, and the passages reviewed. This is
  not legal advice; it is a production gate.
- **Corrections.** Keep a route for corrections and takedowns after publication. A correction is not
  an admission that the whole book is false.

### Community and cultural material

- Community-held knowledge, sacred material, and Indigenous protocols need community authorization
  and review, not only a copyright check. See [visuals §8](visuals.md#8-rights-and-provenance).
- Do not publish a ceremony, a site, a name, or a story that the community has not authorized.
  “Publicly available” is not the same as “appropriate to publish.”
- Record the review and the conditions. Do not claim endorsement that was not given.

### What the note must show

A reader-facing note does not need the consent form, but the project record must show that consent,
anonymization, right of reply, and legal review were handled. When a condition limits what the book
can say, state the limitation in the prose or the note rather than silently omitting the evidence.

---

## 11. Evidence checklist

- [ ] Every factual assertion is traceable to a consulted source through a named citation note.
- [ ] Each note has a full identification at first use, an exact locator, and a “Used for”
      annotation.
- [ ] Shortened citations have their own locator and qualification.
- [ ] Quotations match the identified edition character by character; insertions and omissions are
      marked.
- [ ] Numbers have a source, year, unit, denominator, rounding, and calculation where needed.
- [ ] Disputed claims state the disagreement and the range; rival explanations are stated fairly.
- [ ] Access problems and uncertainty are explicit.
- [ ] Consent, anonymization, right of reply, and legal review are recorded where the book uses
      human subjects or makes allegations.
- [ ] Private identifiers and consent records are outside the repository.
- [ ] No invented scene detail, unread-source attribution, or unsupported correction remains.
- [ ] Editorial notes are resolved or declared as blockers.
- [ ] One combined note list per unit; no separate Sources or References heading inside a chapter or
      appendix. A dedicated back-matter works list is not a citation list.
- [ ] Every key has exactly one definition and at least one reference.
- [ ] The checker passes, or every remaining finding is declared as a blocker.
