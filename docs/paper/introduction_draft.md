# Introduction (draft)

*Superseded on 6 December 2026 by `paper.md`, which combines all sections; make further changes there.*

*Written on 29 November 2026. The full list is in `references_draft.md`; the papers named are from the reading list in `PROJECT_AUDIT_SUMMARY.md` §8.1.*

Language models are now used to turn company reports into investment advice for ordinary investors. The advice usually rests on a handful of numbers: revenue, profit, earnings per share, equity. If one of those numbers is wrong, the advice can be wrong in a way the investor has no easy means of noticing, because the explanation reads just as fluently either way.

Egyptian company disclosures add their own difficulties. Some reports are text PDFs in English, others are scanned pages in Arabic with Arabic-Indic digits. Units change from page to page within one report (whole pounds on one statement, thousands on the next), and quarterly results put nine-month and three-month columns side by side. A model that reads "22 578 063" from a page headed "L.E. (000)" has to know it means about 22.6 billion pounds, and a model asked about the year has to avoid the nine-month column.

Multi-agent systems are one proposed answer. Frameworks such as TradingAgents (Xiao et al., 2025) and FinRobot (Yang et al., 2024) split the work between specialist agents, such as analysts, researchers and a risk team, before a final decision is made. Another answer is simpler: check every figure the system shows against the evidence it was given, in plain code, and refuse to show what does not match. This paper compares the two, and their combination.

We ask whether an evidence verifier reduces wrong financial figures in investment recommendations, for a single agent and for a team of three agents, without making the advice less useful. We test this on six official disclosures from five companies listed on the Egyptian Exchange, two of them scanned Arabic documents. Thirty test cases give an investor, a portfolio, a question and the evidence read from the reports; half of them contain a known difficulty, such as a page in thousands next to one in whole pounds or a figure made unreadable. Four conditions (single agent or team, with or without the verifier) answer every case three times with the same free model. All code, prompts, cases and reference figures were fixed in a git tag before the test runs, and the reference figures were read from the reports independently of the system.

The verifier removed every wrong figure. Without it, 22% of single-agent recommendations and 13% of team recommendations showed the investor at least one wrong figure; with it, none of 180 did. Both differences are significant after correction for two comparisons. Coverage of the case's figures went up rather than down, and the share of acceptable actions did not change. The verifier added a third of a model call per run. Without a verifier the team made fewer errors than the single agent and no errors of scale, but with a verifier the two were equally accurate, and the single agent used about 40% of the model calls. A blind human rating of 88 explanations found fewer contradicted statements about the companies with the verifier than without it, though not none, and no sign that the advice suited the investor less well.

The paper makes three contributions:

1. a rule-based evidence verifier for LLM investment recommendations, and a controlled 2×2 evaluation of it in single-agent and multi-agent systems;
2. an evaluation set built from Arabic and English Egyptian disclosures, with reference figures checked against the reports and 15 trap cases taken from difficulties found in real filings;
3. an analysis of the errors that remain, including the accuracy of the report reader the verifier depends on.

We do not claim that the recommendations are profitable or that the verifier makes them suitable for any particular investor. The verifier checks that figures agree with the evidence; it cannot correct a figure the reader misread. The study uses one free model, 30 cases and five companies, and its limits are set out in the Discussion.
