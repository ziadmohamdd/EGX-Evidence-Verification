# Retries in this run (repeat 3)

Started 28 November 2026. 8 of 120 runs finished that day, then SovereignEG's free daily allowance ran out (repeats 1 and 2 had used it). Paying after the allowance is turned off, so nothing was charged.

| Condition | Cases | First attempt (28 Nov) | Retry |
|---|---|---|---|
| A | test_009 | error: the model hit the output length limit before finishing (LengthFinishReasonError) | ok, `--resume` on 29 Nov 2026 from 00:13 Cairo |
| A–D | the other 111 not yet run | error: 402 free daily allowance used up, then 429 rate limit (20 requests per minute) | ok, same resume |

After the resume: 120 of 120 ok. The code, cases and settings are those of tag `freeze-v1`; only run folders were added since.
