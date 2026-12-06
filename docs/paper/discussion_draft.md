# Discussion (draft)

*Superseded on 6 December 2026 by `paper.md`, which combines all sections; make further changes there.*

*Written on 29 November 2026 from the test results (`results_draft.md`). The human rating was added on 6 December 2026; the kappa from the re-rating is marked **[after re-rating]**.*

## What the results show

H1 is supported in both systems. Without a verifier, about one single-agent recommendation in five and one team recommendation in eight showed the investor at least one wrong financial figure. With the verifier, none of 180 did. The verifier is under 300 lines of plain code that compares each cited number, and each number written in the explanation, with the evidence the agents were given. It needs no extra model, and it added a third of a model call per run on average.

The agents did not become more careful when a verifier was present. Their first drafts were wrong about as often as the drafts of the systems without one. The whole effect comes from checking the draft, sending a failing draft back once with the reason, and removing whatever still fails. In practice the second step did most of the work: 57 drafts across B and D were sent back, and only 21 claims had to be removed afterwards.

The verifier did not buy accuracy by making the system say less. Coverage of the case's figures went up with it, by 8.7 points for the single agent, and the share of acceptable actions and of "insufficient evidence" answers did not change. The plan set a 20-point drop in coverage as the point where a gain in accuracy would have to be qualified; the change went the other way. A likely reason is that the revision request names each failing evidence ID with the problem found and asks the model first to correct the figure from the evidence, so the model tends to cite the right number rather than drop the point.

## Team and single agent

Without a verifier the team made fewer errors than the single agent, and it made no errors of scale at all, while the single agent made 27 in A and 29 in the drafts of B. The test does not show why. One possible explanation is that the team reads the figures in a separate step before the decision is written, so unit conversions are done once by a role whose only job is the figures. The team also cost three times as many model calls, answered "insufficient evidence" somewhat more often and chose an acceptable action somewhat less often, though neither of these differences is significant.

Once a verifier is added, the team gives no measurable gain in accuracy: B and D both reach zero. For a system that has to show correct figures to investors, a single agent with a verifier was as accurate as a team with one, at about 40% of the calls (1.33 against 3.30 per run). This is an exploratory result from 30 cases and one model. In the human rating the team with a verifier had the fewest contradicted claims (3 in 22 explanations, against 6 for the single agent with one), a small difference on samples this size.

## What the verifier cannot do

The verifier checks that a figure agrees with the evidence. It does not check that the evidence agrees with the report. The scoring, by contrast, compares figures with reference values read from the reports independently of the system. The two only coincide where the report reader read the page correctly. In these tests they almost always did: on the four English statements the reader got 72 of 74 reference figures right, and no wrong figure in any answer could be traced to a reader mistake. The two figures the reader got wrong but marked as verified (Edita's total equity, where it also took a value from a different line) would have passed the verifier if an agent had cited them. With a less accurate reader the verifier would pass more wrong figures, and the zero in B and D should be read as "no figures that disagree with the evidence" rather than "no wrong figures under any input".

The reader was weakest on the two Arabic documents. All 46 reference figures it marked ambiguous or missed came from them. Those figures reach the agents marked as unclear, and the agents are told not to rely on them. That is safe, but it means questions about these two documents get less support from the evidence. Reading scanned Arabic financial tables with free models and local OCR remains the main weakness of the pipeline.

The verifier also sees only numbers it can recognise. One wrong-scale number in a B explanation was found by the scoring but not by the verifier's own text check. Errors of this kind were rare (one in 90 B runs, none in D), but the check is not complete.

## Practical meaning

For Egyptian listed companies, where some disclosures are scanned and some are in Arabic only, the results suggest a simple rule for anyone building LLM advice on top of company reports: keep the figures in a store with page references, and refuse to show any number that cannot be matched to that store. In these tests that rule removed every wrong figure, cost little, and did not make the advice more timid. The harder and more important problem is the store itself, that is, reading the reports correctly.

## Limitations

- **One model, free.** All test runs used one free model, Qwen3.8-27B. Larger or paid models may make fewer errors to begin with, which would shrink the verifier's effect, or different ones. The planned second model (Gemini 3.5 Flash-Lite) has not been run on the test set **[update if run]**.
- **Thirty cases, five companies.** The cases come from six reports of five companies, and the development and test cases share those reports, though with different investors, questions and figures. Half the test cases were built as traps, so the error rates without a verifier are higher than they would be on ordinary questions; on the natural cases alone they were 11% (A) and 7% (C).
- **Repeatability.** Even at temperature 0 the repeats of a case disagreed in 5 of 30 cases in A and 2 in C. Three repeats average this out but do not remove it.
- **Reference figures.** The reference sheet was prepared with an AI assistant from the report pages only. The author checked by hand the 32 figures that nothing in the report confirms; the other 96 values were confirmed by the PDF's own text or by the report's totals, and were not checked again by a person. A misread line or column among those would not have been caught.
- **Acceptable actions.** Which actions count as acceptable for each case was decided before the runs and reviewed by the author, but it is one person's judgement of what suits an investor.
- **One rater.** The explanations were rated by one author, blind to the condition but not to every cue in the text (Methods §9). The key linking items to conditions was in the shared repository during the rating; the rater was not told about it, but nothing prevented opening it. The rater practised with a sheet already answered by the other author, which may have pulled the two authors' judgements together. The re-rating a week later measures the rater's consistency, not agreement with a second person **[after re-rating: kappa]**.
- **What the verifier checks.** It checks agreement with the evidence, not truth, and only for numbers it can recognise in the answer (see above).

## What the human rating adds

The rating covers every statement about the company, including those without a cited figure, so it shows how far the zero in Table 1 extends. With a verifier, contradicted claims fell from 11 to 6 for the single agent and from 18 to 3 for the team, but they did not disappear. The automatic score compares each cited or written figure with its reference value. The rater also counted statements the verifier never checks, such as a figure given the wrong name (net interest income called a margin) or a projection of the portfolio after a hypothetical purchase. Unsupported claims, statements with nothing in the evidence behind them, were rare and about as common with the verifier as without it.

The verifier did not make the advice worse by the rating's measures. Disclosure of unclear figures and the description of the portfolio effect were rated correct in at least 91% of explanations in all four conditions, and every explanation from a verifier condition was rated as fitting the investor, against 18 of 22 in each condition without one. The plan set no test for this difference, and 22 explanations per condition are too few to call it an effect of the verifier. The rubric did not measure readability; one rater note, written as a general remark, asked for shorter answers that put the main point first.
