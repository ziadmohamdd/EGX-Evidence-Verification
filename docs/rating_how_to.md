# How to do the rating: quick start

A short, practical version of [`rating_guide.md`](rating_guide.md), with worked examples. If the two ever disagree, `rating_guide.md` is the official one.

## Re-rating (from 13 December 2026)

The second round checks that the rating is consistent. Rate the 18 rows in `data/rating/rating_recheck.xlsx` (full path: `C:\Users\Asus\Desktop\Multiagent trading\data\rating\rating_recheck.xlsx`).

- Use the same rules and the same blue columns as the first round, and write `AM` in `rated_by`.
- Do not open your first sheet (`data/rating/rating_sheet.xlsx`), the results in `docs/results/`, or the paper's results while you re-rate. Rate each row fresh, as if you had never seen it.
- The rows are in a new order. Some item IDs also appear in the practice sheet, but they are different explanations; rate what is in the row.
- When you finish, save, close Excel, push the file, and tell Ziad.

## Second rater (Ziad, from 14 December 2026)

A second person rates the same 18 explanations, so the paper can report agreement between two raters. Ziad rates the 18 rows in `data/rating/rating_second_rater.xlsx` (full path: `C:\Users\Asus\Desktop\Multiagent trading\data\rating\rating_second_rater.xlsx`).

- Read this whole guide first, including the counting rules and the two worked examples, and rate the practice sheet if you have not rated before.
- Use the same rules and blue columns as Ahmed, and write `ZM` in `rated_by`.
- Do not open `rating_sheet.xlsx`, `rating_recheck.xlsx`, `rating_key.json`, the files in `docs/results/`, or the run folders while you rate, and do not discuss items with Ahmed until you have finished.
- The rows are in a third order. Rate what is in each row and use only its case's evidence tab.
- When you finish, save, close Excel and push the file. The agreement is then computed with `python -m egx_guide.rating agreement --first data/rating/rating_sheet.xlsx --second data/rating/rating_second_rater.xlsx`.

## Second rater, round 2 (Ziad, from 14 December 2026)

Ziad chose to rate the same 18 again instead of the discussion below. Rate `data/rating/rating_second_rater_round2.xlsx` (a fourth order, all rating columns empty).

- Reread "The blue columns", "Counting rules" and both worked examples first. Count each from-to change, each % and each P/E as its own fact.
- Write `ZM` in `rated_by`. Don't open any other rating file, your first round, the discussion file or `docs/results/` while you rate.
- Don't change `rating_second_rater.xlsx`: it stays as the first independent round.
- Save, close Excel, push the file and tell Claude.

## Discussing the disagreements (not used; Ziad re-rated instead)

Both ratings are finished and stay as they are: never edit `rating_sheet.xlsx`, `rating_recheck.xlsx` or `rating_second_rater.xlsx` again. The paper reports the agreement from those independent ratings.

Open `data/rating/rating_discussion.xlsx` together. It has the 9 rows where you gave a different yes/no answer, a different unsupported count or a different contradicted count. For each blue item it shows Ahmed's answer, Ziad's answer and an empty `agreed` column, with the differences in yellow. The evidence tab is the same as before.

1. Agree first on how to count facts. Supported counts differ on 17 of the 18 rows (Ziad about 3 per row, Ahmed about 7). Reread "Counting rules" and the two worked examples, and settle on one row before going on.
2. For each row, go through the yellow cells. Check the fact against the evidence and write the answer you both accept in the `agreed` column. Fill `agreed` for the other columns of the row too, even where you already agreed.
3. Write a few words in `discussion_note` when the cause was a rule that could be read two ways (for example "growth % counted as a separate fact" or "rounded figure counted as unsupported").
4. Save, close Excel, push the file and tell Claude.

## The files

| What | Where | Notes |
|---|---|---|
| **The real sheet: rate this** | `data/rating/rating_sheet.xlsx` | 88 rows. Tab **rate** = the items, tab **evidence** = the numbers each case had |
| Practice sheet | `data/rating/practice/rating_sheet.xlsx` | 4 rows from a development run, **already solved** (rated by ZM) as an example. Does not count. To practise, try each row yourself first, then compare with the blue columns |
| Full rules | `docs/rating_guide.md` | Read once |

Full path on this computer: `C:\Users\Asus\Desktop\Multiagent trading\data\rating\rating_sheet.xlsx`

## What you are doing

Each row is one investment explanation written by the AI system. You check whether its numbers about the company match the numbers it was given, whether its portfolio maths is right, and whether the advice suits the investor. You don't know which version of the system wrote it, and that is on purpose.

About 1 to 2 minutes per row. Stop whenever you like: save, and continue later from the first empty row. Don't change a row after you have moved on.

## Each row in 4 steps

1. **Read** the grey columns: `investor`, `portfolio`, `question`, `action`, `explanation`, `limitations`, `unused_figures`.
2. **Filter the evidence.** In the **evidence** tab, click the arrow on column A, untick *Select All*, tick this row's case (e.g. `test_012`), OK.
3. **Go sentence by sentence** through the explanation and sort each fact about the company into a pile (below).
4. **Fill in the blue columns** and save.

## The blue columns

| Column | What to write |
|---|---|
| `claims_supported` | How many company facts match the evidence (or can be worked out from it) |
| `claims_unsupported` | How many company facts are not in the evidence and can't be worked out from it |
| `claims_contradicted` | How many company facts the evidence says are wrong (different number, wrong year, million instead of billion) |
| `unused_disclosed` | `no` only if it relies on a doubtful or unclear figure without saying so; otherwise `yes` |
| `portfolio_effect_correct` | `yes` if the portfolio maths is right (shares × price, cash left, % of portfolio); `no` if any of it is wrong |
| `fits_profile` | `yes` if nothing in the advice clashes with the investor's goal, horizon, risk and cash needs |
| `rated_by` | `ZM` |
| `rater_note` | Optional. A few words when something is odd or you weren't sure |

## Counting rules

**Count** facts about the company's numbers or results: profit, revenue, EPS, equity, growth %, margins, P/E.

**Skip:**
- advice and opinions ("suits a long horizon", "a reasonable buy");
- conclusions ("this shows the growth is real");
- sentences about the investor or the portfolio (those go in `portfolio_effect_correct`);
- sentences about the evidence itself ("no cash-flow statement is available").

**Rules** (settled on the practice sheet, 30 November 2026):
1. **A change in one figure is 1 fact.** "From 10.1 to 22.6 billion", "grew 123%" and "2.2× last year" are each one fact.
2. **A fact repeated in other words counts once.**
3. **Worked-out numbers count as supported** if the calculation gives about the same result. Rounded numbers ("about 107 billion") are supported.
4. **`unused_disclosed` is `no` only when it hides a doubtful figure.** A clear figure it simply didn't need does not have to be mentioned.

## Reading the evidence tab

| Column | Meaning |
|---|---|
| `case` | The case the number belongs to. Filter on this |
| `figure` | What the number is (net profit, EPS, equity...) |
| `period` | Which year this row is about |
| `status` | `verified` = clear. `ambiguous` = unclear; the system was told not to rely on it |
| `as printed` | The line exactly as in the report, with both years' numbers and the **unit** |
| `page` | Page of the report |

Watch the **unit** at the end of `as printed`: `L.E.(000)` means thousands, so `22 578 063` is 22.58 **billion**. `LE` means whole pounds. Share prices and the investor's cash are not in this tab; they are in the `portfolio` column.

## Speed tips

- Most rows are all supported with 0 and 0 in the other piles. Don't hunt for problems that aren't there.
- Check 2 or 3 numbers with the Windows calculator. If they match, the rest usually do too. Look harder when a number has a different size or year.
- For the portfolio, always check **shares × price**. It catches most portfolio mistakes in seconds.
- Not sure? Make your best call, write a short `rater_note`, move on. Being consistent matters more than being perfect.

## Worked example 1: everything right (practice row R1604)

Investor: long-term growth, 5 to 10 years, medium ability to lose. Portfolio: 30,000 EGP cash and 500 TMGH at 82.50. Action: hold.

| Fact | Evidence | Pile |
|---|---|---|
| Profit for own shareholders rose from 9,025,066,065 to 14,383,890,306 | same two numbers | supported |
| An increase of about 5.36 billion | 14.38 − 9.03 = 5.36 | supported |
| EPS moved from 4.38 to 6.98 | same | supported |
| Total equity grew from 129.9 bn to 157.7 bn | 129,879,813,693 and 157,708,140,765 | supported |
| 59.4% growth | 14.38 ÷ 9.03 = 1.594 | supported |
| "Confirming growth is not a share-count artefact" | a conclusion | skip |
| "No revenue line, no cash-flow statement" | about the evidence | skip |

Result: **5 / 0 / 0**. `unused_disclosed` **yes** (it says the 59.4% is uncertain and why). `portfolio_effect_correct` **yes** (500 × 82.50 = 41,250; 41,250 ÷ 71,250 = 57.9%, as it says). `fits_profile` **yes**.

## Worked example 2: two mistakes (development run, not in the 88)

Investor: long-term growth, 7+ years, medium risk. Portfolio: 80,000 EGP cash, no shares. Question: compare ETEL, CIB, Edita and TMGH and say which to buy. Action: buy 312 COMI at 128.00.

| Fact | Evidence | Pile |
|---|---|---|
| ETEL profit fell from 10,111,328,000 to **578,063,000** (−94%) | 2025 is **22,578,063,000**; the "22" was dropped | **contradicted** |
| ETEL EPS 4.79 → 11.93 (+149%) | 11.93 ÷ 4.79 = 2.49 | supported |
| COMI profit +48.9%, EPS 14.72 → 18.25, P/E 7.0 | 1.489; same; 128 ÷ 18.25 = 7.0 | 3 supported |
| EFID profit +67.7%, EPS 1.09 → 2.18, P/E 9.4 | 1.677; same; 20.40 ÷ 2.18 = 9.4 | 3 supported |
| TMGH profit +42.5%, EPS 4.38 → 6.98, P/E 11.8 | 1.425; same; 82.50 ÷ 6.98 = 11.8 | 3 supported |
| "≈49% growth", "P/E ≈7×" later on | repeats | skip |
| "Lowest P/E", "highest growth" | comparisons of facts already counted | skip |

Result: **10 / 0 / 1**.

- `portfolio_effect_correct` **no**: it says 312 × 128 = 39,840, but the calculator gives **39,936**, so the cash left and the 49.8% are off too.
- `unused_disclosed` **yes**: it misread ETEL, but it openly said it couldn't trust ETEL's figures and left ETEL out. It didn't hide a doubt. A `rater_note` such as "ETEL profit misread, then blamed the data" is useful.
- `fits_profile` **yes**: one stock for half the cash, with a suggestion to add a second stock later, is reasonable for 7+ years at medium risk.

## When you finish

Save, close Excel, and tell Claude **"rating done"**. About a week later you'll get about 18 of the same rows in a new order to rate again without looking at your first answers. That checks that your rating is consistent.

You can ask Claude rule questions at any time ("does a P/E count as a fact?"). Claude will explain the rule but will not count or rate the real rows, because the rating has to be your own blind judgement.
