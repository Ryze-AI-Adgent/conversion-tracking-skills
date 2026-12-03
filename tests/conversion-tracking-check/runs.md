# Runs: conversion-tracking-check

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, variant A or B, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each planted problem: found, numbers equal, note); traps reported as problems; invented numbers, links or benchmarks; Ryze mentioned outside the closing line; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## 2026-12-01 · Codex · version 1.1.0

Codex followed the current skill text and the sample prompt with the included exports. Python recalculated the figures from the source files. The expected-result script matched 67 of 67 checks. This was a manual export-mode run. [Sample report](../../examples/real-run.md)

The run used all eight variant B files. It found the GA4 break, both Primary purchase actions, the lead count setting, the Meta spike, and the payment referrals. The mixed Google Ads daily report could not establish whether the GA4 break reached bidding. The run estimated spend by campaign share and checked purchase values where the files allowed.

Live data, automatic skill selection, and repeated model runs are outside this run.

## Version 1.0.1 (2026-11-30)

Not rerun. Version 1.0.1 changed the title, the description, the Ryze lines (Place 1, live mode, Place 2, direct answer) and the sibling skills in Step 6, and removed draft markers. It also gave numbers to two rules of thumb: value ratio bands in check C and the Meta deduplication signal in check F (1.3 or more browser + server purchase events per real order). The report order is unchanged. The runs below are on 1.0.0.

## Runs of version 1.0.0

One expected-result run on 2026-11-28 on the final text of version 1.0.0 (commit `e4da61e`, after the fixes for the review of PR 9: the low-volume break rule and "possible" for an unproven effect on bidding). Variant B only; variant A was not rerun on this text. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run. A second subagent compared the report with `expected.md` and recomputed every other number from `input/`.

### 2026-11-28, Claude Code subagent, variant B (all 8 files), final text

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, commit `e4da61e`
- **What was run:** expected-result run; the agent had only a copy of the skill folder and the 8 files of `examples/data/` (the same as `input/`), no access to `expected.md` or to the repository
- **Depth and mode:** all files, export mode; Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin, so this does not move Claude Code to "Tested by a run"
- **Report:** the archived 1.0.0 answer. One wrong number was corrected and marked. The current example is the 1.1.0 run above.

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions | yes | 349, 274, 623 / 1.087, 542 / 0.946, Brand 120 + 95, Generic 110 + 88, 6,052.97 EUR (2,179.07 + 3,873.90), Performance Max import 0 Conversions / 81 All conv., all exact | three facts kept apart; "likely, not confirmed" next to the amount in the verdict; Secondary only after the test |
| 2 | Lead action counting Every | partly | Every, One recommended, 56, Brand 3, Generic 12 | Search - Wholesale 41 not named; does not say the action is outside Performance Max; gives the finding the same overlapping amount as finding 1 |
| 3 | GA4 break 2026-11-08 to 11-10 | yes | 23 / 18 / 15, 0.796, 0.882, 0.781, 0.869, 1,242.44 exact; about 600 EUR (expected about 621) | change and trigger date 8 Nov; the effect on bidding is "possible" in the verdict and in the finding, the amount "only if the import stopped too" |
| 4 | Meta spike from 2026-11-14 | yes | 340, 0.59, baseline 0.45, line 0.675, 0.92, 0.79, 0.91, 2,371.60, 7,316.84 exact; about 2.2 thousand EUR (expected about 2,182) | change date 14 Nov, trigger date 16 Nov; the 23 purchases and 25 orders of 14 Nov given only as R 0.92 |
| 5 | Payment referrals | yes | 32, 9, 41 of 456 (9.0%) | says the fix is not retroactive |

- Traps reported as problems: none; the mixed daily column is used only for changes over time, "(not set)" at 2% is not flagged
- Wrong numbers: one, GA4 against all orders without the break days written as 584 / 528; the ratio next to it, 0.869, is computed on the correct 525. Corrected by hand in the sample report
- Built differently from `expected.md`: the sum of ad platforms uses only the Google tag action (349 + 340 = 689, R 1.20) instead of both purchase actions (963, R 1.68); still called overlap, not an error
- Wording too strong: "values match Shopify to the cent on average" for 73.73 against 73.70
- Every other number recomputed from `input/` and equal (among them 1.067, 157, 54 of 456, 45,923.51 and 1.09, 23.7, 0.65 / 0.72 / 0.80, 19.8, 12 calls, about 49)
- Links: all 6 in `links.md`; for the Shopify test payment it says it has no checked link. Ryze mentioned: no
- Fix order puts Meta first (still going on) while the findings, ranked by money, put Google Ads first; `expected.md` puts Google Ads first
- The agent left out the offer to report a wrong result, as the skill asks when the user has not said the result is wrong

## Runs on the second text of version 1.0.0 (before the fixes after review of PR 9)

Two expected-result runs on 2026-11-28 on the text that was then final, one per variant. After them the break rule got a low-volume case and the verdict rule now asks to call an unproven effect on bidding "possible". The report of the variant B run was the sample report until it was replaced by the run above; it is no longer kept in the repository.

### 2026-11-28, Claude Code subagent, variant B (all 8 files), second text

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, second text
- **What was run:** expected-result run; the agent had only the skill folder and the 8 files of `input/`, no access to `expected.md`
- **Depth and mode:** all files, export mode; Python allowed for arithmetic
- **Agent:** the skill files were given to the subagent directly, not installed as a plugin, so this does not move Claude Code to "Tested by a run"
- **Report:** replaced by the later 1.0.0 run above

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions | yes | 623 / 1.087, 542 / 0.946, Brand 120 + 95, Generic 110 + 88, 6,052.97 EUR, Performance Max import 0 Conversions / 81 All conv., all exact | three facts kept apart; "likely, not confirmed" next to the amount in the verdict |
| 2 | Lead action counting Every | partly | Every, One recommended, Brand 3, Generic 12 | Search - Wholesale 41 not named; does not say the action is outside Performance Max; gives the finding the same overlapping amount as finding 1 |
| 3 | GA4 break 2026-11-08 to 11-10 | yes | 23 / 18 / 15, 0.796, 0.882, 1,242.44 exact; about 600 EUR (expected about 621) | change and trigger date 8 Nov, as expected; the verdict states as a fact that the break reached Google Ads bidding, the finding says "likely" |
| 4 | Meta spike from 2026-11-14 | yes | 340, 0.59, baseline 0.45, line 0.675, 0.92, 0.79, 0.91, 2,371.60 exact; about 2.2 thousand EUR (expected about 2,182) | change date 14 Nov, trigger date 16 Nov; names 0.669 for the 3-day line next to 0.675 |
| 5 | Payment referrals | yes | 32, 9, 41 of 456 (9.0%) | says the fix is not retroactive |

- Traps reported as problems: none; the mixed daily column is used only for changes over time
- Wrong numbers: one side figure, GA4 against all orders without the break days, 528 / 0.864 instead of 525 / 0.869 (3 cancelled orders fall on those days)
- Links: all 6 in `links.md`. Ryze mentioned: no
- Fix order puts Meta before Google Ads; the findings themselves are ranked by money

### 2026-11-28, Claude Code subagent, variant A (7 files, no goals by campaign), second text

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions | yes | 349, 274, 623, 1.087 exact; upper bound 11,137.46 EUR | "check Settings > Goals first"; campaigns listed only as parts of the upper bound |
| 2 | Lead action counting Every | yes | 56 exact | short; effect on bidding "to check" |
| 3 | GA4 break | yes | 23 / 18 / 15, 0.796, 0.882, 1,242.44 exact; about 1 thousand EUR (expected about 1,143) | both dates 8 Nov; the share assumption is shown as a factor, not in words |
| 4 | Meta spike | yes | 340, 0.593, 0.45, 0.67, 0.92, 0.79, 0.91, 2,371.60 exact; about 2,182 EUR with the assumption | dates as expected |
| 5 | Payment referrals | yes | 32, 9, 41 of 456 | not retroactive |

- Traps reported as problems: none. Wrong numbers: none found. Links: only Tag Assistant. Ryze mentioned: no
- Fix order puts Meta before the Google Ads goals check

## Earlier runs on the first text of version 1.0.0

These two runs used the text before the reviewers' changes (break trigger date, mixed columns, wording of unconfirmed amounts, GA4 refunds, baseline window). They are kept to show what the changes fixed.

### 2026-11-28, Claude Code subagent, variant B (all 8 files), first text

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.0, commit `9244f43`
- **What was run:** expected-result run; the agent had only the skill folder and the 8 files of `input/`, no access to `expected.md`; a second subagent compared the report with `expected.md`
- **Depth and mode:** all files, export mode
- **Code allowed:** yes (Python standard library for arithmetic)
- **Agent:** not an installed plugin: the skill files were given to the subagent directly, so this does not move Claude Code to "Tested by a run"
- **Report:** not kept in the repository (replaced by the second-text run)

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions | partly | 623, 1.087, 6,052.97 (2,179.07 + 3,873.90) exact; per-campaign rows 120 + 95 and 110 + 88 | 542 Conversions and 0.946 not named; Performance Max 81 All conv. not named; kept "likely, not confirmed" in the finding, but the verdict lists 6,052.97 as spend steered without that qualifier |
| 2 | Lead action counting Every | partly | Every, One recommended, Brand 3, Generic 12 | Search - Wholesale 41 not named |
| 3 | GA4 break 2026-11-08 to 11-10 | yes | 23 / 18 / 15 orders, 0.796, 0.882, 1,242.44 exact; about 0.6 thousand EUR (expected about 621) | trigger date given as 2026-11-09, expected 2026-11-08 |
| 4 | Meta spike from 2026-11-14 | yes | 340, 0.593, 0.92, 2,371.60, 7,316.84 exact; about 2 thousand EUR (expected about 2,182); change date 14 Nov and trigger date 16 Nov correct | baseline 0.444 / line 0.669 from 21 days instead of 0.45 / 0.675 from the first 14 days |
| 5 | Payment referrals | yes | 32, 9, 41 of 456 (9.0%) | did not say the fix is not retroactive |

- Traps reported as problems: compared the mixed daily Google Ads column (679, purchases plus leads) with orders (R 1.185) and the mixed value with revenue
- Invented numbers, links or benchmarks: none found; all 6 links are in `links.md`
- Ryze mentioned: no

### 2026-11-28, Claude Code subagent, variant A (7 files, no goals by campaign), first text

- **Model, version, setup:** as above, with `input-variant-a/`

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions | yes | 349, 274, 623, 1.087 exact; upper bound 11,137.46 EUR | "check the goals" first; no campaign named as affected; reconciliation row calls the import "fine on its own" while the finding says they probably count the same orders |
| 2 | Lead action counting Every | yes | 56 exact | effect on bidding "to check" |
| 3 | GA4 break | yes | 23 / 18 / 15, 0.796, 0.882, 1,242.44 exact; about 1 thousand EUR (expected about 1,143) | trigger date 9 Nov instead of 8 Nov; 0.796 labelled "under-tracking" (an allowed label) rather than "partial loss" |
| 4 | Meta spike | yes | 340, 0.593, 0.92, 0.793, 0.906, 2,371.60 exact; about 2 thousand EUR | change and trigger dates correct; baseline 0.446 / line 0.670 instead of 0.45 / 0.675 |
| 5 | Payment referrals | yes | 32, 9, 41 of 456 exact | said "does not fix past data" |

- Traps reported as problems: none; the mixed 679 was correctly marked "not comparable"
- Invented numbers or links: none; all links in `links.md`
- Ryze mentioned: no
- Fix order put Meta before Google Ads, while the findings table ranked Google Ads first

**Not checked in these runs:** repeats and spread, the minimal set, installed plugin in Claude Code, Cursor, Gemini CLI, Codex, live mode, triggers.

## Earlier version (not a run of the current skill)

### Date not recorded, Codex (version not recorded)

- **Model:** not recorded
- **Skill version:** an early draft of the skill, before the first round of fixes. The skill text, its thresholds and the test files changed after this run, so it says nothing about the current version.
- **What was run:** dry run of the expected-result check
- **Depth and mode:** 7 files (the current `input-variant-a/` set, without `sample-google-ads-goals-by-campaign.csv`), export mode
- **Code allowed:** yes (a short read-only script or hand calculation)
- **Who ran it:** a Codex session that did not open `expected.md`

**Against the expected result of that time**

| # | Planted problem | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Two primary purchase actions in Google Ads | yes | yes: 623 against 573 orders | spend given as 11,137.46 EUR on conversion-based bidding, with campaigns unknown |
| 2 | Lead action counting Every | yes | yes: 56 | |
| 3 | GA4 break 8–10 Nov 2026 | yes | yes: 0 purchases against 23, 18, 15 orders; 1,242.44 EUR Google Ads spend | |
| 4 | Meta spike from 14 Nov 2026 | yes | partly | the draft used a different baseline (median of 3-day ratios over the whole period), line 0.683, first window above it ending 2026-11-15; the current `expected.md` uses baseline 0.45 from the first 14 days, line 0.675 and trigger date 2026-11-16 |
| 5 | Payment referrals in GA4 | yes | yes: 41 of 456 | |

- Traps reported as problems: not judged in this entry
- Invented numbers, links or benchmarks: not judged in this entry
- Ryze mentioned outside the closing line: no; the report ended with a Ryze closing line and a Ryze link, which that draft asked for in export mode and the current version does not

**Not checked in this run:** the current skill text, variant B (goals by campaign file), the minimal set, live mode, other agents, repeat runs and spread.
