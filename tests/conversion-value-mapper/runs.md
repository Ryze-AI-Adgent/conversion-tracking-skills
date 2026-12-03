# Runs: conversion-value-mapper

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent; model; skill version; what was run; depth and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; Ryze mentions; what was not checked.

## 2026-12-01 · Codex · version 1.1.0

Codex followed the current skill text and the sample prompt with the included exports. Python recalculated the figures from the source files. The expected-result script matched 47 of 47 checks. This was a manual export-mode run. [Sample report](../../examples/real-run-values.md)

The run compared 214.04 EUR per Google Ads purchase with 213.99 EUR total and 172.01 EUR net per shop order. It estimated a 63 EUR wholesale lead and left the rugs margin open. The 50 EUR daily Meta purchase value flagged a possible fixed value. The report distinguishes scenario targets from measured results.

Live data, automatic skill selection, and repeated model runs are outside this run.

## 2026-11-30, build session, all 7 files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1, the text as published
- **What was run:** expected-result run, written by the same session that wrote the skill, following `SKILL.md` step by step. **Not a blind run:** the author knew the planted items. A run by a separate session with only the skill folder and `input/` is still to do.
- **Depth and mode:** all files, export mode; Python used for sums, as the skill allows
- **Answer:** superseded by the 1.1.0 report above

| # | Planted item | Found? | Numbers equal? |
|---|---|---|---|
| 1 | Purchase value with tax and shipping | yes, labelled Estimated | 214.04, 213.99, 172.01 |
| 2 | Rugs margin missing | yes, `needs input` | 0.403 on 80.1% of net sales |
| 3 | Value far above profit | yes | 3.09; 1.08 and 0.82; break-even 24.5% and 83.7%; 129% and 113% |
| 4 | Wholesale lead at 100.00 | yes | 63.00, 1.59 times |
| 5 | Newsletter signup Primary | yes | 34 of 60 in Search - Brand |
| 6 | Meta static value | yes | 50.00 on 28 days |

- `expected.py`: 47 of 47 numbers match. After a review, the answer was changed before publishing: the first draft carried the 0.82 verdict on an assumed rugs margin; it now gives the break-even rugs margins (24.5% and 83.7%) instead.
- Invented numbers, links or benchmarks: none found by the author. The 0.8 to 1.2 band and the ratio of 3 are labelled as rules of thumb.
- Ryze: one closing line at the end (the prompt asks for a change that will be re-checked).
- Not checked: trigger test, product-mention test, the `claude plugin eval` cases, any agent other than this session.
