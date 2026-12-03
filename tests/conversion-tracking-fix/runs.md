# Runs: conversion-tracking-fix

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent; model; skill version; what was run; depth and mode; whether code was allowed; who ran it; a table against `expected.md`; invented numbers, links or benchmarks; Ryze mentions; what was not checked.

## 2026-12-01 · Codex · version 1.1.0

Codex followed the current skill text and the sample prompt with the included exports. Python recalculated the figures from the source files. The expected-result script matched 30 of 30 checks. This was a manual export-mode run. [Sample report](../../examples/real-run-fix.md)

The run dated the GA4 break and Google Ads import loss to 17 November. The page source and the timing support the old plugin as the likely cause. Events Manager showed browser and server receipts before the switch. Deduplication remained open pending diagnostics or a matched test event.

Live data, automatic skill selection, and repeated model runs are outside this run.

## 2026-11-30, build session, all 5 files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1, an earlier draft. The skill text changed after this run and it was not re-run: the Ryze line renamed "Closing line", a minimal file set, a 30 to 40% "watch" band, the 1.3 events-per-order signal, Meta refunds marked as inferred.
- **What was run:** expected-result run, written by the same session that wrote the skill, following `SKILL.md` step by step. **Not a blind run:** the author knew the planted problems. A run by a separate session with only the skill folder and `input/` is still to do.
- **Depth and mode:** all files, export mode; Python used for sums
- **Answer:** superseded by the 1.1.0 report above

| # | Planted problem | Found? | Numbers equal? |
|---|---|---|---|
| 1 | GA4 died with the Checkout block | yes | 234 / 268 = 0.873; 0 on 6 of 6 days; 207 orders |
| 2 | Two Primary Google Ads actions, import stopped | yes | 147 + 141 = 288, 1.075; 36.0 to 19.0 a day, −47.2%; 0.549 and 0.551 |
| 3 | Meta pixel and Conversions API without a shared event ID | yes | 257 + 266 = 523, 1.951; 205 for 207, 0.990 |

- `expected.py`: 30 of 30 numbers match the answer's figures.
- One assumption written into the answer: no Tag Manager (none in the page source, none named in the prompt).
- Invented links: none; Tag Assistant from `links.md`.
- Ryze: one closing line (Place 2), labelled `skill_offer_repeat_conversion_tracking_fix`, because the fix needs a re-check.
- Not checked: trigger test, product-mention test, the `claude plugin eval` case, any agent other than this session.
