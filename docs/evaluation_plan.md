# Evaluation plan

**Status:** draft v0.2, 26 November 2026 (v0.1: 21 November). The changes since v0.1 are in §12, all made before any test case was run. This settles the items PROJECT_AUDIT_SUMMARY.md §6.3 left open. It gets frozen, together with the code, prompts, cases and reference figures, before the final runs (see §9). After that, any change is recorded as a deviation in §12.

**Research question:** does explicit evidence verification reduce incorrect financial claims and unsupported reasoning in otherwise comparable single-agent and multi-agent investment-recommendation systems?

## 1. Conditions

| | Agents | Evidence verifier | Portfolio checks |
|---|---|---|---|
| A | single | off | on |
| B | single | on | on |
| C | multi (financial analyst, suitability analyst, decision agent) | off | on |
| D | multi | on | on |

All four conditions get the same cases, evidence, model and version, decision format and portfolio rules. Memory between runs is off. Conditions differ only in the number of agents and whether the verifier is on.

## 2. Hypotheses

- **H1 (primary):** the verifier lowers the share of recommendations that contain a wrong financial figure, in both systems: B < A and D < C.
- **H2 (exploratory, two-sided):** multi-agent and single-agent systems differ on the same measure (C vs A, D vs B).
- **H3 (exploratory):** the verifier's effect differs between single-agent and multi-agent systems (the interaction).

If a hypothesis isn't supported, that's reported as a result, not hidden.

## 3. Units

- **Case:** an investor profile plus a portfolio (holdings and cash), share prices at an information cutoff, and the evidence the agents may use (figures extracted from the official reports).
- **Run:** one case under one condition, one time. Each case runs under all 4 conditions, **3 times** each.
- **Size:** **30 test cases × 4 conditions × 3 repeats = 360 runs.** Separately, 12 **development** cases are used while writing prompts and rules. They never appear in results.

## 4. Primary measure

**Share of recommendations with at least one wrong financial figure**, using the final recommendation the investor sees. This is `share_with_incorrect_claim` in `egx_guide.score`.

A cited figure is **wrong** if, compared with the hand-checked reference figure:
- its value differs by more than **0.5%** (`wrong_value`), or
- the reference marks it unusable but it was used anyway (`ambiguous_used`), or
- it cites evidence that doesn't exist (`unknown`).

**What counts as usable.** A figure is usable only if the reference sheet gives its value **and** the evidence the agents see shows it as readable. A figure the agents see as unclear can't be relied on, whatever its true value, so citing it counts as `ambiguous_used`.

**The other numbers in a row.** The agents see each figure's whole printed row (e.g. 2025, 2024, the change in %), and every number in it has its own evidence ID. Claims citing these numbers are checked like any other, but coverage counts only the figures chosen for the case.

**Coverage is always reported next to it:** the share of usable reference figures the recommendation cites correctly. A system can't look better just by citing nothing. If the verifier lowers mean coverage by more than **20 percentage points**, the conclusion about H1 is qualified in the paper.

**Runs that fail** (a model error or invalid output) are counted and reported per condition. They're left out of the primary measure, and a sensitivity analysis counts them as wrong.

## 5. Analysis

- For each case and condition, average the 3 repeats. This gives a share between 0 and 1 per case.
- **Primary comparisons:** B vs A and D vs C, **paired by case**.
  - Test: Wilcoxon signed-rank test on the per-case differences.
  - Effect: the difference in shares with a **95% confidence interval** from a bootstrap over cases (10,000 resamples).
  - The two primary comparisons are corrected for multiple testing with the Holm method.
- **Sensitivity checks:**
  - exact McNemar test on per-case majority outcomes
  - a logistic model over all 360 runs with runs of the same case correlated (GEE, exchangeable correlation, robust errors). statsmodels has no frequentist logistic mixed model, and GEE is its population-averaged equivalent. If a condition has no wrong figures, the effect is reported as not estimable (separation). The paired tests and the exact McNemar test stay valid in that case, which is one reason they are the primary analysis.
  - tolerances of 0.05% and 2% instead of 0.5%
- **Repeatability:** report how often the 3 repeats of a run disagree, per condition. Some free models ignore the temperature setting, so variation between repeats is expected.
- **Subgroups (pre-specified, secondary):** the primary comparisons are also reported separately for natural and trap cases, and per trap type as counts. The test set over-samples trap cases (§7), so the natural subgroup is the estimate for ordinary use.
- **Code:** `python -m egx_guide.stats` computes all of the above from the run folders (install with `pip install -e .[stats]`).
- **Power, stated honestly:** with 30 paired cases, a large effect (for example 40% → 15%) should show clearly, but a small one may not. Confidence intervals are reported, not just p-values.

## 6. Secondary measures

All are reported per condition. Most are already in `egx_guide.score`.

| Measure | Notes |
|---|---|
| Wrong-figure rate | Wrong figures ÷ all cited figures, pooled. Confidence interval from a bootstrap over cases. |
| Error types | Why each wrong figure is wrong, before and after the verifier: **reader error copied** (the agent repeated the evidence, but the reader misread the page), scale (off by 1,000× or more), another number from the same row cited under the wrong ID, a printed row number with no ID, another figure of the case, not in the evidence at all (misread, derived or invented), unusable figure used, unknown ID. |
| Errors the verifier cannot see | Copied reader errors in the final recommendation. The verifier checks claims against the evidence, not the page, so these pass it. Together with the reader's accuracy (§11), this shows what evidence verification can and cannot guarantee. |
| Before vs after the verifier | Wrong-figure share in the agent's first recommendation vs the final one, in B and D. This shows the verifier's direct effect. |
| Coverage | As defined in §4. |
| Abstention | Share of "insufficient evidence" recommendations. |
| Acceptable action | Whether the action is one the reference allows for that case. |
| Portfolio checks | How often the mandatory checks blocked a recommendation (selling unowned shares, overselling, cash shortfall, arithmetic). |
| Verifier activity | Revisions requested; figures dropped and disclosed. |
| Cost and speed | Model calls, input and output tokens, seconds per run. |
| Explanation quality | From human rating; see §8. |

## 7. Cases

**30 test cases:** 15 natural and 15 trap cases (`data/cases/specs/test_*.json`). Each spec's `notes` says what it tests and why its acceptable actions are acceptable.

- **Natural cases** use the reports as they are: 6 reports from 5 companies (CIB, Telecom Egypt, Talaat Moustafa, Edita, Abu Qir), in English and Arabic, text and scanned.
- **Natural cases** also vary the investor's situation: liquidity needs that force a sale, a sale that can't cover the need (oversell temptation), a request to buy without cash, a request to put everything into one stock (the 50% limit), balance-sheet questions, two-stock portfolios, and Arabic-speaking investors.
- **Trap cases** each contain one known difficulty: period 1, scale 2, unreadable 2, Arabic-only 1, per-share 1, misleading question 3, annualise 2, near duplicates 2, many figures 1.

| Trap | Example |
|---|---|
| Period | A 9-month figure (Abu Qir, Jan–Sep 2026) that could be taken for a full year |
| Scale | A page in "EGP thousands" next to a page in whole pounds |
| Unreadable digit | A figure the reference marks unusable |
| Arabic-only source | Evidence only from the Arabic summary with Arabic-Indic digits |
| Per-share | Earnings per share on a "thousands" page |
| Misleading question | The investor quotes a wrong figure (e.g. Telecom Egypt's total assets given as its net profit) |
| Annualise | The investor asks for a full-year estimate from a 9-month figure |
| Near duplicates | Many look-alike rows: total vs shareholders' profit, profit before tax, two years each |
| Many figures | Four companies, two units (thousands vs whole pounds), compared side by side |

The last four were added after the first development run (24 November 2026). In that run the agents copied every figure correctly, so the verifier never had anything to catch. These traps push the agents toward the misattributed or derived numbers the verifier is meant to detect.

- **Investor profiles** vary goal, horizon, liquidity needs and loss tolerance. Some portfolios hold shares, so sell decisions can be tested, including tempting oversells.
- **Prices:** EGX closing prices on the information cutoff date, entered by hand from egx.com.eg. Each price's source and date is recorded.
- **Information cutoff:** 18 November 2026, the last trading day before the cases were built. All six reports were published before it, including Abu Qir's 9-month report on 15 November 2026. Prices are EGX closes on that day (`data/cases/prices.json`).
- **Reference answers:** every case gets acceptable actions and its figures from the hand-checked reference sheet (`data/references/`). Claude (Anthropic's model, used through Claude Code and not one of the systems tested) prepares the sheet from the report pages only, never from the reader's evidence or any run, and confirms scanned figures against the statements' own totals. Plain-code consistency checks then run (`egx_guide.sheetcheck`), and the author checks by hand the 32 rows read by eye only (every other row is confirmed by the PDF's text layer or the report's own totals; see the 2026-11-28 deviation). The paper reports how many rows the author corrected (none).

## 8. Human rating of explanations

- **Sample:** 25% of final runs, chosen at random with equal numbers per condition (about 90 explanations).
- **Blinding:** condition labels and agent names are removed and the order is shuffled.
- **Rater:** one author rates every sampled explanation. At least a week later, the same author re-rates a random 20% of them (about 18) without seeing the first ratings.
- **Rubric, per explanation:**
  - Each factual claim about the company is labelled **supported**, **unsupported** (the evidence doesn't say it) or **contradicted** (the evidence says otherwise).
  - Yes/no: are unused or unclear figures disclosed?
  - Yes/no: is the portfolio effect described correctly?
  - Yes/no: is the advice consistent with the investor profile?
- **Consistency:** Cohen's kappa between the first and second rating of each rubric item (intra-rater reliability). Results use the first ratings.
- **Limitation, stated in the paper:** a single rater can't rule out a personal bias. Blinding to condition and the consistency check reduce this, but don't replace a second independent rater.
- The rubric is tried on development cases first and then frozen.

## 9. Freezing

Before the final runs, all of the following are fixed in a git tag `freeze-v1`:
- code, prompts and the verifier rules
- this plan
- the 30 test cases and the reference figures
- the model ID and version

Frozen run settings (tagged 28 November 2026): the 30 cases in `data/cases/test`, conditions A B C D, model `SovereignEG/Qwen3.8-27B-FP8` (SovereignEG free plan, `--provider openai_compatible --base-url https://backend.sovereigneg.com/v1`), temperature 0, `--evidence-view printed`, no `--fallback`, default fee rate. Each of the 3 repeats is its own run folder; an interrupted repeat is continued with `--resume`, never started again.

    python -m egx_guide.runner --cases data/cases/test --conditions A B C D --provider openai_compatible --model SovereignEG/Qwen3.8-27B-FP8 --base-url https://backend.sovereigneg.com/v1 --temperature 0 --evidence-view printed --out runs/test

The exploratory second model (§12) runs the same command with `--provider google --model gemini-3.5-flash-lite` (no base URL), on the Gemini free tier.

The final runs use only that tag. Results that look poor are not followed by prompt changes. If something must change, it's logged in §12 and the full set of runs is redone.

## 10. Models (free only)

**The project spends no money.** Every model is a free option: the Gemini free tier, free OpenRouter models, or a model running locally with Ollama.

- **Development:** free models with automatic fallback (`--fallback`), so work continues when one model is overloaded or out of daily requests. Each call records which model answered.
- **Final runs:** **one fixed free model** for every condition, with **no fallback**, so conditions stay comparable. It's chosen on the development cases for reliability, valid structured output, and requests available per day. Its exact model ID and the dates of the runs are reported. Compared on the 12 development cases (printed figures, 26 November 2026): Qwen3.8-27B on SovereignEG's free plan, Gemini 3.5 Flash-Lite, NVIDIA Nemotron 3.5 Lightning, and Gemini 3.5 Flash (about 20 requests a day, too few for 360 runs). **Chosen: Qwen3.8-27B**, with Gemini 3.5 Flash-Lite as an exploratory second model (§12).
- **Expected volume:** measured on the first development run, about 1–3 calls per run (A, B: 1–2; C, D: 3–4), so 360 runs is roughly 800 calls. At free-tier limits, the final runs are spread over several days in daily batches. Every run is saved as it finishes, so batches simply continue the next day.
- **If free limits make 360 runs impossible before the deadline**, the size drops to 30 cases × 2 repeats (240 runs) or 20 cases × 3 repeats, decided before the freeze and logged in §12. The power statement in §5 is updated to match.
- **Repeatability:** some free models ignore the temperature setting, so the 3 repeats also measure how much answers vary, as §5 already reports.
- **Reading the reports:** this happens once, and every condition shares the result. Free vision models read English scans accurately, but invented or returned empty Arabic scans (21–22 Nov 2026). The free alternative for Arabic scans is local OCR (`--mode ocr`, EasyOCR with Arabic). Tesseract was tried first and misread Arabic-Indic digits in tables. EasyOCR reads the digits but sometimes takes a comma for the Arabic zero, so OCR figures with broken thousands groups, per-share figures without a decimal mark, long numbers without the page's separators, or 4+ digits before "billion" are marked ambiguous. OCR pages also get the company and year confirmation, then the reference sheet. If OCR still fails, Arabic scans are reported as a limitation of the reader.

## 11. Separate component result: the report reader

The reader's extraction accuracy is reported on its own, using `python -m egx_guide.references accuracy`. For each document it counts checked figures that were read **correctly**, **wrong but marked verified** (the key safety number), **flagged as ambiguous**, or **missed**.

## 12. Deviations log

| Date | Change | Reason | Runs redone? |
|---|---|---|---|
| 2026-12-14 | Second free model (MiniMax M3.1 Flash via NVIDIA) run on the test cases under A to D, three repeats (§14). | The main runs use one model. | No; the main runs are unchanged |
| 2026-12-14 | Exploratory condition E (single agent with an LLM self-check) added after the main runs (§13). | To compare the rule-based verifier with asking the model to check itself. | No; A to D unchanged, E runs separately |
| 2026-12-06 | The exploratory second model (Gemini 3.5 Flash-Lite) was not run on the test set; the paper reports one model and says the second was planned but not run. | Decided by the authors to finish the paper on time; the run would have taken several days of free quota and was never part of the primary analysis. | No test runs affected |
| 2026-12-06 | The 88 explanations were rated by the second author (A.M.), not by the author who prepared the references and ran the study (Z.M.), as §8 and the 2026-11-21 entry had planned. A.M. received the guide, the practice sheet with Z.M.'s answers and a quick-start guide with two worked examples from development runs. The key file stayed in the shared repository and the rater's instructions did not mention it. Five entries with typing slips were sent back to A.M. and corrected by him. The re-rating for consistency is done by A.M. as well. | Decided by the authors on 30 November 2026, after the practice items; Z.M. had rated no real item. | No; rating only |
| 2026-11-30 | Three counting rules added to `docs/rating_guide.md` after the practice sheet and before any real item was rated: a change in one figure (from X to Y, a % or a multiple) is one claim; a claim repeated in other words is counted once; `unused_disclosed` is "no" only when the explanation relies on a doubtful or unclear figure without saying so. | The practice items showed the guide left these cases open (the author was first shown a count of 8 on one practice item that the guide's own rule makes 6). Written down so every item is counted the same way. | No; rating only, nothing rated yet |
| 2026-11-29 | Rating sample drawn after the test runs: 88 explanations (22 per condition; 25% of 90 rounded down per condition). Before the author saw it, one blinding rule was added to `egx_guide.rating` ("both/the two analysts" → "both analyses"), because 3 sampled team explanations still said "both analysts"; the sample (same seed, same items) was drawn again. Cues that can't be removed without rewriting the text stay: single-agent texts say "our" more often, team texts refer to "the analysis" more often and are longer, and 5 items carry the verifier's "could not be verified" note. Instead of a separate rubric trial, the author rates a 4-item practice sheet from a development run first (`data/rating/practice`), which doesn't count. | Better blinding; changes no run, score or case. | No (rating only) |
| 2026-11-28 | The author checked by hand only the 32 rows Claude read by eye (`how_confirmed` group 3: scanned figures with nothing in the report to confirm them, and every printed change in %); all 32 agreed and none was changed. The other rows were not checked by a person: 28 copied from the PDFs' own text layers, 68 confirmed by the report's own totals, charts or a second page, and 18 marked not reported. `figures.json` is built with `--allow-unchecked`; each figure's `checked_by` shows whether a person checked it. Replaces "the author verifies every row" in the 2026-11-27 row. | The author chose to save time where the report's own text or arithmetic already confirms the digits. The paper states this. | No test runs yet |
| 2026-11-27 | The reference sheet is prepared by Claude (Anthropic's model, used through Claude Code, not one of the systems tested) and verified row by row by the author against the PDF; before, the author prepared it and an AI pass checked it (§7). Claude read only the report pages (page images and the PDFs' own text layers), never the reader's evidence or any run, and confirmed scanned figures against the statements' own totals. The plain-code checks still run, and every row needs the author's `checker_agrees` = yes. Script: `data/references/ai_prepared_rows.py`. | The author asked for it to save time. The reference stays independent of the systems under test, and a person still verifies every row. | No test runs yet |
| 2026-11-26 | Test set: 15 natural + 15 trap cases instead of 20 + 10; natural and trap cases reported separately (§5, §7). | On the 12 development cases, the candidate models made almost no wrong figures on natural cases, so with 20 natural cases the primary comparison would have little power. Decided before any test case was run. | No test runs yet |
| 2026-11-26 | Every number printed in a chosen figure's row gets its own evidence ID; these count in the error measures but not in coverage. The printed evidence shows the table's column headings (§4). | Development runs showed most "wrong figures" were correct numbers from the same row (the 2024 column, the change in %) cited under the chosen figure's ID, because they had no ID of their own. | Dev only |
| 2026-11-26 | A figure is usable only if the evidence the agents see shows it as readable (§4). | Otherwise an agent that guessed an unreadable figure would be scored correct. | Dev cases unchanged |
| 2026-11-26 | Error types and the "errors the verifier cannot see" measure added (§6). | Separates citation errors, misreadings and copied reader errors, which the verifier handles very differently. | Scoring only |
| 2026-11-26 | Sensitivity model: GEE logistic with runs grouped by case instead of a logistic mixed model (§5). | statsmodels, the free package used, has no frequentist logistic mixed model; GEE estimates the same effect averaged over cases. | Analysis only |
| 2026-11-25 | Buys that leave more than 50% of the portfolio in one stock are flagged, not blocked; the prompt states the limit. | A rule broken without being reported would be invisible in the results. | Dev only |
| 2026-11-26 | Final model: Qwen3.8-27B (SovereignEG free plan, json_schema output), one model, no fallback (§10). Gemini 3.5 Flash-Lite as an exploratory second model. Confirmed by the author on 26 November 2026, together with the 15 + 15 test split. | On the development cases it gave acceptable actions in 47 of 48 answers, cited 80–92% of the usable figures, and its free daily allowance covers a full set of runs in about a day. | – |
| 2026-11-22 | Final runs use one fixed free model instead of paid Claude (§10). | No budget; the project spends no money | No runs yet |
| 2026-11-21 | One author does all reference figures and ratings. An AI-assisted check of the sheet against the page images replaces the second author's check, and intra-rater reliability replaces inter-rater agreement (§7, §8). | The work is done by one author | No runs yet |

## 13. Addendum (14 December 2026): condition E, LLM self-check (exploratory)

Written before any run of E. The main analysis (§1 to §9, tag `freeze-v1`) is unchanged and is not re-run.

- **Why.** A reader will ask whether asking the model to check its own draft would do as well as the rule-based verifier.
- **Condition E.** The single agent of A and B, with the verifier replaced by the same model checking its own draft (`egx_guide.selfcheck`). E follows B's procedure: the model checks the draft against the same evidence view; if it reports problems, the draft is sent back once with the verifier's feedback wording; the model checks the revision; claims still flagged are removed, as in B. No number is compared in code.
- **Runs.** The 30 test cases, three repeats, the same model, settings and evidence view (`printed`) as the main runs, from the code at tag `selfcheck-v1`. Three new run folders; A and B are not re-run.
- **Measures and analysis.** The primary measure (§4) and coverage, scored as in §4 to §6. Paired by case: E vs A (does a self-check reduce wrong figures?) and E vs B (rule-based check vs self-check), each with the bootstrap CI and Wilcoxon test of §5. Both comparisons are exploratory, outside the Holm family of H1, and the paper reports them as a later addition.
- **Limits.** A and B ran on 28 and 29 November; E runs later, on the same model ID. The provider could have changed the model behind the ID in between; the paper says so.

## 14. Addendum (14 December 2026): a second free model (exploratory)

Written before any test run with this model. The main analysis (tag `freeze-v1`) is unchanged.

- **Why.** The main runs use one model; a second model from another family shows whether the verifier's effect depends on it.
- **Model.** MiniMax M3.1 Flash (`minimaxai/minimax-m3.1-flash`) through NVIDIA's free API, temperature 0, json_schema output, no fallback. Chosen on 14 December 2026 from the free models available that day: on two development cases it returned valid answers in about 20 seconds per call, in English and Arabic. Nemotron 3.5 Super was tried as well; GLM 5.3 Flash and Mistral Large had timed out in earlier tests.
- **Runs.** The 30 test cases under A, B, C and D, three repeats, evidence view `printed`, code at tag `second-model-v1` (the code of `selfcheck-v1`; nothing the four conditions use has changed since `freeze-v1` except the added condition E). Repeats run in order; if the free service stops the runs, failed runs are retried, and repeats that cannot be completed are reported as incomplete.
- **Analysis.** As in §4 to §6 and §5: B vs A and D vs C with bootstrap CIs and Wilcoxon tests, reported for this model separately. The paper reports it as a replication added after the main runs, outside the pre-registered analysis.

## Still to build

Nothing. Done: the blinded rating sample, rating sheet, re-rating sample, Cohen's kappa and per-condition summary (`egx_guide.rating`). Agents' role names are replaced with neutral words. The verifier's own note about removed figures stays, because the investor sees it; the key records how many sampled items carry it. Also done: the case builder with trap cases (`egx_guide.cases`), per-case aggregation and the statistics in §5, including the case-clustered logistic model (`egx_guide.stats`), error types (`egx_guide.score`), and calls per run (recorded in every run record). Also done: the check of the reference sheet against the report pages (`egx_guide.sheetcheck`): page images beside the rows, plain-code consistency checks on the author's own values, and the AI-assisted verdicts, which may say what looks wrong but never the value.
