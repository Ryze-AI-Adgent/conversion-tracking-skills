# Runs: attribution-reconciler

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent; model; skill version; what was run; depth and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; Ryze mentions; what was not checked.

## 2026-12-01 · Codex · version 1.1.0

Codex followed the current skill text and the sample prompt with the included exports. Python recalculated the figures from the source files. The expected-result script matched 89 of 89 checks. This was a manual export-mode run. [Sample report](../../examples/real-run-reconcile.md)

The run matched 57 shop orders to GA4 and found one repeated row, one test order, and seven missing orders. It reconciled 75 platform claims with 64 real orders. The 11 daily excess claims are provisional because Meta’s reporting date basis is missing. The run calculated three credit views and left incrementality unavailable.

Live data, automatic skill selection, and repeated model runs are outside this run.

## 2026-11-30, build session, all 4 files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1, an earlier draft. The skill text changed after this run and it was not re-run: "double-count rate" renamed "claims-to-orders ratio", the scaled view described as a proportional split, the paid media for Meta listed, the Ryze line renamed "Closing line".
- **What was run:** expected-result run, written by the same session that wrote the skill, following `SKILL.md` step by step. **Not a blind run:** the author knew the planted items. A run by a separate session with only the skill folder and `input/` is still to do.
- **Depth and mode:** all files, export mode; Python used for sums, as the skill allows
- **Answer:** superseded by the 1.1.0 report above

| # | Planted item | Found? | Numbers equal? |
|---|---|---|---|
| 1 | Test and cancelled orders | yes | 66 rows, 1214 and 1239 excluded, 64 orders, 5,125.61 EUR |
| 2 | `#1203` against `1203` | yes | 57 matched, 0.891 |
| 3 | Duplicate GA4 transaction 1230 | yes | 1 row, 54.34 EUR |
| 4 | Test order in GA4 | yes | 1214, 1.00 EUR |
| 5 | Orders GA4 missed | yes | 7, 470.68 EUR |
| 6 | Meta in USD | yes | 1,932.00 and 3,776.77 EUR at 0.92 |
| 7 | Overlap of the platforms | yes | 75, 1.172, lower bound 11 |

- `expected.py`: 89 of 89 numbers match. Adding the derived numbers (campaign and scaled cost per order, daily rows) to the script caught one rounding slip in the first draft of the answer: scaled Google Ads cost per order 63.77 instead of 63.76, corrected before publishing.
- Invented numbers, links or benchmarks: none found by the author; the GA4 match rate was compared with the GA4 band of `conversion-tracking-check`, labelled as a rule of thumb.
- Ryze: no mention (the prompt names no repetition).
- Not checked: trigger test, product-mention test, the `claude plugin eval` case, any agent other than this session.
