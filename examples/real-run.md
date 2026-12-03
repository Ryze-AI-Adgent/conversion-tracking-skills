# Conversion tracking audit

**GA4 missed purchases on 8-10 November.** It recorded 456 purchases for 573 Shopify orders across the 30 days. Google Ads counted 623 purchases across two Primary actions. That points to duplicate counting and needs an order-level test. Meta’s attributed purchases jumped on 14 November.

## Reconciliation

24 October to 22 November 2026. Amounts are in EUR. The shop recorded 42,228.52 in revenue and removed 11 canceled or test orders.

| Source | Purchases | Per shop order | Result |
|---|---:|---:|---|
| Shopify | 573 | 1.000 | Order baseline |
| GA4 | 456 | 0.796 | Partial loss under the 0.80 rule of thumb. Without 8-10 November, the ratio is 0.882. |
| Google Ads website purchase | 349 | 0.609 | All conv. |
| Google Ads GA4 import | 274 | 0.478 | All conv. |
| Google Ads, both purchases | 623 All conv. / 542 Conversions | 1.087 / 0.946 | Both actions are Primary. The columns count different sets of conversions. |
| Meta Ads | 340 | 0.593 | The total hides a spike late in the month. |

Each ratio is purchases divided by eligible orders. With canceled and test orders included, GA4’s ratio is 456 / 584 = 0.781. Without the outage days, it is 456 / 525 = 0.869. Google Ads All conv. for the two purchase actions plus Meta Ads is 963, or 1.68 claims per order. That sum can include overlapping credit and different reporting dates. The mixed Google Ads daily total of 679 includes leads and cannot be compared with purchases.

## Purchase values

Shopify averaged 73.70 EUR per order. GA4 averaged 73.73 EUR per purchase, and Meta Ads averaged 73.65 EUR. Both are within the 0.8-1.2 rule-of-thumb band, and the reported daily averages vary. The shop file does not show whether revenue includes tax and shipping. The mixed Google Ads report cannot isolate purchase value.

## When counts changed

- **GA4 break.** The daily rule triggered on 8 November. GA4 recorded zero on 8, 9, and 10 November, when the store recorded 23, 18, and 15 orders. Counts resumed on 11 November. There was 1,242.44 in total Google Ads spend during the break.
- **Meta spike.** The baseline was 0.45 purchases per order, the median daily ratio for the first 14 days. The spike line was 0.675. The single-day change started on 14 November with 23 attributed purchases for 25 orders. The first two 3-day windows over the line ended on 15 and 16 November at 0.79 and 0.91. The rule triggered on 16 November. The spike ran through the end of the data.

<details>
<summary>Daily counts</summary>

| Date | Shopify | GA4 | Meta Ads |
|---|---:|---:|---:|
| 2026-10-24 | 20 | 17 | 9 |
| 2026-10-25 | 22 | 19 | 10 |
| 2026-10-26 | 14 | 13 | 6 |
| 2026-10-27 | 19 | 17 | 8 |
| 2026-10-28 | 19 | 16 | 9 |
| 2026-10-29 | 21 | 18 | 9 |
| 2026-10-30 | 16 | 15 | 7 |
| 2026-10-31 | 19 | 17 | 9 |
| 2026-11-01 | 26 | 23 | 12 |
| 2026-11-02 | 16 | 14 | 7 |
| 2026-11-03 | 20 | 18 | 9 |
| 2026-11-04 | 18 | 15 | 8 |
| 2026-11-05 | 15 | 14 | 7 |
| 2026-11-06 | 22 | 19 | 10 |
| 2026-11-07 | 20 | 18 | 9 |
| 2026-11-08 | 23 | 0 | 11 |
| 2026-11-09 | 18 | 0 | 8 |
| 2026-11-10 | 15 | 0 | 6 |
| 2026-11-11 | 17 | 15 | 7 |
| 2026-11-12 | 21 | 19 | 9 |
| 2026-11-13 | 14 | 12 | 6 |
| 2026-11-14 | 25 | 22 | 23 |
| 2026-11-15 | 19 | 16 | 17 |
| 2026-11-16 | 20 | 17 | 18 |
| 2026-11-17 | 17 | 15 | 16 |
| 2026-11-18 | 16 | 14 | 15 |
| 2026-11-19 | 14 | 13 | 13 |
| 2026-11-20 | 20 | 17 | 19 |
| 2026-11-21 | 20 | 18 | 18 |
| 2026-11-22 | 27 | 25 | 25 |

</details>

## Fix order

| Priority | Evidence and spend | What to check or change |
|---|---|---|
| 1. Google Ads purchase actions | Both appear in the Conversions column for Search - Brand and Search - Generic, which spent 6,052.97 in the period. Their export lists account goals. Performance Max uses a custom goal and the import is only in All conv. there. | Confirm campaign goals and test whether the same order appears under both actions. If both count it, keep one action for bidding and review every custom goal before setting the other to Secondary. Expect bidding to adjust afterward. |
| 2. Meta spike | Meta spent 2,371.60 from 14 November onward. Roughly 2,182 was on purchase campaigns if their share of account spend stayed constant. | Check Events Manager for a new sender, a deduplication problem, or an attribution change. For browser and server copies, check that the event name and ID match and that one purchase is counted. |
| 3. GA4 break | Roughly 621 of Google Ads spend may have used the import during the break if its daily campaign share matched the full period. The daily file mixes actions so the import’s failure is still unknown. | Check what changed on 8 November and export Google Ads conversions by action and conversion time. Check the GA4 tag on the affected checkout path. |
| 4. Lead count | Wholesale enquiry form is Primary and counts Every (56 in All conv.). It appears in Conversions for Brand (3), Generic (12), and Wholesale (41). Wholesale uses Manual CPC. The action does not appear for Performance Max. | Review repeated submissions. In Goals → Conversions → Summary, use One for the action if a single lead per ad interaction is the intended signal. |
| 5. GA4 referrals | PayPal took credit for 32 purchases and Stripe for 9. That is 41 of 456 purchases (9.0%). | Review the checkout flow. In the web stream’s tag settings, add the payment domains to the unwanted referrals list where appropriate. This affects future reporting. |

Spend estimates overlap. The files do not establish money lost. Order IDs by conversion action would establish duplicate orders. Campaign goal screenshots, the action-only daily report, Events Manager, and spend by day and campaign would settle the open checks. GA4 duplicate IDs and page tags were outside the files provided.

## Test and re-check

Use Shopify’s payment test mode in a test setup. Place one test order and record its order ID. In [Google Tag Assistant](https://tagassistant.google.com), check the tag and purchase payload. In GA4 DebugView, look for one purchase with the order ID. In Meta Test events, check the browser and server event names and IDs if both are enabled. Allow time for Google Ads reporting, then check which actions recorded the test. Compare the first seven complete days after the fix and allow at least three days for reporting. Wait for the attribution window before judging click-date totals.
