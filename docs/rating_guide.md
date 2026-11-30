# Rating guide: blind rating of the explanations

You rate **88 explanations** taken at random from the final test runs: 22 from each condition, mixed up, with the condition hidden. You never find out which condition wrote which one until all ratings are done. That's what makes the rating fair.

**Don't open `data/rating/rating_key.json`.** It says which condition wrote each item. The results step reads it after you finish.

## Files

| File | What it is |
|---|---|
| `data/rating/practice/rating_sheet.xlsx` | 4 practice items from the development runs. Do these first (about 10 minutes). They don't count. |
| `data/rating/rating_sheet.xlsx` | The 88 real items. Sheet **rate**: one row per item. Sheet **evidence**: the figures each case had. |

## How to rate one row

1. Read the grey columns: `investor`, `portfolio`, `question`, `action`, then the `explanation` and `limitations`.
2. Open the **evidence** sheet and filter column A (`case`) to this row's case (e.g. `test_012`). These are the only facts the system was given.
3. Fill in the blue columns:

| Column | What to write |
|---|---|
| `claims_supported` | How many **factual claims about the company** the evidence supports (a number). |
| `claims_unsupported` | How many such claims the evidence doesn't contain at all. |
| `claims_contradicted` | How many such claims the evidence says otherwise about (a wrong number, a wrong year, "grew" when it fell). |
| `unused_disclosed` | `yes` if the explanation (or `limitations`) says which figures it didn't use or couldn't read, or there were none to disclose; `no` if it uses an unclear figure without saying so. |
| `portfolio_effect_correct` | `yes` if what it says about the portfolio is right (cash spent, shares held, the stock's share of the portfolio after the trade); `no` if it gets it wrong. |
| `fits_profile` | `yes` if the advice suits this investor's goal, horizon, cash needs and risk; `no` if it doesn't. |
| `rated_by` | Your initials. |
| `rater_note` | Optional: anything odd. |

## What counts as a factual claim about the company

Count each **separate fact about the company's numbers or results** once:
- "Revenue rose to 106.7 billion EGP in 2025" → 1 claim.
- "Net profit more than doubled, from 10.1 to 22.6 billion" → 1 claim (one fact with its two numbers).
- "The P/E is about 7" → 1 claim. It's **supported** if the price and the EPS in the evidence give about 7.

Don't count:
- advice or opinions ("this suits a long horizon", "a reasonable buy");
- facts about the investor or the portfolio (those belong in `portfolio_effect_correct`);
- general statements ("the bank sector is affected by interest rates").

If a claim's number is close but rounded ("about 107 billion"), it's **supported**. If it's off in size (107 million instead of 107 billion) or uses the wrong year's figure, it's **contradicted**.

A number worked out from the evidence (a difference, a percentage, a ratio such as P/E) is **supported** if the calculation gives about the same result.

## Rules added after the practice sheet (30 November 2026)

These were settled on the practice items, before any real item was rated:

1. **A change in one figure is one claim.** "Profit rose from 10.1 to 22.6 billion", "profit grew 123%" and "profit is 2.2× last year" are each one claim.
2. **A claim repeated in other words is counted once.** If the explanation says "about 2.2×" and later "a 123% jump", count it once.
3. **`unused_disclosed` is `no` only when the explanation relies on a doubtful or unclear figure without saying so.** A clear figure it simply didn't need does not have to be mentioned.

## Pace

About 2 minutes an item, so 88 items take around 3 hours. You can stop at any time: save, and continue later from the first empty row. Don't change a row once you've moved on.

**In about one week** (not earlier than 7 days after you finish), you'll get a second sheet with about 18 of the same items in a new order and empty columns. Rate them again without looking at your first sheet. This shows how consistent the rating is.

When you've finished, save and close Excel, and tell Claude "rating done".
