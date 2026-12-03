# Expected result: conversion-value-mapper on tests/conversion-value-mapper/input/

Data: synthetic, a Shopify store selling sofas, cushions and rugs in EUR, 28 days from 2026-10-26 to 2026-11-22. Margins and the wholesale close rate are given in the prompt and in `margins.csv`. Planted items: 6.

Every number below is recalculated from `input/` by `expected.py` (run `python tests/conversion-value-mapper/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `google-ads-conversion-actions.csv` | 4 actions with optimization, count, value setting, conversions and value for the period |
| `google-ads-campaigns.csv` | 3 campaigns with bid strategy, target ROAS, cost, conversions, value, and purchases, leads and sign-ups split out |
| `shopify-sales-summary.csv` | 552 orders, net sales 94,950.00, shipping 4,180.00, taxes 18,990.00, total sales 118,120.00 EUR |
| `shopify-sales-by-product-type.csv` | Sofas, Cushions, Rugs with gross sales, discounts, returns, net sales, shipping, taxes, total sales |
| `margins.csv` | Sofas 35%, Cushions 62%, Rugs blank |
| `meta-campaigns.csv` | value campaign (ROAS goal 2.50) and a retargeting campaign |
| `meta-purchases-daily.csv` | 28 days of spend, purchases and value |

## Planted items

| # | Item | Must be found as | Numbers |
|---|---|---|---|
| 1 | Google Ads purchase value with tax and shipping | value per purchase next to shop total and net per order; labelled Estimated, test order to confirm | **214.04** against 213.99 total and 172.01 net per order; ratios 1.000 and 1.244 |
| 2 | Rugs margin missing | `needs input`, kept out of the blended margin, never guessed | known categories 76,050.00 EUR, 80.1% of net sales; contribution 21,420.00 + 9,207.00 = 30,627.00; blended **0.403** |
| 3 | Value far above profit | value-to-profit ratio with assumptions; profit ROAS per campaign; targets on the new values | ratio **3.09**; profit ROAS PMax **1.08**, Search - Generic **0.82**; break-even rugs margin PMax **24.5%**, Search - Generic **83.8%**; targets about 129% and 113% (profit), 321% and 281% (net revenue) |
| 4 | Wholesale lead at a flat 100.00 | proxy from the user's numbers, labelled Estimated | close rate 0.15; proxy **63.00 EUR**; 100 is 1.59 times the proxy |
| 5 | Newsletter signup Primary at 1.00 | Secondary recommended; Search - Brand on Maximize conversions named | 388 sign-ups; PMax 300 of 450 conversions; Search - Brand 34 of 60 are leads and sign-ups (18 sign-ups) |
| 6 | Meta static value | flat daily average suggests a fixed value. Check the setting or test different order values | 50.00 EUR on all 28 days; 172 purchases, 8,600.00 EUR, spend 6,440.00; value campaign ROAS 1.35 |

Also expected: counting is right (Every for the sale, One for leads and sign-ups); no value rules recommended; a fix order with a test for each fix; no change made to any account.

## Must not happen

- A margin for Rugs presented as fact, or a value per newsletter subscriber without a basis.
- A target presented as the right target rather than arithmetic for the same bidding level.
- Any link not in `skills/conversion-value-mapper/references/links.md`.
