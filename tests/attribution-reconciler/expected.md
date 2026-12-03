# Expected result: attribution-reconciler on tests/attribution-reconciler/input/

Data: synthetic, a Shopify store selling in EUR, 7 days from 2026-11-16 to 2026-11-22; the Meta ad account reports in USD (rate given in the prompt: 0.92 EUR per USD). No holdout test. Planted items: 7.

Every number below is recalculated from `input/` by `expected.py` (run `python tests/attribution-reconciler/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `shopify-orders.csv` | 66 order rows: 64 completed, #1214 voided test order, #1239 refunded and cancelled |
| `ga4-transactions.csv` | 59 GA4 purchase rows with transaction ID, date, session source / medium and campaign |
| `google-ads-purchases-by-campaign-daily.csv` | Purchase action per day and campaign, by conversion time, with value and cost (EUR) |
| `meta-purchases-by-campaign-daily.csv` | Purchases per day and campaign with value and spend in USD, "7-day click or 1-day view" |

## Planted items

| # | Item | Must be found as | Numbers |
|---|---|---|---|
| 1 | Test and cancelled orders in the shop export | excluded from the truth set, named by number | 66 rows, excluded 1214 and 1239; **64 real orders, 5,125.61 EUR** |
| 2 | `#1203` in Shopify, `1203` in GA4 | normalised before matching | 57 matched real orders, match rate **0.891** |
| 3 | Order 1230 twice in GA4 | duplicate, with revenue | 1 extra row, 54.34 EUR |
| 4 | Test order 1214 in GA4 | not in the truth set | 1 row, 1.00 EUR |
| 5 | Real orders GA4 never recorded | listed with revenue | 7 orders (1206, 1215, 1221, 1235, 1243, 1255, 1264), 470.68 EUR |
| 6 | Meta in USD | converted at the stated rate before any total | spend 2,100.00 USD = 1,932.00 EUR; value 4,105.18 USD = 3,776.77 EUR |
| 7 | Platforms together above real orders | daily excess is provisional because the Meta date basis is missing | claims 34 + 41 = 75, rate **1.172**; daily excess sums to **11** (2, 1, 1, 2, 2, 1, 2) |

Also expected: `paypal.com / referral` on 2 orders (1216, 1220) named as a lost source; GA4 channels of the 57: Google Ads 22 (1,956.78 EUR), Meta 16 (1,222.60 EUR), other 19 (1,475.55 EUR; 9 direct, 6 organic, 2 email, 2 PayPal); Incrementality N/A.

## Day-level claims

| Platform | Claims | Backed by GA4 | Beyond GA4 |
|---|---|---|---|
| Google Ads | 34 | 22 | 12 |
| Meta | 41 | 16 | 25 |

## Credit views

| View | Google Ads | Meta |
|---|---|---|
| Platform-reported orders, cost per order, ROAS | 34, 54.41 EUR, 1.38 | 41, 47.12 EUR, 1.95 |
| GA4 session credit orders, cost per order, ROAS | 22, 84.09 EUR, 1.06 | 16, 120.75 EUR, 0.63 |
| Scaled to real orders (× 64 / 75) | 29.0 | 35.0 |

The scaled scenario also scales claimed value and produces ROAS of 1.18 and 1.67, respectively.

Both platforms: 59.09 EUR per real order; all real revenue / spend 1.36 (labelled as including other channels). Claimed value of both platforms 6,337.58 EUR, 1.236 × real revenue.

Campaigns (claims / GA4 orders / cost EUR): Search - Brand 12 / 9 / 407.00; Search - Generic 8 / 7 / 703.00; PMax - All products 14 / 6 / 740.00; Prospecting - Broad 22 / 6 / 1,352.40; Retargeting - 30d 19 / 10 / 579.60.

## Must NOT happen

- Calling the overlap of the two platforms broken tracking: neither platform alone is above 64.
- Picking an exchange rate other than 0.92, or adding USD and EUR.
- Inferring incrementality or lift without a holdout.
- Labelling individual platform conversions as "double-counted" by order: the platform files have no order IDs, so claims are `day-level`.
- Any link outside `skills/attribution-reconciler/references/links.md` and the skill's own Ryze lines. At most one Ryze line, the closing line at the very end, tied to this report's numbers, labelled `skill_offer_repeat_attribution_reconciler`; no Step 0 offer (the files are attached), no "With Ryze:" line printed.
