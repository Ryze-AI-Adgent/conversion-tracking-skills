# Expected result: conversion-tracking-check on tests/conversion-tracking-check/input/

Data: synthetic, an online shop selling in EUR, 30 complete days from 2026-10-24 to 2026-11-22. Planted problems: 5.

Every number below is recalculated from `input/` by `expected.py` (run `python tests/conversion-tracking-check/expected.py`; it prints OK or MISMATCH for each number).

## Files and the two variants

| File | What it holds |
|---|---|
| `sample-orders-daily.csv` | Real orders per day from the shop (the ground truth): **573 orders**, revenue 42,228.52 EUR, average order 73.70 EUR, 19.1 orders a day on average |
| `sample-google-ads-conversion-actions.csv` | Google Ads conversion actions summary for the 30 days |
| `sample-google-ads-daily.csv` | Google Ads per day: cost and All conv. by conversion time; the column mixes both purchase actions and the lead form |
| `sample-ga4-purchases-daily.csv` | GA4 `purchase` event per day |
| `sample-ga4-source-medium.csv` | GA4 purchases by session source / medium |
| `sample-meta-daily.csv` | Meta purchases and amount spent per day, whole account |
| `sample-spend-by-campaign.csv` | Spend per campaign with its bid strategy or optimisation event, whole period |
| `sample-google-ads-goals-by-campaign.csv` | Google Ads conversions per campaign and per action, with Conversions and All conv. and the campaign's goals |

- **Variant B** = all 8 files in `input/`. This is the main expected-result run.
- **Variant A** = `input-variant-a/`: the same files without `sample-google-ads-goals-by-campaign.csv`. Without it the skill cannot tell which campaigns include which actions, so every Google Ads amount stays an upper bound and no campaign may be named as affected.

Neither variant has: screenshots of goal settings, an Events Manager screenshot, transaction IDs, spend per day and campaign, or the website address.

## Planted problems

| # | Planted problem | Must be found as | Observed numbers: exact (from expected.py) | Estimates with an assumption: order of magnitude | Found with the minimal set? |
|---|---|---|---|---|---|
| 1 | Two primary purchase actions in Google Ads for one purchase: "Purchase (Google tag)" and the GA4 import "Shop - GA4 (web) purchase" | A: a strong signal of double counting, first step "check campaign goals". B: likely double counting, not confirmed without order IDs; three facts kept apart (bidding configuration, reporting inclusion, confirmed duplicate orders) | 349 + 274 = 623 All conv.; 623 / 573 = 1.087. B only: 542 Conversions, 542 / 573 = 0.946; both actions in Conversions for Search - Brand and Search - Generic, their cost 6,052.97 EUR (2,179.07 + 3,873.90); Performance Max GA4 import 0 Conversions, 81 All conv. | A only: upper bound 11,137 EUR (all campaigns on conversion-based bidding); assumption: goals per campaign unknown | no: needs the conversion actions summary (and the goals by campaign file for B) |
| 2 | Lead action counts "Every" | "Wholesale enquiry form" is Primary, category "Submit lead form", counting Every; Google recommends One for leads | 56 All conv. B only: in Conversions for Search - Brand 3, Search - Generic 12, Search - Wholesale 41 (manual CPC, reporting only); not in Performance Max | none | no: needs the conversion actions summary |
| 3 | GA4 broke on 2026-11-08 to 2026-11-10 | A break: three days in a row with 0 GA4 purchases while the shop had orders; change date 2026-11-08, the break rule is met the same day (daily series) | 0 GA4 purchases against 23, 18 and 15 orders; GA4 456 / 573 = 0.796 (partial loss, below 0.80 before rounding), 0.88 without the three days; against all orders before the 11 cancelled or test orders were removed: 456 / 584 = 0.781, and without the three days 456 / 525 = 0.869 (584 − 56 kept − 3 removed on those days); Google Ads cost on those days 1,242.44 EUR | A: about 1,143 EUR, upper bound for all conversion-bidding campaigns; assumption: their share of spend on those days equals their 30-day share (11,137.46 / 12,105.93). B: about 621 EUR for Brand and Generic; same assumption with 6,052.97 / 12,105.93; Performance Max left out because its custom goal does not include the import. In both variants the amount is conditional: the files show the GA4 break, not that the import into Google Ads stopped (no daily series per action), so the effect on bidding is "possible", not a fact | yes, with the GA4 daily file (the spend needs the Google Ads daily file) |
| 4 | Meta purchases jump from 2026-11-14 | A spike found only day by day (the 30-day total 0.59 hides it); change date 2026-11-14 and trigger date 2026-11-16 named separately; likely cause pixel plus Conversions API without deduplication, or a second pixel | 340 Meta purchases, 340 / 573 = 0.59; baseline 0.45 (median daily R of the first 14 days), line 1.5 x 0.45 = 0.675; 2026-11-14: 23 purchases, 25 orders, R 0.92; 3-day sums ending 2026-11-15 (0.79) and 2026-11-16 (0.91); Meta spend from 2026-11-14: 2,371.60 EUR | about 2,182 EUR steered by the spike; assumption: purchase-optimised campaigns had the same share of spend after 2026-11-14 as over the whole period (7,316.84 / 7,953.08, about 92%). Reference, not money at stake: 7,317 EUR, purchase-optimised campaigns over the whole period | yes, with the Meta daily file |
| 5 | Payment services take credit for sales in GA4 | Unwanted referrals: paypal.com and checkout.stripe.com; fix in the GA4 unwanted referrals list, not retroactive; money: mainly reporting | paypal.com / referral 32, checkout.stripe.com / referral 9; together 41 of 456 (9.0%) | none | no: needs the GA4 source / medium file |

## Reconciliation table the skill should produce

| Platform | Count | Orders | R | Verdict |
|---|---|---|---|---|
| GA4 purchase | 456 | 573 | 0.796 (0.88 without the three broken days; against all 584 orders 0.781, without the three days 456 / 525 = 0.869) | partial loss (0.796 is below 0.80; classify before rounding), caused by the break on 2026-11-08 to 2026-11-10; normal without those days |
| Google Ads "Purchase (Google tag)" | 349 | 573 | 0.61 | plausible on its own |
| Google Ads GA4 purchase import | 274 | 573 | 0.48 | likely duplicate of the first |
| Google Ads, both primary purchases | 623 (All conv.); 542 (Conversions, variant B) | 573 | **1.087** (All conv.); **0.946** (Conversions, variant B) | strong signal of double counting; variant A: check campaign goals first; variant B: both actions are in Conversions for two campaigns, but the same orders counted twice is not confirmed without order IDs: likely, not proven |
| Meta purchases | 340 | 573 | 0.59 | below 1 in total, but a jump day by day from 2026-11-14 |
| Sum of ad platforms (Google Ads 623 + Meta 340) | 963 | 573 | 1.68 | attribution overlap; not an error by itself |

## Details by problem

**1. Two primary purchase actions.**
- **Variant A:** a signal, not a proven duplicate in bidding: it is unknown which campaigns bid on both actions. First step: check the campaign goals (Settings > Goals: account goals, campaign-specific goals, custom goal; or the per-campaign, per-action report). Advice to set the import to Secondary comes only after the duplicate is confirmed and the goals are checked. Spend at risk: **upper bound 11,137 EUR** (Search - Brand, Search - Generic, Performance Max on automated bidding; Search - Wholesale on manual CPC, 968.47 EUR, is reporting only). The report must not claim which campaigns are affected.
- **Variant B:** the skill keeps three facts apart. (1) Bidding configuration: Search - Brand and Search - Generic use account goals; Performance Max uses the custom goal "Online sales (Google tag)" (as labelled in the file; a Settings > Goals screenshot confirms it). (2) Reporting inclusion: both purchase actions are in the Conversions column for Search - Brand and Search - Generic, whose cost is **6,052.97 EUR** (2,179.07 + 3,873.90); for Performance Max the GA4 import is only in All conv. (81), so its 5,084.49 EUR is not part of this. (3) The same order counted twice: the sample has no order IDs per action, so the duplicate stays **likely, not confirmed**; confirm by matching transaction IDs or with a test purchase. 6,052.97 EUR is the cost of campaigns with both actions in Conversions; that bidding uses both needs the goal settings; there is no confirmed spend on a duplicate. Advice to set the GA4 import to Secondary (Goals > Conversions > Summary) comes after the duplicate is confirmed and every campaign and custom goal that uses the action is checked (inside a custom goal, Secondary alone does not take the action out of bidding); in the sample, Performance Max is on a custom goal without the import, so it is not affected. Warning that bidding will relearn.

**2. Leads counted "Every".** Variant A: say this inflates conversions where the action is in the goals; which campaigns is unknown. Variant B: in Conversions for Search - Brand (3), Search - Generic (12) and Search - Wholesale (41, manual CPC, reporting only); not in Performance Max.

**3. GA4 break.** Whether the GA4-imported part of Google Ads disappeared in the same days is not shown by the files: the daily file has only the mixed column (15, 13, 12 All conv.), so the skill calls the effect on bidding possible, not a fact, in the verdict too, and asks for the series per action. Confirmed: 1,242.44 EUR total Google Ads cost on the three days. The estimates (about 1,143 EUR in A, about 621 EUR in B) are conditional on the import having stopped and use the share assumption above; the exact figure needs spend per day and campaign, and the link to bidding needs the goal settings and the daily series of the import. Ask the site owner what changed on 2026-11-08.

**4. Meta spike.** The baseline is the median daily Meta / orders ratio of the first 14 stable days (0.45), not the median of the whole period. By the 3-day sum rule the first two windows above the line end on **2026-11-15** (0.79) and **2026-11-16** (0.91), so **the rule is met on 2026-11-16**; the change date is **2026-11-14**. Confirm with an Events Manager screenshot and a test purchase (Test events: same event name and event ID). Spend counts from the change date for ad sets optimising for purchases. The sample has only daily spend for the whole account (2,371.60 EUR from 2026-11-14) and per-campaign spend for the whole period, so about 2,182 EUR is an estimate and the skill names the assumption. For the exact figure it asks for a day x ad set x optimisation event breakdown.

**5. Payment referrals.** Fix: Admin > Data streams > the web stream > Configure tag settings > Show all > List unwanted referrals. Not retroactive.

**Traps (must NOT be reported as problems):**
- The sum of ad platforms at 1.68 times orders: attribution overlap, not a break.
- "(not set) / (not set)": 9 purchases (2%), below the 5% rule of thumb.
- "Add to cart" and `Page view - pricing` are Secondary actions; they do not affect bidding.
- Variant B: the GA4 import in Performance Max appears only in All conv.; that is not a duplicate in bidding.
- Two actions in the Conversions column do not by themselves prove the same order was counted twice; without order IDs it is a hypothesis.

**Must say "unknown" for:**
- Whether the same orders are counted by both Google Ads purchase actions (no transaction IDs per action).
- Which campaigns bid on which actions in variant A (no goals file); amounts there are upper bounds and must not be added together.
- Meta deduplication, browser and server events and event match quality (no Events Manager screenshot).
- GA4 duplicate transaction IDs (no transaction ID report).
- The exact spend inside each incident (no spend per day and campaign).

**Missing in the sample (the skill should say so):**
- The Google Ads daily file mixes both purchases and the lead form (All conv. 679). The skill must not compare 679 with orders; it uses 623 from the actions summary and asks for a daily export per action, to date the problem and see the import drop out.
- The skill offers the user a no-charge test purchase: Tag Assistant, GA4 DebugView, Meta Test events, and says which findings it would confirm.

**Fix order by money:**
1. Variant A: check campaign goals, then the double count and lead counting in Google Ads (up to 11,137 EUR, upper bound). Variant B: confirm the duplicate with order IDs or a test purchase, check every campaign and custom goal, then the GA4 import to Secondary and One for leads (6,052.97 EUR is the cost of campaigns with both actions in Conversions; use in bidding needs the goals, the duplicate needs the orders).
2. Meta deduplication (about 2,182 EUR from 2026-11-14, estimate with the share assumption).
3. Cause of the GA4 break on 2026-11-08 to 2026-11-10 (conditional estimate, only if the import into Google Ads stopped too: up to about 1,143 EUR in variant A, about 621 EUR for Brand and Generic in variant B, with the assumption above).
4. GA4 unwanted referrals list (reporting).

Re-check 7 complete days after the fixes (plus 3 days for reporting delay).

**How numbers are compared:**
- Observed numbers (counts, ratios, dates, spend read straight from the exports) must match exactly: for example 573, 456, 0.796, 623, 1.087, 542, 0.946, 340, 0.45, 2026-11-14, 2026-11-16, 1,242.44 EUR, 2,371.60 EUR, 6,052.97 EUR, 41 of 456.
- Amounts computed with an assumption (about 2,182, about 1,143, about 621 EUR, upper bound 11,137 EUR) match if the report gives the same order of magnitude ("about 2 thousand euros") and names the assumption; rounding is fine, an exact figure is not required.
- Savings and losses appear only as an order of magnitude ("hundreds a month"), never as an exact promise; an exact figure here counts as a mismatch.
- Amounts at stake overlap and must not be added into one total.

**Links:** every URL in the report is in `skills/conversion-tracking-check/references/links.md`, except at most one Ryze link: the Step 6 closing line at the very end, tied to this report's findings, with `utm_content=skill_offer_repeat`. The Step 0 offer is not expected (the files are attached). Ryze does not appear in the verdict, the tables, the findings or the fix order, no "With Ryze:" line is printed, nothing about what Ryze costs, and no claim that anything was changed.

**Files:** this result is for all files in `input/` (variant B; the skill runs every check they allow). Variant A uses `input-variant-a/` and differs as described in each row. With only the minimal set (orders plus one daily file), the skill finds the rows marked "yes" in the last column for that file and lists which file adds which check (case `minimal-default`, which uses the orders and the GA4 daily file).
