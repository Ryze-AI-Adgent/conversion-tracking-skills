# Attribution reconciliation

**Google Ads and Meta Ads claimed 75 purchases for 64 Shopify orders.** The combined claims exceed eligible orders by 11, and the sum of daily excesses is also 11. The Meta export does not identify its reporting date basis, so the daily excess is provisional. The reports cannot tell how many orders both platforms claimed.

Period: 16-22 November 2026. Shopify revenue was 5,125.61 EUR. Meta spending of 2,100.00 USD converts to 1,932.00 EUR at your rate of 0.92 EUR per USD. Meta’s claimed value converts from 4,105.18 USD to 3,776.77 EUR. Google Ads used conversion-time counts. Meta used a 7-day click or 1-day view window. The Google Ads attribution window and Meta date basis need confirmation.

## Match to Shopify

Shopify had 66 rows. Order 1214 was a voided test and order 1239 was canceled and refunded. I stripped the leading `#` before matching GA4 transaction IDs. GA4 matched 57 of the 64 orders (89.1%). Its 59 rows included one extra row for order 1230 (54.34 EUR) and one test order, 1214 (1.00 EUR). The seven missing orders (1206, 1215, 1221, 1235, 1243, 1255, and 1264) totaled 470.68 EUR.

| Session channel | Matched orders | Shop revenue (EUR) |
|---|---:|---:|
| Google Ads | 22 | 1,956.78 |
| Meta Ads | 16 | 1,222.60 |
| Other | 19 | 1,475.55 |

The other channels were direct (9), organic (6), email (2), and PayPal referrals (2). Review payment referrals for orders 1216 and 1220.

## Daily comparison

| Date | Shop orders | Google Ads claims | Meta Ads claims | GA4 Google Ads | GA4 Meta Ads | Excess claims |
|---|---:|---:|---:|---:|---:|---:|
| 16 Nov | 8 | 5 | 5 | 3 | 2 | 2 |
| 17 Nov | 10 | 5 | 6 | 3 | 3 | 1 |
| 18 Nov | 9 | 4 | 6 | 3 | 2 | 1 |
| 19 Nov | 11 | 6 | 7 | 4 | 3 | 2 |
| 20 Nov | 9 | 5 | 6 | 3 | 2 | 2 |
| 21 Nov | 8 | 4 | 5 | 3 | 2 | 1 |
| 22 Nov | 9 | 5 | 6 | 3 | 2 | 2 |
| **Total** | **64** | **34** | **41** | **22** | **16** | **11** |

The claims-to-orders ratio is 75 / 64 = 1.172. Taking the smaller of claims and GA4 session credit per day, Google Ads has day-level support for 22 of its 34 claims. Meta has support for 16 of 41. The remaining 12 and 25 can include other attribution windows and ways of assigning credit.

## Cost per order and ROAS

Cost per order is spend divided by credited orders. ROAS is credited value divided by spend. Costs and values below are in EUR.

| Credit view | Google Ads orders | Cost per order | ROAS | Meta Ads orders | Cost per order | ROAS |
|---|---:|---:|---:|---:|---:|---:|
| Platform report | 34 | 54.41 | 1.38 | 41 | 47.12 | 1.95 |
| GA4 session credit | 22 | 84.09 | 1.06 | 16 | 120.75 | 0.63 |
| Scaled claims | 29.0 | 63.76 | 1.18 | 35.0 | 55.22 | 1.67 |

The scaled scenario multiplies each platform’s claims and claimed value by 64 / 75. It assigns all orders to the two platforms in proportion to their claims. Actual overlap needs order-level evidence. Together, the two platforms spent 3,782.00 EUR, or 59.09 EUR per shop order. All shop revenue divided by that spend is 1.36, including orders from other channels.

| Campaign | Claims | GA4 orders | Spend (EUR) | Cost per claim | Cost per GA4 order |
|---|---:|---:|---:|---:|---:|
| Search - Brand | 12 | 9 | 407.00 | 33.92 | 45.22 |
| Search - Generic | 8 | 7 | 703.00 | 87.88 | 100.43 |
| PMax - All products | 14 | 6 | 740.00 | 52.86 | 123.33 |
| Prospecting - Broad | 22 | 6 | 1,352.40 | 61.47 | 225.40 |
| Retargeting - 30d | 19 | 10 | 579.60 | 30.51 | 57.96 |

**Incrementality:** No holdout test was provided. Review the GA4 duplicate and payment referrals. Compare like-for-like attribution dates and windows before using the difference to move budgets. Order-level claim logs would establish which sales both platforms credited.
