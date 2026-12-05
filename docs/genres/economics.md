# Economics Conventions

**Purpose.** Define the conventions for an economics book: the modules a chapter uses, the standards
for statistical and causal evidence, the treatment of models and welfare, and the failures that turn
a measurable association into a law.

**Audience.** The author, editor, and fact-checker of an economics book.

**Use this when.** The book's dominant genre is economics, or a chapter makes a claim about markets,
prices, incentives, growth, inequality, or policy. For the generic book architecture, see
[book design](../book-design.md). For citation format, see [evidence](../evidence.md).

**Related documents.** [Book design](../book-design.md) · [Sizing](../sizing.md) ·
[Evidence](../evidence.md) · [House style](../style.md) · [Visuals](../visuals.md) ·
[Writing process](../writing-process.md) · [Genre index](README.md). To add another genre, see
[book design §10](../book-design.md#10-genre-conventions) and
[AGENTS §13](../../AGENTS.md#13-adding-a-genre-document).

**Contents.** [Commitments](#1-core-commitments) · [Chapter modules](#2-required-chapter-modules) ·
[Evidence](#3-evidence-and-inference) · [Narrative](#4-narrative-conventions) ·
[Terms and models](#5-terms-and-models) · [Numbers](#6-numbers-and-vintages) · [Visuals](#7-visuals)
· [Pitfalls](#8-common-pitfalls) · [Checklist](#9-economics-checklist)

---

## 1. Core commitments

An economics book in this template explains how resources, incentives, and institutions produce
outcomes, for a defined audience, with magnitudes, mechanisms, and evidence the reader can check.

1. **Scarcity and tradeoffs.** Every choice has an opportunity cost. The book says who gains, who
   loses, and over what horizon.
2. **Models as arguments.** A model states its agents, objectives, constraints, information, timing,
   and equilibrium. The assumptions are part of the claim.
3. **Identification.** A causal claim needs a credible counterfactual. Correlation, a plausible
   story, and a regression are not enough.
4. **Magnitudes.** The book reports effect sizes, elasticities, costs, and welfare changes, not only
   signs and significance.
5. **Distribution.** Aggregate effects hide winners and losers. Incidence and heterogeneity are part
   of the result.
6. **Positive and normative.** Explanation and policy preference are separate. A recommendation
   states its welfare criterion and its value premises.
7. **Evidence hierarchy.** Experiments, natural experiments, panel data, and calibrated models carry
   different warrants. The book says which it is using and why.
8. **Uncertainty and revision.** Data are revised, forecasts are uncertain, and models are
   approximations. The book gives ranges and vintages.
9. **History and institutions.** Markets are embedded in institutions and history. There are no
   universal economic laws independent of context.

---

## 2. Required chapter modules

An economics chapter in this template uses the following modules from
[book design](../book-design.md#3-chapter-architecture):

| Module                      | Requirement                                    | Economics-specific rule                                                                                                                                                                   |
| --------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Title**                   | Required                                       | Name the market, policy, puzzle, or mechanism. A period and region are optional.                                                                                                          |
| **Epigraphs**               | Required, normally two to four                 | Choose economists or commentators who disagree productively. Attribute, date, and cite each.                                                                                              |
| **Opening**                 | Required                                       | A price, market, policy, dataset, or puzzle of 250–400 words. End with the chapter's guiding question. Do not invent a trader's or household's thoughts.                                  |
| **Framing**                 | Required                                       | State the period, region, model, data, identification strategy, and limits. Define the market and the agents.                                                                             |
| **Roadmap**                 | Required                                       | Match the actual numbered sections.                                                                                                                                                       |
| **Numbered sections**       | Required                                       | Usually `## 1.` through `## 6.` or `## 7.`, with `### N.M` subsections. Open each section with its claim.                                                                                 |
| **Feature box**             | Required                                       | A 150–250-word explanation of a dataset, identification strategy, or model. Lead with **The data.** or **The model.**                                                                     |
| **Visuals and tables**      | Recommended                                    | Use a time series, scatterplot, map, or table where it carries the argument. Every promised item must exist.                                                                              |
| **Debate**                  | Required                                       | The last numbered section, with four subsections: what is settled; what is open; the methodological lesson; the map of positions. Include the main schools, not only two political camps. |
| **Implications**            | Required                                       | About 200–300 words on what follows for policy or welfare. State the normative premise and the incidence.                                                                                 |
| **Optional threads**        | Optional                                       | At most three short notes on history, distribution, or distant chapter connections.                                                                                                       |
| **Summary**                 | Required                                       | One bullet per major claim already argued. No new evidence.                                                                                                                               |
| **Study questions**         | Required                                       | Eight to twelve analytical questions. Include a data-interpretation task, a model critique, and a policy-evaluation task.                                                                 |
| **Further reading**         | Required                                       | A selective, tiered, annotated guide: textbooks, monographs, papers, and data sources. Give the edition and two sentences on each work's value and limits.                                |
| **Closing note and bridge** | Required in a continuous narrative             | The closing note reflects on what the chapter established; the bridge names the next chapter's opening. The final chapter has no bridge.                                                  |
| **Notes**                   | Required when the chapter makes sourced claims | One combined list at the end of the file.                                                                                                                                                 |

An economics book may omit a module only if the outline records why. A chapter that omits the
debate, the implications, or the study questions is not an economics chapter in this system unless
the book's genre document says otherwise.

---

## 3. Evidence and inference

### Official statistics

- Give the agency, series name, definition, unit, coverage, and vintage. A revised series is not the
  same evidence as the original release.
- Distinguish a level from a growth rate, a flow from a stock, and a total from a per-capita
  measure.
- State whether a series is seasonally adjusted and whether it is nominal or real.
- For cross-country comparisons, state the exchange rate or PPP conversion and the base year.
- A statistical release is a source, not an explanation. The chapter still needs a mechanism.

### Microdata and surveys

- Give the sample, weights, coverage, and collection method. A survey of one region is not a
  national population.
- Distinguish the unit of observation: individual, household, firm, transaction, or country.
- For panel data, state the attrition and the fixed effects.
- For administrative data, state the program's inclusion rules and the possibility that the data
  measure the program rather than the phenomenon.
- Do not publish identifying information. Follow the data's license and privacy terms.

### Experiments and natural experiments

- For a randomized trial, give the randomization, compliance, attrition, pre-registration, and
  outcome definitions.
- For a natural experiment, state the instrument or discontinuity, the exclusion restriction, and
  the parallel-trends or continuity assumption.
- For difference-in-differences, state the treatment group, the comparison group, and the pre-trend
  evidence.
- For matching or regression adjustment, state the selection-on-observables assumption and the
  balance checks.
- A credible design estimates a local effect for a particular population. Do not generalize without
  an external-validity argument.
- Distinguish statistical significance from economic significance. A precise zero can be a finding;
  a noisy positive is not a law.

### Models

- State the model's agents, preferences, technology, constraints, information, timing, and
  equilibrium concept.
- Say what the model is for: prediction, explanation, comparative statics, or a counterfactual.
- Calibration is not estimation. Give the calibration targets and the sensitivity.
- A model's result is a conditional claim: if the assumptions hold, then the conclusion follows. Do
  not present it as a description of the world.
- Accounting identities are not behavioral laws. GDP = C + I + G + NX does not explain why
  consumption rises.
- State the welfare criterion: Pareto, utilitarian, compensations, or another. Distribution matters
  to the evaluation.

### History and institutions

- Give the historical series' definition, boundaries, and price basis. A nineteenth-century wage
  series and a modern one may not be comparable.
- State the institutional context: property rights, contract enforcement, regulation, informality,
  and the fiscal capacity of the state.
- Do not assume that a policy's stated purpose is its effect, or that a correlation observed in one
  institutional setting travels to another.
- For policy evaluation, distinguish the direct effect, the fiscal cost, and the general-equilibrium
  effect.

---

## 4. Narrative conventions

- **Tense.** Use the present for models and mechanisms, and the past for events, policies, and data.
- **Agents.** Name households, firms, workers, consumers, investors, and governments. Do not write
  “the market” as a person with intentions.
- **“On the one hand.”** Present the strongest case for the alternative, then state the net
  assessment. Do not use balance as a substitute for a conclusion.
- **No “economic law”.** Say “model”, “mechanism”, “regularity”, or “finding” as appropriate.
- **No “rational” without a definition.** Rationality in economics is a model assumption, not a
  compliment.
- **No “efficient” without a criterion.** Pareto efficiency, productive efficiency, and
  informational efficiency are different claims.
- **No free-market or interventionist default.** The book argues the case; it does not assume it.
- **No number without a unit.** Dollars, euros, percentages, percentage points, and index points are
  not interchangeable.
- **No forecast as fact.** Label the model, the baseline, and the interval.

### Openings and bridges

- The opening should present a specific price, policy, dataset, or puzzle. A panorama of “the global
  economy” is not an opening.
- The bridge should name the next chapter's market or question.
- The final chapter ends with what the book has shown about the economy and what remains uncertain,
  not with a policy manifesto.

---

## 5. Terms and models

### Terms

- Define at first use: “market”, “equilibrium”, “elasticity”, “efficiency”, “welfare”,
  “externality”, “public good”, “moral hazard”, “adverse selection”, “rent”, “incidence”.
- Distinguish positive and normative uses of “welfare”. Welfare economics is not a policy
  preference.
- Distinguish “demand” from “quantity demanded”, and a shift in a curve from a movement along it.
- Distinguish “money” from “income” from “wealth”.
- Distinguish “debt” from “deficit”, and a stock from a flow.
- Name the school or framework when a term is contested: neoclassical, Keynesian, institutionalist,
  behavioral, Marxian.

### Models

- Write the model's setup before the result. A reader should be able to see what is assumed.
- Use a notation table when the model is formal. Define every symbol and parameter.
- State the equilibrium concept and the timing. A simultaneous-move equilibrium is not a sequence of
  decisions.
- Give the comparative statics and the intuition. A sign is not an explanation.
- State the model's limits: what it abstracts from and what that abstraction costs.
- Do not present a reduced-form estimate as a structural parameter, or a structural parameter as a
  reduced-form effect.

### Policy and welfare

- State the policy, the counterfactual, the affected population, and the time horizon.
- Distinguish the direct fiscal cost from the opportunity cost and the general-equilibrium cost.
- Identify the incidence: who pays, who receives, and how the burden changes with behavior.
- State the welfare criterion and the distributional weights. A cost–benefit analysis with unstated
  weights is incomplete.
- Distinguish efficiency from equity. A policy can improve one and worsen the other.
- Do not infer a policy recommendation from a positive finding without the normative premise.

---

## 6. Numbers and vintages

- Give the unit, currency, year, and price basis for every monetary figure. State whether it is
  nominal or real, and name the deflator and base year.
- Convert currencies with a stated exchange rate or PPP conversion. Do not mix them in one
  comparison.
- Give per-capita figures where totals would mislead, and state the population denominator.
- Distinguish a percentage change from a percentage-point change. A rise from 2% to 3% is one point
  and a 50% increase.
- For growth, give the period, the compounding convention, and whether it is annualized.
- For elasticities, give the units, the margin, the population, and the time horizon. An elasticity
  is not a universal constant.
- For index numbers, give the base, the weights, and the chain-linking method.
- For inequality, give the measure, the unit, and whether it is pre- or post-tax and transfer.
- For forecasts, give the model, the baseline, the interval, and the forecast date. A forecast is
  not a data point.
- For data revisions, give the vintage. Do not combine a current series with an older one without
  saying so.
- Round for readability but keep the digits that carry the argument.

---

## 7. Visuals

Economics visuals are arguments about magnitude, time, and distribution.

- **Time series** need a date axis, a unit, a source, and a note on breaks or revisions. An index
  chart needs its base year.
- **Line charts** should not truncate the vertical axis without a clear warning. A truncated axis
  can make a small change look dramatic.
- **Bar charts** start at zero unless the truncation is marked and justified.
- **Scatterplots** need a note on the fit, the sample, and the possibility of confounding. A
  regression line is not a causal claim.
- **Log scales** must be labeled. They are appropriate for growth and orders of magnitude, not for
  hiding a comparison.
- **Maps** need a date, a definition, and a source. A choropleth of levels should be distinguished
  from one of changes.
- **Dual axes** are easy to misuse. Label both axes and explain the relationship, or use two panels.
- **Tables** need units, a source line, and notes on definitions and missing values.
- **Color** must not carry the only distinction. Test in grayscale.
- **No AI-generated data charts** presented as evidence. Use deterministic plotting.
- **Every visual** needs a register row, a caption, a source line, alt text, and a rights basis.
  Follow [visuals](../visuals.md).

---

## 8. Common pitfalls

| Pitfall                            | What it looks like                                     | Fix                                                                         |
| ---------------------------------- | ------------------------------------------------------ | --------------------------------------------------------------------------- |
| **Correlation as causation**       | An association is reported as an effect.               | State the identification strategy and its assumptions, or weaken the claim. |
| **Fallacy of composition**         | What is true for one agent is assumed for all.         | State the aggregation and the general-equilibrium effect.                   |
| **Post hoc**                       | A later outcome is attributed to an earlier policy.    | Give the counterfactual and the comparison.                                 |
| **Ceteris paribus abuse**          | A model result is applied while other things change.   | State what is held fixed and whether that is credible.                      |
| **Distribution ignored**           | An average gain is reported without losers.            | Give incidence and heterogeneity.                                           |
| **Cherry-picked period**           | The start or end date selects the result.              | Show the full series and justify the window.                                |
| **Spurious correlation**           | Two trending series are correlated.                    | Detrend, use a plausible mechanism, or drop the claim.                      |
| **Extrapolation**                  | A local estimate is generalized to another population. | State the scope and the external-validity argument.                         |
| **Accounting identity as law**     | An identity is treated as a causal explanation.        | Separate the identity from the behavior.                                    |
| **Normative smuggled as positive** | A policy preference is presented as a finding.         | State the welfare criterion and the value premise.                          |
| **GDP as welfare**                 | Output is treated as well-being.                       | Use the measure that matches the claim; state what GDP omits.               |
| **Forecast as fact**               | A projection is printed without uncertainty.           | Give the model, baseline, and interval.                                     |
| **Real/nominal confusion**         | Nominal and real series are compared.                  | Deflate to a common base and say which.                                     |
| **Base-year confusion**            | Index series with different bases are compared.        | Rebase or state the difference.                                             |
| **Survivorship bias**              | Only surviving firms or successful cases are studied.  | Include exits and failures.                                                 |
| **“Efficient markets”**            | A market is called efficient without a criterion.      | Specify the information set and the efficiency concept.                     |

---

## 9. Economics checklist

- [ ] The chapter states the market, agents, period, region, and model.
- [ ] The opening is documented; no invented trader, worker, or household scene.
- [ ] Positive explanation and normative recommendation are separated.
- [ ] The model's assumptions, timing, and equilibrium concept are stated.
- [ ] Causal claims state an identification strategy and its assumptions.
- [ ] Effect sizes, elasticities, and costs are reported, not only signs.
- [ ] Distributional incidence and heterogeneity are part of the result.
- [ ] Monetary figures give the currency, year, and real or nominal basis.
- [ ] Data give the agency, series, definition, and vintage.
- [ ] Forecasts give the model, baseline, and interval.
- [ ] The debate section represents the main schools fairly.
- [ ] Implications state the welfare criterion and the value premises.
- [ ] Study questions include data interpretation, model critique, and policy evaluation.
- [ ] Further reading is selective, annotated, and bibliographically verified.
- [ ] Charts have axes, units, sources, and a warning for truncated or log scales.
- [ ] Every promised visual or table exists and is registered.
- [ ] The combined note list is complete and the checker passes.
