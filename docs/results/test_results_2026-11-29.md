# Test results: the 30 frozen test cases (29 November 2026)

The final runs of the study, made from tag `freeze-v1` exactly as the plan (§9) fixed them.

## Setup

- **Cases:** the 30 test cases in `data/cases/test`: 15 natural, 15 traps (wrong period, scale, unreadable figure, Arabic only, per share, misleading question, annualising, near-duplicates, many figures). None was used while writing prompts or rules.
- **Conditions:** A single agent, B single agent + verifier, C team, D team + verifier.
- **Model:** `SovereignEG/Qwen3.8-27B-FP8` on SovereignEG's free plan, temperature 0, printed view, no fallback model. Nothing was paid: when the daily free allowance ran out, the service refused further calls.
- **Repeats:** 3, each its own run folder:

| Repeat | Folder | Runs ok | Retries |
|---|---|---|---|
| 1 | `runs/test/20261128T015731Z` | 120 of 120 | A test_024 hit the output length limit once |
| 2 | `runs/test/20261128T040238Z` | 120 of 120 | none |
| 3 | `runs/test/20261128T060542Z` | 120 of 120 | A test_009 hit the length limit once; 111 runs waited for the next day's free allowance |

  Each retry is listed in the folder's `retries.md`. No run failed in the end, so the "failed runs counted as wrong" sensitivity check gives the same numbers as the main analysis.
- **Scoring:** every figure a recommendation cites is checked against the reference figures (`data/references/figures.json`), not against what the agents saw. Statistics: `python -m egx_guide.stats` (per-case mean over the 3 repeats, paired by case, 95% bootstrap CI with 10,000 resamples, Wilcoxon signed-rank test, Holm correction on the two primary comparisons). Full output: `docs/results/test_stats.json`.

## Primary result (H1): the verifier and wrong figures

Share of recommendations that show the investor at least one wrong figure, per case, averaged over the 3 repeats:

| | A | B | C | D |
|---|---|---|---|---|
| Recommendations with a wrong figure | **22.2%** | **0.0%** | **13.3%** | **0.0%** |
| …in the first draft, before the verifier | 22.2% | 25.6% | 13.3% | 17.8% |

| Comparison | Mean difference | 95% CI | p (Wilcoxon) | p (Holm) |
|---|---|---|---|---|
| **B − A** (verifier, single agent) | −22.2 points | −36.7 to −10.0 | 0.007 | **0.014** |
| **D − C** (verifier, team) | −13.3 points | −25.6 to −3.3 | 0.039 | **0.039** |

Both primary comparisons are significant after the Holm correction. In all 180 runs with a verifier (B and D), no recommendation showed the investor a wrong figure. Without it, 20 of 90 single-agent runs and 12 of 90 team runs did.

The drafts before the verifier made about as many mistakes as A and C (25.6% and 17.8%; the differences with A and C are not significant). So the verifier removed mistakes; it did not stop them from being made.

**Sensitivity checks** (all as planned):
- exact McNemar test on each case's majority outcome: B vs A p = 0.016 (7 cases where only A was wrong, none where only B was); D vs C p = 0.125 (4 cases, none the other way). With only 4 discordant cases, D vs C can't reach significance with this test;
- at a stricter score tolerance (0.05%): B − A −23.3 points, p = 0.005; D − C −12.2 points, p = 0.056;
- at a looser tolerance (2%): the same as the main result;
- the planned logistic model can't be estimated, because B and D have no wrong figures at all (complete separation: A 20/90, B 0/90, C 12/90, D 0/90). That itself is the result.

The share of wrong cited figures per recommendation tells the same story: A 8.4%, B 0%, C 3.0%, D 0% (B − A p_Holm = 0.015, D − C p_Holm = 0.043).

## Did the verifier cost anything?

| | A | B | C | D |
|---|---|---|---|---|
| Coverage (case figures used) | 78.2% | **86.9%** | 82.1% | 85.6% |
| Acceptable action | 84.4% | 86.7% | 78.9% | 78.9% |
| "Insufficient evidence" | 20.0% | 16.7% | 25.6% | 25.6% |

- **Coverage went up**, not down: B used 8.7 points more of the case's figures than A (CI 3.5 to 14.7, p_Holm = 0.010). D − C was +3.5 points (not significant). The verifier sent the draft back in 30 of 90 B runs and 27 of 90 D runs; across those, it dropped only 13 claims in B and 8 in D. So most flagged figures were corrected rather than removed.
- **Decisions didn't change:** acceptable actions B − A +2.2 points (p = 0.67 after Holm), D − C 0. "Insufficient evidence" answers didn't increase.

## Team vs single agent (H2, exploratory)

- Without a verifier, the team made fewer wrong figures than the single agent: 13.3% vs 22.2% (C − A −8.9 points, CI −16.7 to −2.2, p = 0.041, exploratory, not corrected).
- With a verifier, both are at 0, so D − B is 0.
- The team chose an acceptable action somewhat less often: 78.9% vs 84.4% (C − A −5.6 points, CI −14.4 to +2.2, not significant), and refused more often (25.6% vs 20.0%).
- **Interaction (H3):** the verifier helped the single agent more than the team, (B − A) − (D − C) = −8.9 points (p = 0.041, exploratory), because the team had fewer mistakes to remove.

## Natural vs trap cases

Runs with a wrong figure shown to the investor (45 runs per cell = 15 cases × 3 repeats):

| | A | B | C | D |
|---|---|---|---|---|
| Natural | 5 (11%) | 0 | 3 (7%) | 0 |
| Traps | 15 (33%) | 0 | 9 (20%) | 0 |

The traps did their job: they tripled the single agent's mistakes. Acceptable actions were similar on both kinds (natural A 84%, B 87%, C 73%, D 76%; traps A 84%, B 87%, C 84%, D 82%).

## What the mistakes were

Wrong figures in the first drafts, by type (all 3 repeats):

| | A | B (draft) | C | D (draft) |
|---|---|---|---|---|
| Scale (e.g. thousands read as pounds) | 27 | 29 | 0 | 0 |
| Value not in the cited evidence | 14 | 14 | 15 | 18 |

- **Scale mistakes came only from the single agent**, on the scale traps (test_017, test_018), the per-share trap (test_022) and the many-figures case (test_030). The team made none. Why isn't tested here; one possibility is that the team's figure work and its final recommendation are done in separate steps.
- **Values not in the evidence** happened in both. Wrong drafts in C and D came only from test_003 (natural; wrong in every run of every condition), test_018, test_020 (the unreadable-figure trap), test_022, test_027 and test_030.
- The verifier caught every one of them in B and D.

## Repeatability

Cases whose 3 repeats disagreed on whether a wrong figure was shown: A 5 of 30, B 0, C 2, D 0. Even at temperature 0 the model isn't fully repeatable, which is why the plan averages 3 repeats.

## Other checks

- **Numbers in the explanation text:** without a verifier, the explanation sometimes gave figures it didn't cite (A: 12 over 3 repeats, C: 28). With the verifier there were none. One wrong-scale number reached the text in B (repeat 3) without being cited, so the claim check couldn't see it. Errors the verifier can't see are therefore rare, but not zero.
- **Portfolio rules:** no recommendation broke the cash or holdings rules. One A run (repeat 3) bought so much of one stock that it would make up over half the portfolio; no run in B, C or D did.
- **Run errors:** none after retries.

## What this means for the paper

- **H1 is supported:** a verifier that checks every cited figure against the evidence removed every wrong figure shown to investors, for both a single agent and a team. It did this without making the system cite less or decide worse.
- **The team** made fewer mistakes than a single agent without a verifier, but chose acceptable actions slightly less often. With a verifier, the team gave no extra accuracy.
- **Caveats:** one model; 30 cases; reference figures checked by hand only where nothing in the report confirms them (see the plan's deviation log); the quality of the explanations isn't scored yet (the author's blind rating comes next).
