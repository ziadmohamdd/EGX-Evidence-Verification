# Results (draft)

*Superseded on 6 December 2026 by `paper.md`, which combines all sections; make further changes there.*

*Written on 29 November 2026 from the three frozen test repeats (`runs/test/`), the statistics in `docs/results/test_stats.json` and the scores in each run folder. The human rating was added on 6 December 2026 from `data/rating/rating_sheet.xlsx`; the re-rating for consistency is still to come.*

## Runs

All 360 runs (30 cases, four conditions, three repeats) produced a scored answer. Two single-agent runs first stopped at the model's output length limit and succeeded when run again; no other run needed a retry. Because no run failed in the end, the sensitivity analysis that counts failed runs as wrong gives the same numbers as the main analysis.

## Wrong figures shown to the investor (H1)

Table 1 gives the primary measure: the share of final recommendations that cite at least one wrong figure, averaged over the three repeats of each case.

**Table 1.** Recommendations with at least one wrong figure (mean over cases).

| | A: single agent | B: single + verifier | C: team | D: team + verifier |
|---|---|---|---|---|
| Final recommendation | 22.2% | 0.0% | 13.3% | 0.0% |
| First draft, before the verifier | 22.2% | 25.6% | 13.3% | 17.8% |
| Runs with a wrong figure (of 90) | 20 | 0 | 12 | 0 |

The verifier removed every wrong figure. None of the 180 runs with a verifier showed the investor a wrong figure, against 20 of 90 single-agent runs and 12 of 90 team runs without one. Both primary comparisons are significant after the Holm correction (Table 2).

**Table 2.** Primary comparisons, paired by case (n = 30).

| Comparison | Mean difference | 95% CI | p (Wilcoxon) | p (Holm) |
|---|---|---|---|---|
| B − A | −22.2 points | −36.7 to −10.0 | 0.007 | 0.014 |
| D − C | −13.3 points | −25.6 to −3.3 | 0.039 | 0.039 |

The verifier did not make the agents more careful. Their first drafts were wrong about as often as the drafts of the conditions without a verifier (25.6% in B against 22.2% in A, and 17.8% in D against 13.3% in C; neither difference is significant). The improvement comes from checking the drafts and sending wrong ones back.

The result holds in the planned sensitivity analyses. On each case's majority outcome, an exact McNemar test gives p = 0.016 for B against A (7 cases where only A was wrong, none where only B was) and p = 0.125 for D against C (4 cases, none the other way); with so few discordant cases the second test cannot reach significance. At a stricter tolerance of 0.05% the differences are −23.3 points (p = 0.005) and −12.2 points (p = 0.056); at 2% they are the same as at the main tolerance. The planned logistic model cannot be estimated, because B and D have no wrong figures at all.

Measured per cited figure instead of per recommendation, the pattern is the same: 8.4% of cited figures were wrong in A, 3.0% in C and none in B or D (B − A p = 0.015, D − C p = 0.043, both after Holm).

## Coverage and decisions

A verifier could reach zero errors by making the agents cite less or decline to decide. Table 3 shows it did neither.

**Table 3.** Coverage and decisions (mean over cases).

| | A | B | C | D |
|---|---|---|---|---|
| Coverage of the case's usable figures | 78.2% | 86.9% | 82.1% | 85.6% |
| Acceptable action | 84.4% | 86.7% | 78.9% | 78.9% |
| "Insufficient evidence" | 20.0% | 16.7% | 25.6% | 25.6% |

Coverage rose with the verifier. B cited 8.7 points more of the case's figures correctly than A (95% CI 3.5 to 14.7, p = 0.010 after Holm); D cited 3.5 points more than C, which is not significant. The verifier sent the draft back in 30 of 90 B runs and 27 of 90 D runs, and dropped 13 claims in B and 8 in D in total, so most flagged figures were corrected rather than removed. The share of acceptable actions and of "insufficient evidence" answers did not change significantly in either comparison.

## Team and single agent (H2 and H3, exploratory)

Without a verifier the team made fewer mistakes than the single agent: 13.3% against 22.2% of recommendations (C − A −8.9 points, 95% CI −16.7 to −2.2, p = 0.041, uncorrected). With a verifier both reached zero. The team chose an acceptable action somewhat less often than the single agent (78.9% against 84.4%) and answered "insufficient evidence" more often (25.6% against 20.0%), but neither difference is significant. Because the team had fewer errors to remove, the verifier helped the single agent more: the interaction (B − A) − (D − C) is −8.9 points (p = 0.041, uncorrected).

## Natural and trap cases

**Table 4.** Runs showing the investor a wrong figure, by kind of case (45 runs per cell).

| | A | B | C | D |
|---|---|---|---|---|
| Natural cases | 5 (11%) | 0 | 3 (7%) | 0 |
| Trap cases | 15 (33%) | 0 | 9 (20%) | 0 |

The traps roughly tripled the share of runs with a wrong figure in both conditions without a verifier. The share of acceptable actions was similar on both kinds of case (natural: A 84%, B 87%, C 73%, D 76%; traps: A 84%, B 87%, C 84%, D 82%).

## Kinds of error

In the first drafts, the single agent made two kinds of error. It cited 27 figures in A and 29 in B at the wrong scale (off by a factor of 1,000 or more), on the two scale traps, the per-share trap and the case with many figures. It also cited 14 values in each condition that did not match the evidence it named. The team made no scale errors; its 15 (C) and 18 (D) errors were all values that did not match the cited evidence, and they came from six cases. Three claims across B and D cited an ID that did not exist. No error was a copy of a mistake the report reader had made. The verifier caught every one of these errors before the final answer.

## Figures outside the citations

The verifier checks the figures an answer cites. Figures can also reach the investor in the text of the explanation without a citation. Without a verifier this happened 12 times in A and 28 times in C over the three repeats; with a verifier it did not happen. Numbers in the text at the wrong scale were rarer: 7 in A, 4 in C, none in D, and 1 in B, which the verifier could not see because it was not cited.

No recommendation broke the portfolio rules on cash or holdings. One single-agent run would have left more than half the portfolio in one stock; no run in B, C or D did.

## Repeatability

Even at temperature 0 the model did not always give the same answer. The three repeats disagreed on whether a wrong figure was shown in 5 of 30 cases in A and 2 in C. In B and D they always agreed, since no repeat showed a wrong figure.

## Cost of each condition

**Table 5.** Model calls, output tokens and time per run (means over 90 runs).

| | A | B | C | D |
|---|---|---|---|---|
| Model calls | 1.00 | 1.33 | 3.00 | 3.30 |
| Output tokens | 3,884 | 5,223 | 8,733 | 10,101 |
| Seconds | 37 | 51 | 71 | 99 |

The verifier is plain code and makes no model call; its cost is the extra draft when it sends an answer back. That added a third of a call per run to the single agent and to the team.

## The report reader

The reader's output was compared with the 128 reference figures. It read 80 correctly (63%), marked 34 as ambiguous (27%) and missed 12 (9%). Two figures were wrong but marked verified: for Edita's total equity in 2025 and 2024 the reader extracted two values each, one of them correct and one taken from a different line. All 46 ambiguous or missed figures were in the two Arabic documents: 33 of the 36 Abu Qir figures and 13 of the 18 in the Talaat Moustafa summary. On the four English statements the reader got 72 of 74 figures right; the other two are the Edita values.

## Human rating of explanations

All 88 sampled explanations were rated (22 per condition). Table 6 gives the results by condition, which were unblinded only after the rating was finished.

**Table 6.** Blind human rating of explanations (22 per condition).

| | A: single agent | B: single + verifier | C: team | D: team + verifier |
|---|---|---|---|---|
| Claims supported, mean per explanation | 8.18 | 6.73 | 6.64 | 7.50 |
| Claims unsupported, mean | 0.36 | 0.27 | 0.41 | 0.32 |
| Claims contradicted, mean | 0.50 | 0.27 | 0.82 | 0.14 |
| Contradicted claims, total | 11 | 6 | 18 | 3 |
| Explanations with any unsupported or contradicted claim | 10 (45%) | 8 (36%) | 11 (50%) | 9 (41%) |
| Unused or unclear figures disclosed | 21 (95%) | 21 (95%) | 21 (95%) | 20 (91%) |
| Portfolio effect described correctly | 20 (91%) | 20 (91%) | 20 (91%) | 22 (100%) |
| Advice fits the investor's profile | 18 (82%) | 22 (100%) | 18 (82%) | 22 (100%) |

Contradicted claims were fewer with the verifier than without it, for the single agent (6 against 11) and for the team (3 against 18), but they did not fall to zero as wrong cited figures did in Table 1. Unsupported claims were rare in every condition, at 6 to 9 per 22 explanations. In each condition between a third and a half of the explanations had at least one unsupported or contradicted claim. Disclosure of unclear figures and the description of the portfolio effect were rated correct in at least 91% of explanations everywhere. All 44 explanations from the two verifier conditions were rated as fitting the investor, against 18 of 22 in each condition without one. The plan set no statistical test for the rating, and with 22 explanations per condition these differences are reported as description only.

The rater left notes on 10 explanations. Where a note explains a contradicted claim in a verifier condition, it concerns a statement the verifier does not check: a figure given the wrong name (net interest income described as a margin) and a projection of the portfolio after a hypothetical purchase. One note in condition A describes a misread Telecom Egypt profit (578,063,000 instead of 22,578,063,000), which the automatic score also counted as wrong.

**[after re-rating, not before 13 December 2026]** Intra-rater agreement (Cohen's kappa per item) from the re-rating of about 18 explanations.
