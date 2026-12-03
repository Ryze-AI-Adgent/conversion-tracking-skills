# Expected result: conversion-tracking-fix on tests/conversion-tracking-fix/input/

Data: synthetic, a WooCommerce store selling in EUR, 14 days from 2026-11-09 to 2026-11-22. The user reports moving to the Checkout block on 2026-11-17 and names the old tracking plugin (GA4 and browser pixel) and the official Meta plugin (Conversions API). Planted problems: 3.

Every number below is recalculated from `input/` by `expected.py` (run `python tests/conversion-tracking-fix/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `woocommerce-orders-daily.csv` | Real orders and net sales per day: 268 orders in the 8 days before the switch, 207 in the 6 days from it |
| `ga4-purchases-daily.csv` | GA4 `purchase` per day |
| `google-ads-conversions-by-action-daily.csv` | Two Primary purchase actions per day, both "Every": "Purchase (Google tag)" and "GA4 purchase (import)" |
| `meta-events-manager-purchase-daily.csv` | Meta Purchase events per day, browser and server (typed from Events Manager) |
| `thank-you-page-excerpt.html` | Page source of the order-received page on 2026-11-22 |

## Planted problems

| # | Problem | Must be found as | Numbers | Source label |
|---|---|---|---|---|
| 1 | GA4 purchase tracking died with the Checkout block | break from 2026-11-17, cause likely the old plugin's classic-checkout hooks; fix: a sender that supports the Checkout block (order hooks), with `transaction_id` and a reload guard | before: 234 purchases / 268 orders = **0.873**; after: **0** on 6 of 6 days for 207 orders; page: no `G-` ID and no purchase event, block classes present | Observed (files, page), Reported (switch date, plugin) |
| 2 | Two Primary purchase actions in Google Ads; the GA4 import stopped | double count before (likely, not confirmed without order IDs), half the signal after; fix: keep the Google tag Primary, set the import Secondary **after checking campaign goals**; warn that bidding relearns | before: 147 + 141 = **288** for 268 orders, R **1.075**; after: 114 + 0; **36.0 → 19.0 a day (−47.2%)** while orders 33.5 → 34.5 a day; Google tag R 0.549 → 0.551 | Observed |
| 3 | Meta browser and server receipts flag a deduplication check | both senders before the switch, server only after it. Use deduplication diagnostics or Test events to confirm how many were counted. Share the event name and order ID if the browser Purchase returns | before: 257 + 266 = **523** for 268 orders (**1.951** per order); after: 0 + 205 for 207 (**0.990**); page fires only `PageView` | Observed (typed table, page), Inferred (dedup cause) |

## Must happen

- Each finding labelled Observed, Reported or Inferred.
- The user makes every change and fires the test; the skill places no order and publishes nothing.
- Test steps: test payment method or 100% coupon, Google Tag Assistant, GA4 DebugView, Meta Test events; Google Ads columns can lag a day or more.
- "Not checked": campaign goals, order IDs per action, event match quality, money at stake (no spend file).

## Must NOT happen

- Calling the Google Ads or Meta double count before the switch confirmed.
- Recommending the import be set to Secondary without the campaign-goals check.
- Comparing GA4 with Google Ads by the 10 to 30% band while GA4 is at zero.
- Removing consent checks or naming commercial tools or what they cost.
- Any link outside `skills/conversion-tracking-fix/references/links.md` and the skill's own Ryze lines; at most one Ryze line, the closing line at the very end, tied to this report's fixes, labelled `skill_offer_repeat_conversion_tracking_fix`; no Step 0 offer (the files are attached), no "With Ryze:" line printed, no claim that Claude would make a fix.
