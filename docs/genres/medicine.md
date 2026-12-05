# Medicine Conventions

**Purpose.** Define the conventions for a medicine book: the modules a chapter uses, the standards
for clinical and public-health evidence, the treatment of diagnosis, treatment, and uncertainty, and
the failures that turn medicine into miracle stories or individual medical advice.

**Audience.** The author, editor, and fact-checker of a medicine book.

**Use this when.** The book’s dominant genre is medicine, or a chapter makes a claim about a
disease, diagnosis, treatment, prognosis, prevention, or health system. For the generic book
architecture, see [book design](../book-design.md). For citation format, see
[evidence](../evidence.md). For the underlying biology, see [science](science.md); for mental
health, see [psychology](psychology.md).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-clinical-reasoning) · [Narrative](#4-narrative-conventions) ·
[Terms and measures](#5-terms-measures-and-practice) · [Numbers](#6-numbers-and-risk) ·
[Visuals](#7-visuals) · [Pitfalls](#8-common-pitfalls) · [Checklist](#9-medicine-checklist)

---

## 1. Core commitments

A medicine book in this template explains what is known about health, disease, and care, how it is
known, and where the evidence stops, for a defined audience.

1. **Question type.** Etiology, diagnosis, treatment, prognosis, screening, and health services need
   different designs. The book names the question before it names the study.
2. **Evidence and certainty.** Study design, risk of bias, directness, and precision determine what
   a result supports. A guideline is a judgment about evidence, not a result in itself.
3. **Benefit and harm.** Every treatment claim includes absolute effects, adverse effects, and the
   time horizon. A benefit without a harm profile is incomplete.
4. **Probability.** Diagnosis and screening are probabilistic. Give the pre-test probability, the
   test’s sensitivity and specificity, and the predictive values for the relevant population.
5. **Population and setting.** Trial participants are not all patients. State eligibility, setting,
   age, comorbidity, and equity.
6. **Clinical and public health.** Individual care and population prevention use different
   denominators, ethics, and evidence. Do not slide between them.
7. **Ethics.** Consent, confidentiality, vulnerable people, conflicts of interest, and access to
   care are part of the subject.
8. **Not medical advice.** The book explains evidence for its audience; it does not diagnose or
   prescribe for a reader. The Introduction says so and names where readers can seek care.
9. **Change and uncertainty.** Evidence, guidelines, and practice change. State the version, the
   date, and the research cutoff.

---

## 2. Required chapter modules

A medicine chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                      | Requirement                                    | Medicine-specific rule                                                                                                                                                                             |
| --------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Title**                   | Required                                       | Name the condition, intervention, clinical problem, or health-system question. A population or period is optional.                                                                                 |
| **Epigraphs**               | Recommended, normally two to four              | A clinician, a patient with consent, a critic, or a historical voice can frame the problem. Attribute and cite each; do not use a patient quotation as evidence for a treatment.                   |
| **Opening**                 | Required                                       | A documented clinical encounter, trial, outbreak, or case of 250–400 words. End with the chapter’s guiding question. Do not invent a patient, a consultation, or a clinician’s thoughts.           |
| **Framing**                 | Required                                       | State the population, setting, period, question type, and evidentiary limits. Define the condition, the outcome, and the level of analysis.                                                        |
| **Roadmap**                 | Required                                       | Match the actual numbered sections.                                                                                                                                                                |
| **Numbered sections**       | Required                                       | Usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. Open each section with its claim.                                                                                          |
| **Feature box**             | Required                                       | A 150–250-word close reading of a trial, a guideline, a diagnostic test, or a clinical record. Lead with **The trial.** or **The guideline.**                                                      |
| **Visuals and tables**      | Required where data carry the argument         | Use a forest plot, survival curve, diagnostic flow, or table of benefits and harms that the prose cites. Every promised item must exist.                                                           |
| **Debate**                  | Required                                       | The last numbered section, with four subsections: what is settled; what is open; the clinical and methodological lesson; the map of positions. Separate an evidence dispute from a values dispute. |
| **Implications**            | Required                                       | About 200–300 words for patients, clinicians, or policy. Do not give individualized diagnosis or treatment advice; state the evidence level and the population.                                    |
| **Optional threads**        | Optional                                       | At most three short notes on access, implementation, or distant chapter connections.                                                                                                               |
| **Summary**                 | Required                                       | One bullet per major claim already argued. No new evidence.                                                                                                                                        |
| **Study questions**         | Required                                       | Eight to twelve analytical questions. Include a critical-appraisal task, a diagnostic-reasoning task, an ethics question, and an application to a case.                                            |
| **Further reading**         | Required                                       | A selective, tiered, annotated guide: guidelines, systematic reviews, primary trials, and histories. Give the edition or date and two sentences on each work’s value and limits.                   |
| **Closing note and bridge** | Required in a continuous narrative             | The closing note reflects on what the chapter established; the bridge names the next chapter’s opening. The final chapter has no bridge.                                                           |
| **Notes**                   | Required when the chapter makes sourced claims | One combined list at the end of the file.                                                                                                                                                          |

A medicine book may omit a module only if the outline records why. A chapter that omits the debate,
the implications, or the study questions is not a medicine chapter in this system unless the book’s
genre document says otherwise.

---

## 3. Evidence and clinical reasoning

### Questions and designs

- For treatment, use randomized controlled trials and systematic reviews where they exist and fit
  the question. Use observational studies for long-term, rare, or delayed harms, and state their
  confounding.
- For diagnosis, use a cross-sectional accuracy study with consecutive patients, a stated reference
  standard, and blinded assessment.
- For prognosis, use a cohort with adequate follow-up and reported attrition.
- For etiology, use cohort, case–control, natural-experiment, or genetic designs, and state the
  identification strategy.
- For screening, use trials with mortality or morbidity outcomes. Address lead-time bias,
  length-time bias, and overdiagnosis.
- For health services, use interrupted time series, difference-in-differences, or qualitative
  designs where they fit the question.

### Appraisal

- Assess risk of bias: randomization, allocation concealment, blinding, attrition, selective
  reporting, and conflicts of interest.
- Use a stated certainty framework, such as GRADE (Grading of Recommendations Assessment,
  Development and Evaluation), and report the reasons for downgrading or upgrading.
- Assess consistency, directness, precision, and publication bias.
- Distinguish a surrogate outcome from a patient-important outcome. A change in a biomarker is not
  automatically a benefit.
- For composite endpoints, report the components. A composite can hide a null result in its largest
  component.
- Distinguish prespecified subgroup analyses from exploratory ones. Do not report a subgroup finding
  as the trial’s result.
- For non-inferiority trials, give the margin and the rationale. A superiority trial that fails to
  show a difference does not establish equivalence.

### Diagnosis and risk

- Give sensitivity, specificity, predictive values, and likelihood ratios. Predictive values depend
  on prevalence.
- Report the reference standard and its limits. A test compared with an imperfect standard inherits
  the standard’s errors.
- Discuss false positives, overdiagnosis, and incidental findings, especially in screening.
- Communicate risk with absolute numbers and natural frequencies. A relative risk without a baseline
  is not a patient’s risk.
- Give the number needed to treat and the number needed to harm, with the outcome and the time
  horizon.

### Treatment and guidelines

- Distinguish efficacy in a trial from effectiveness in routine practice.
- Distinguish regulatory approval, clinical guideline recommendation, coverage, and actual practice.
  They are different claims.
- For off-label use, state the evidence and the regulatory status.
- Give the guideline’s version, date, developer, and conflicts of interest. Guidelines disagree.
- Describe shared decision-making and adherence where they affect the outcome.
- Do not treat a mechanism as proof of clinical benefit.

### Ethics and evidence

- Obtain consent for patient stories and images. Disguise details that could identify a patient, and
  say what was changed.
- Follow research-ethics rules for vulnerable populations, including children, prisoners, pregnant
  people, and people who cannot consent.
- Report conflicts of interest, funding, and access barriers.
- Do not publish a patient’s identifying information to make a scene vivid.
- The book does not replace a clinician. It may explain how to evaluate a claim, not what a reader
  should do.

---

## 4. Narrative conventions

- **Tense.** Use the present for established medicine and the book’s explanation. Use the past for
  trials, outbreaks, and historical claims.
- **Calibrated verbs.** “Shows”, “suggests”, “is associated with”, and “is consistent with” are not
  interchangeable. Choose the verb the evidence supports.
- **No “miracle”, “breakthrough”, or “cure” without a definition.** Say what changed, for which
  patients, compared with what.
- **No “doctors say” or “studies show”.** Name the guideline, the trial, or the review.
- **People, not cases.** Write “a person with diabetes”, not “a diabetic”. Describe the person and
  the condition without reducing one to the other.
- **No invented patient.** Do not imagine symptoms, thoughts, or a consultation. Use a documented
  case or an explicit composite, labeled as such.
- **Distinguish disease, illness, diagnosis, symptom, and sign.** They are not synonyms.
- **No retrospective diagnosis at a distance.** Do not diagnose a historical person from letters or
  portraits.
- **No sensationalism.** Fear and hope are not evidence.
- **No advocacy disguised as evidence.** A policy preference needs a stated normative premise and a
  feasibility claim.
- **No “proven”.** Use “supported”, “consistent with”, or “established” with the scope.
- **Uncertainty is part of the finding.** Say what would change the conclusion.

### Openings and bridges

- The opening should present a specific trial, diagnosis, outbreak, or documented encounter. A
  panorama of “the modern patient” is not an opening.
- The bridge should name the next chapter’s condition, question, or level of analysis.
- The final chapter ends with what the evidence shows, what it does not, and what remains contested.

---

## 5. Terms, measures, and practice

### Terms

- Define at first use: disease, syndrome, condition, diagnosis, prognosis, screening, sensitivity,
  specificity, positive predictive value, negative predictive value, number needed to treat, number
  needed to harm, efficacy, effectiveness, superiority, non-inferiority, adverse event, side effect,
  comorbidity, incidence, prevalence, mortality, morbidity, quality-adjusted life year, standard of
  care, and off-label.
- Distinguish an adverse event from an adverse effect, and a side effect from a complication.
- Distinguish incidence from prevalence, and mortality from case fatality.
- Distinguish a screening test from a diagnostic test, and a risk factor from a cause.
- Name the diagnostic criteria and version. Criteria change between editions and across systems.

### Treatments and measures

- Give the drug’s generic name, the brand name where it matters, the dose, the route, the frequency,
  and the duration.
- Give the instrument, scale, or outcome measure and its range. A score without a range and a
  direction is unreadable.
- Give the minimal clinically important difference where one is established.
- State the time horizon for every benefit and harm. A one-year survival benefit is not a lifetime
  benefit.
- For surgical and procedural claims, state the operator, the setting, the learning curve, and the
  comparator.

### Units and conversions

- Use SI units and give the unit at every number. Convert conventional units and give the
  conversion.
- For blood pressure, glucose, lipids, and drug doses, state the unit and the reference range where
  it matters.
- For radiation, give the dose, the fractionation, and the unit.
- For costs, state the currency, the year, and the perspective.

### Dates and versions

- Give the guideline version, the trial registration, the publication date, and the date accessed.
- Distinguish the date of approval, the date of recommendation, and the date of implementation.
- State the research cutoff. Do not present a superseded guideline as current.

---

## 6. Numbers and risk

- Give the baseline risk, the absolute effect, and the relative effect. A relative risk without a
  baseline misleads.
- Give the number needed to treat and the number needed to harm with the outcome and the time
  horizon.
- Give sensitivity and specificity with the prevalence or the predictive values for the relevant
  population.
- For survival, distinguish median survival, five-year survival, and hazard ratio. Give the number
  at risk and the censoring.
- Distinguish all-cause from cause-specific mortality, and crude from age-standardized rates.
- Distinguish incidence from prevalence, and a point estimate from a period estimate.
- For quality-adjusted life years, give the utility source, the perspective, and the discount rate.
- For costs, give the currency, the year, the perspective, and whether the estimate is a charge, a
  cost, or a payment.
- Distinguish statistical significance from clinical importance. Give the minimal clinically
  important difference.
- Use confidence intervals. Do not present a point estimate as the whole result.
- Do not average incompatible populations, doses, or outcomes. Give the range and explain the
  difference.
- Round for the reader, not away from the uncertainty that changes the decision.

---

## 7. Visuals

Medicine visuals are evidence about risk, benefit, and biology.

- **Forest plots** need the effect measure, the confidence interval, the weight, and the
  heterogeneity statistic.
- **Survival curves** need the number at risk, the censoring, the follow-up, and the comparison.
- **Diagnostic flows** need the population, the test, the reference standard, and the base rate.
- **Anatomical diagrams** need a source, an orientation, a scale, and a distinction between
  observation and illustration.
- **Clinical photographs** need consent, disguise, a date, and a rights basis. Do not use a patient
  image as decoration.
- **Benefit-and-harm tables** give absolute events per 1,000 people, the time horizon, and the
  source.
- **No stock photographs of doctors, patients, or hospitals** as evidence. They are mood, not data.
- **No AI-generated medical images, scans, or patient photographs** presented as data. Label an
  illustration.
- **Color** must not carry the only distinction. Test the figure in grayscale.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                            | What it looks like                                      | Fix                                                                 |
| ---------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------- |
| **Miracle cure**                   | A single intervention is presented as a breakthrough.   | State the effect, the population, the comparator, and the harms.    |
| **Single-study hype**              | One trial becomes “medicine says”.                      | Give the trial, its size and limits, and the surrounding evidence.  |
| **Surrogate endpoint**             | A biomarker change is reported as a patient benefit.    | Report the patient-important outcome or label the surrogate.        |
| **Relative risk without baseline** | A risk ratio is printed without the absolute risk.      | Give the baseline, the absolute effect, and the time horizon.       |
| **Screening optimism**             | Detection is treated as benefit.                        | Address overdiagnosis, false positives, and the mortality outcome.  |
| **Test without prevalence**        | A sensitivity figure is treated as a diagnosis.         | Give the predictive values for the relevant population.             |
| **Guideline as law**               | A recommendation is presented as settled evidence.      | Give the guideline, its certainty, and the disagreements.           |
| **Approval as efficacy**           | Regulatory approval is treated as proof of benefit.     | Separate approval, guideline recommendation, and outcome evidence.  |
| **Off-label certainty**            | An unapproved use is described as standard.             | State the regulatory status and the evidence.                       |
| **Conflict omitted**               | Funding or interests are not disclosed.                 | Disclose relevant funding and interests.                            |
| **Anecdote as evidence**           | One patient’s outcome explains a treatment.             | Use the case to illustrate; give the trial or review for the claim. |
| **Retrospective diagnosis**        | A historical person is diagnosed from limited evidence. | Do not diagnose; describe the evidence and its limits.              |
| **Invented patient**               | A composite case is presented as a real encounter.      | Label the composite and say what was changed.                       |
| **Stigma**                         | A condition becomes a person’s identity or a metaphor.  | Use respectful language and describe the person and the condition.  |
| **Medical advice**                 | The book tells a reader what to do about symptoms.      | Explain the evidence and refer the reader to a clinician.           |
| **Statistical as clinical**        | A small statistical effect is called important.         | Give the minimal clinically important difference and the outcome.   |
| **Publication bias**               | Only positive trials are cited.                         | Mention the bias and cite the registered or systematic evidence.    |
| **Healthy-user bias**              | Observational benefit is attributed to the treatment.   | State the confounding and the design.                               |
| **Lead-time bias**                 | Earlier detection is counted as longer survival.        | Use mortality outcomes and adjust for lead time.                    |

---

## 9. Medicine checklist

- [ ] The chapter states the question type, population, setting, and time horizon.
- [ ] The opening is documented; no invented patient, consultation, or clinician’s thoughts.
- [ ] The design, sample, comparator, and outcome are described.
- [ ] Risk of bias, certainty, and publication bias are assessed.
- [ ] Benefits and harms are given as absolute effects with a time horizon.
- [ ] Diagnostic claims give sensitivity, specificity, and predictive values.
- [ ] Screening claims address overdiagnosis and lead-time bias.
- [ ] Guidelines are cited with version, date, and conflicts of interest.
- [ ] Approval, recommendation, coverage, and practice are distinguished.
- [ ] Statistical and clinical significance are distinguished.
- [ ] Consent, confidentiality, disguise, and vulnerable populations are addressed.
- [ ] The book does not give individualized diagnosis or treatment advice.
- [ ] Terms, units, doses, and diagnostic criteria are defined.
- [ ] The debate section separates evidence disputes from values disputes.
- [ ] Study questions include appraisal, diagnosis, ethics, and a case.
- [ ] Further reading is selective, annotated, and bibliographically verified.
- [ ] Figures give absolute risks, intervals, and numbers at risk.
- [ ] Every promised visual or table exists and is registered.
- [ ] The combined note list is complete and the checker passes.
