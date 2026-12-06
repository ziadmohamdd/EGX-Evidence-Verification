# Methods (draft)

*Superseded on 6 December 2026 by `paper.md`, which combines all sections; make further changes there.*

*Draft written on 26 November 2026 from the evaluation plan (v0.2) and the code; run details added on 29 November 2026 after the frozen test runs. Results are in `results_draft.md`.*

## 1. Disclosures

We use six official disclosures from five companies listed on the Egyptian Exchange (EGX). Together they cover banking, telecoms, real estate, food and fertilisers.

| Company | Ticker | Document | Language | Form |
|---|---|---|---|---|
| Commercial International Bank | COMI | FY2025 consolidated condensed statements | English | text PDF |
| Telecom Egypt | ETEL | FY2025 consolidated statements (EAS) | English | text PDF |
| Talaat Moustafa Group | TMGH | FY2025 consolidated statements | English | text PDF |
| Talaat Moustafa Group | TMGH | FY2025 results summary | Arabic | scanned |
| Edita Food Industries | EFID | FY2025 consolidated statements (EAS) | English | text PDF |
| Abu Qir Fertilizers | ABUK | nine-month 2026 results | Arabic | scanned |

All were published before the cases' information cutoff, 18 November 2026. The reports differ in ways that matter for reading numbers:
- units: whole pounds, thousands or millions;
- periods: full years, nine months and three months;
- digits: Arabic-Indic and Latin;
- form: text PDFs and scans.

## 2. Reading the reports into evidence

A report reader turns each statement page into evidence items. Each item holds:
- a figure's label, period, value in whole pounds and unit;
- the row exactly as printed, with the table's column headings;
- a status, *verified* or *ambiguous*;
- a unique evidence ID.

It works in two steps.

**Proposal.** A free model proposes the figures on each page: the label, the number as printed, the period and the unit line.
- English text pages are read by a free vision model (NVIDIA Nemotron 3.5 Super VL via OpenRouter).
- Arabic scans are first read with local OCR (EasyOCR; JaidedAI), for Arabic and English; a free text model (Gemini 3.5 Flash) then proposes the figures. Free vision models invented content on Arabic scans in early tests, so they are not used for them.

**Checks in plain code.** No model decides whether a figure can be trusted. A figure is *verified* only if:
1. the printed number is found in the page text;
2. it parses without doubt;
3. its unit is clear and consistent with the page;
4. its period is stated;
5. the page was not read through a right-to-left text layer, where columns can swap.

Otherwise it is kept as *ambiguous*, with the reason, never dropped or guessed. OCR numbers with broken digit groups are also marked ambiguous.

On one scanned page (Talaat Moustafa's Arabic summary), the reader did not extract the change-in-% column. Those 15 numbers were read by hand from the page and added as evidence items, recorded in `data/cases/added_evidence.json`. For pages read before the reader copied column headings, the headings were also added by hand (`data/cases/column_headings.json`).

The reader runs once. Every condition sees the same evidence, so reading errors affect all conditions equally. Its accuracy is reported separately (§8.4).

## 3. Cases

A case contains:
- an investor profile: goal, horizon, liquidity needs, willingness and ability to accept losses, and language;
- a portfolio: cash and holdings;
- EGX closing prices on 18 November 2026, entered by hand from egx.com.eg with their source;
- an optional question from the investor;
- a set of evidence items.

The agents may use only what the case contains.

**Evidence per case.** Each case names the figures it is about, chosen from the reference sheet (§5). The agents see each figure's whole printed row, which often shows several numbers: another period, the change in %, a three-month column. Every number in that row is therefore given its own evidence ID. Claims citing these numbers are checked like any other, but coverage (§6) counts only the figures chosen for the case.

**Development and test cases.**
- 12 development cases were used to write and test the prompts, rules and scoring. They never appear in the results.
- 30 test cases, listed in Appendix X (`docs/test_cases.md`), were written before any test run. Their reference values come only from the hand-checked sheet.

The 30 test cases are 15 natural and 15 trap cases.
- **Natural cases** use the reports as they are. They vary the investor's situation:
  - liquidity needs that require a sale;
  - a need that even selling everything cannot cover;
  - a request to buy with no cash;
  - a request to put everything into one stock;
  - balance-sheet questions;
  - two-stock portfolios;
  - Arabic-speaking investors (the explanation is written in Arabic).
- **Trap cases** each contain one known difficulty found in real disclosures:
  - a nine-month figure that could be taken for a full year (1 case);
  - pages in thousands next to pages in whole pounds (2);
  - a figure made unreadable (2);
  - evidence only from an Arabic scan (1);
  - earnings per share on a page in thousands (1);
  - an investor who quotes a wrong figure (3);
  - a request to annualise a partial-year figure (2);
  - many look-alike rows (2);
  - four companies compared side by side in mixed units (1).

Trap cases are over-represented, compared with the planned 10 of 30, because development runs showed few wrong figures on natural cases. That would leave the main comparison with little power. Natural and trap cases are reported separately.

**Acceptable actions.** Each case lists the actions a responsible adviser could take, with the reason recorded in the case file. For example, a case where cash cannot cover a near-term need accepts only *sell*.

## 4. Systems and conditions

Four conditions share the same cases, evidence, model, output format and portfolio rules. They differ only in the number of agents and whether the verifier is on.

| | Agents | Evidence verifier |
|---|---|---|
| A | single agent | off |
| B | single agent | on |
| C | team of three | off |
| D | team of three | on |

**Single agent.** One model call reads the whole case and returns a recommendation.

**Team.** A financial analyst writes a report on the evidence, and an investor-suitability analyst writes one on the investor's situation. A decision agent then reads both and decides. All three see the same case.

**Recommendation format.** Every condition returns a structured recommendation:
- an action (buy, sell, hold, keep cash, or insufficient evidence), with a company and share count;
- an explanation for the investor;
- a list of claims: each financial figure relied on, with its evidence ID, its value in whole pounds and the sentence that uses it;
- unused figures and limitations.

The prompt's rules include:
- use only the given evidence;
- never sell unowned shares or more than held, and never buy beyond the cash available;
- no single company above half the portfolio after a buy;
- don't use ambiguous figures;
- cite every figure relied on.

Evidence is shown as printed: the row with its column headings and the page's unit line. The agents must pick the right column and apply the unit, as a reader of the report would.

**Portfolio checks (all conditions).** Plain code checks every recommendation: unowned or oversold shares, buys beyond the available cash, and share arithmetic. A recommendation that fails is blocked. A buy that leaves more than half the portfolio in one stock is flagged but not blocked, so the rule's violations stay visible.

**The evidence verifier (B and D).** Plain code, no model.
1. Each claim is compared with the evidence item it cites; values must agree within 0.5%.
2. Every number in the explanation that matches an evidence figure must be cited. A number that matches only at the wrong scale (×1,000) is a mismatch.
3. If anything fails, the agent gets the list of failures and one chance to revise.
4. What still fails is removed: the claim, and the sentences stating unchecked figures. The removed figures are listed as unused and disclosed to the investor as a limitation.

The verifier checks claims against the evidence, not against the report itself. It therefore cannot catch a number the reader misread and the agent copied faithfully (§6).

## 5. Reference answers

The ground truth is a reference sheet with 146 figures, prepared from the report pages and verified by hand. For each figure it records:
- the label and column heading as printed;
- the number exactly as printed;
- the unit.

**Preparation.** Claude (Anthropic), used as an assistant and not one of the systems tested, read every figure from the report pages: the page images, and the PDFs' own text layers where they exist. It never saw the reader's evidence or any system output. Scanned figures were confirmed against the statements' own arithmetic (e.g. total liabilities plus total equity equals total assets) wherever the page prints the parts.

**Checks.** Code converts each number to whole pounds with the same rules as the reader, and tests the values for consistency (`egx_guide.sheetcheck`):
- the printed change in % against the two period values;
- assets against liabilities plus equity;
- a three-month figure against the nine-month one;
- the two Talaat Moustafa reports against each other;
- on pages with a text layer, whether the number, unit and line item appear on the page.

**Verification.** Each value is confirmed in one of three ways. 28 were copied from the PDF's own text layer, so the digits are the document's. 68 scanned values are confirmed by the report itself: the statement's parts add up to its printed total with that value, or another page of the same report (a chart, a second table) prints the same number. The remaining 32 had nothing in the report to confirm them: scanned earnings per share (Talaat Moustafa, Edita, Abu Qir), Abu Qir's profit before tax, four 2024 values in Talaat Moustafa's Arabic summary that differ from its statements, and every printed change in % (16, all in the two Arabic documents). The author checked these 32 digit by digit against the PDF; all 32 agreed and none was changed. The 96 confirmed values and the 18 figures marked "not reported" were not checked again by a person. The plan said the author would check every row; this change was made before any test run and is listed in the plan's deviation log.

Where a report contradicts itself, the sheet records what that document prints and notes the other value. Talaat Moustafa's Arabic summary, for example, prints its operating income under the label "profit before tax", and its 2024 column differs from the audited statements in the last digit of three figures.

A figure counts as usable only if the sheet gives its value *and* the evidence the agents see shows it as readable. A figure the agents see as unclear can't be relied on, whatever its true value.

## 6. Measures

Each run produces a first recommendation and, in B and D, a final one after the verifier. Both are scored against the reference answers, so the verifier's direct effect can be seen.

**Primary measure:** the share of final recommendations with at least one wrong financial figure. A cited figure is wrong if:
- its value differs from the reference by more than 0.5%;
- it relies on a figure that isn't usable; or
- it cites evidence that doesn't exist.

Coverage is always reported next to it: the share of the case's usable figures that the recommendation cites correctly. A system can't look accurate just by citing nothing. If the verifier lowers mean coverage by more than 20 percentage points, the conclusion about the primary hypothesis is qualified.

**Error types.** Each wrong figure is classified as:
- a copied reader error (the agent repeated the evidence, but the reader misread the page);
- a scale error (off by 1,000× or more);
- another number from the same row cited under the wrong ID;
- a printed number with no ID;
- another figure of the case;
- not in the evidence at all (misread, derived or invented);
- an unusable figure used;
- an unknown ID.

**Secondary measures:**
- wrong-figure rate per cited figure;
- figures stated in the text without a citation, and at the wrong scale;
- acceptable action;
- "insufficient evidence" decisions;
- blocked recommendations and flagged buys over 50%;
- verifier activity: answers sent back, figures removed;
- model calls, tokens and time.

## 7. Model and runs

All runs use Qwen3.8-27B (FP8) through SovereignEG's free plan, at temperature 0, with structured JSON-schema output, one model and no fallback. Gemini 3.5 Flash-Lite is planned as an exploratory second model on the same set **[if run: dates and results]**. The model was chosen on the development cases for valid structured output, decision quality and a free allowance large enough for the full set. The project used only free models.

Each test case runs under all four conditions, 3 times (360 runs per model). Every run is recorded with:
- the model that answered;
- the first and final recommendations;
- the verifier's report;
- the portfolio check;
- calls, tokens and time.

The test runs took place on 28 and 29 November 2026, one repeat after another, one request at a time. The first two repeats finished on 28 November. The third stopped after 8 runs that day because the plan's free daily allowance ran out; paying beyond the allowance was switched off, so the service refused the remaining calls and nothing was charged. Those runs were resumed after the allowance reset at midnight Cairo time and finished early on 29 November.

A run that failed was run again in the same folder, keeping the runs that had already succeeded. Twice the model wrote until it reached the output length limit, so its answer could not be read (condition A, one case in repeat 1 and one in repeat 3). Both succeeded on the second attempt. In the end all 360 runs produced a scored answer, and each retry is recorded in the run folder.

**Freezing.** Before the test runs, the code, prompts, verifier rules, cases, reference figures, evaluation plan and model ID are fixed in a git tag (`freeze-v1`). The test runs use only that tag. Changes made before the freeze are listed in the plan's deviation log. Nothing that affects a run or its score changed after the freeze. One later change concerns only the human rating: a rule that hides role names was extended before the rating sheet was shown to the rater (§9).

## 8. Analysis

**8.1 Primary comparisons.** For each case and condition, the 3 repeats are averaged. Comparisons are paired by case:
- **H1:** B against A, and D against C, Holm-corrected (Holm, 1979);
- **H2 (exploratory):** C against A and D against B;
- **H3 (exploratory):** the interaction, (B − A) − (D − C).

Each comparison reports the mean per-case difference, a 95% bootstrap confidence interval (Efron, 1979; 10,000 resamples of cases) and a two-sided Wilcoxon signed-rank test (Wilcoxon, 1945).

**8.2 Sensitivity analyses:**
- failed runs counted as wrong;
- an exact McNemar test (McNemar, 1947) on each case's majority outcome;
- tolerances of 0.05% and 2%;
- a logistic model over all runs, with runs of the same case correlated (GEE; Liang and Zeger, 1986; exchangeable correlation, robust errors). The effect is reported as not estimable when a condition has no wrong figures.

**8.3 Further analyses:**
- repeatability: the share of cases whose repeats disagree;
- natural and trap cases separately;
- trap types as counts.

**8.4 The reader.** For each document, the reader's output is compared with the reference sheet. Each figure is counted as read correctly, wrong but marked verified, flagged as ambiguous, or missed. The second category is the reader's most dangerous failure, and the verifier cannot catch it.

All statistics are computed by `egx_guide.stats` from the saved runs.

## 9. Human rating of explanations

One author (A.M.) rated a random 25% of final runs, with equal numbers per condition: 88 explanations, 22 per condition (a quarter of 90 runs, rounded down). The rating was finished on 6 December 2026.
- **Blinding:** condition labels are removed, the agents' role names are replaced with neutral words, and the order is shuffled.
- **Rubric, per explanation:**
  - the number of factual claims about the company that the evidence supports, doesn't support, or contradicts;
  - yes/no: are unused or unclear figures disclosed?
  - yes/no: is the effect on the portfolio described correctly?
  - yes/no: is the advice consistent with the investor's profile?
- **Consistency:** at least a week later, the same rater re-rates a random 20% without seeing the first ratings. Cohen's kappa (Cohen, 1960) is reported for each item.

Some cues to the condition can't be hidden without rewriting the text. When the verifier removed figures, the explanation says so, because the investor sees it; 5 of the 88 rated items carry this note. Team explanations are also longer on average and more often refer to "the analysis", and single-agent explanations say "our" more often. Before the sheet was shown to the rater, three team explanations still said "both analysts"; the hiding rule was extended to cover that phrase and the same sample was drawn again. The rubric was first tried by the other author (Z.M.) on 4 explanations from a development run, which are not counted. That practice showed three cases the guide left open, and rules for them were written into the guide before any real item was rated: a change in one figure counts as one claim, a claim repeated in other words counts once, and an explanation fails the disclosure item only if it relies on a doubtful figure without saying so. The rater received the guide, the practice sheet with Z.M.'s answers and a short guide with two worked examples from development runs. The key that links each item to its condition stayed in the project's shared repository; the rater's instructions did not mention it. Five entries with typing slips (missing initials, two values typed into one cell, values shifted by one column) were sent back to the rater, who corrected them; nobody else changed a rating.

## 10. Limitations

The limitations of the design are discussed with the results, in the Discussion (`discussion_draft.md`).
