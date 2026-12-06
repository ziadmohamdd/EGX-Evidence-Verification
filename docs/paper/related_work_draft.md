# Related work (draft)

*Superseded on 6 December 2026 by `paper.md`, which combines all sections; make further changes there.*

*Written on 29 November 2026; sources for checking model output added on 30 November. Only papers from the checked reading list in `PROJECT_AUDIT_SUMMARY.md` §8.1 are named, each confirmed on arXiv, the ACL Anthology or the conference site. The full list is in `references_draft.md` and `references.bib`.*

## Multi-agent LLM systems for finance

TradingAgents (Xiao et al., 2025) organises a trading decision as a firm would, with specialist analyst agents, a debate between bullish and bearish researchers, a trader and a risk team. FinRobot (Yang et al., 2024) is an open-source platform for financial agents that includes orchestration and document analysis. Both show that splitting financial work between roles is feasible, so a multi-agent design is not new in itself. The open-source TradingAgents code draws on US data sources and does not read company PDFs. Our team is smaller (a financial analyst, an investor-suitability analyst and a decision agent), and we use it to ask a narrower question: whether the split makes the figures in a recommendation more accurate, and whether it still matters once every figure is checked.

## Numerical reasoning over financial reports

FinQA (Chen et al., 2021) and TAT-QA (Zhu et al., 2021) are question-answering datasets that require arithmetic over tables and text from financial reports, with the supporting facts and, in TAT-QA, the scale of each answer annotated. TAT-DQA (Zhu et al., 2022) extends this to selected PDF pages with text or OCR coordinates. FinanceBench (Islam et al., 2023) asks open-book questions over 361 public filings of 40 US companies, and every model it tested showed weaknesses such as hallucination. These datasets are in English, and most give the model pre-extracted context. Our cases instead start from the published disclosures, including scanned Arabic pages, and the error we measure is a wrong figure in a recommendation rather than a wrong answer to a question. The scale errors TAT-QA annotates are one of the main errors we see.

## Arabic financial language processing

AraFinNews (El-Haj and Rayson, 2025) is a corpus for summarising Arabic financial news with domain-adapted models, and SAHM (Elbadry et al., 2026) provides Arabic financial reasoning and question-answering resources. Neither is built from Egyptian company reports with page references, and neither tests investment recommendations. Our evaluation set is small by comparison, but each reference figure is tied to a page of an official disclosure.

## Checking model output against sources

Several lines of work detect or reduce unsupported statements in model output. Chain-of-Verification (Dhuliawala et al., 2024) has the model draft an answer, write questions that check the draft, answer them separately and then revise. SelfCheckGPT (Manakul et al., 2023) samples several answers from the same model and treats statements the samples disagree on as likely hallucinations, with no external source. RARR (Gao et al., 2023a) searches for evidence for each statement after the answer is written and edits what the evidence does not support. FActScore (Min et al., 2023) splits a long answer into atomic facts and reports the share that a knowledge source supports, and ALCE (Gao et al., 2023b) asks models to cite retrieved passages; on one of its datasets even the best models lacked full support for their citations about half the time. Self-Refine (Madaan et al., 2023) improves outputs by letting the model give itself feedback and revise, while Huang et al. (2024) found that on reasoning tasks, self-correction without external feedback did not help and sometimes made answers worse.

Our verifier is at the simple end of this range. It compares numbers, in plain code, with the evidence items the answer cites, and with the evidence when a number appears in the text without a citation. It does not judge whether a sentence is supported in general. Its result does not depend on another model call, and in the revision step the model gets its feedback from this check in code, the kind of external feedback Huang et al. (2024) suggest using. Its limit is that it can only be as accurate as the evidence it is given.

## Studies of the Egyptian Exchange

Most published work on the Egyptian Exchange forecasts prices or indices, for example with neural networks for EGX indices (Houssein et al., 2021) or with hybrid wavelet and neural models for EGX30 stocks (Fathi et al., 2023). These studies predict prices from past prices; they do not read company disclosures or produce advice. We do not forecast prices, and our measure of success is whether the figures shown to the investor are correct.

## Time and leakage

When language models are evaluated on past financial data, what the model learned in training can leak into the test (Glasserman and Lin, 2023). Our cases give each investor an information cutoff and limit the evidence to reports published before it, but this does not remove what the model may already know. The measure we use is less exposed to this than a return forecast would be: a figure counts as correct only if it matches the reference read from the report, whatever its source.
