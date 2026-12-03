# Attribution reconciliation: what to export from Shopify, WooCommerce, GA4, Google Ads and Meta

Checked: menu paths were written from the platforms' help pages, not clicked through in a live account on publishing day. If a menu has moved, tell the user to search the platform's help for the item.

All files for the same days, ending at least 3 days ago.

## 1. Shop orders (the truth set)

- **Shopify:** Orders > Export > the date range > "CSV for Excel, Numbers, or other spreadsheet programs". Keep the columns `Name`, `Created at`, `Financial Status`, `Cancelled at`, `Currency`, `Total`, `Source`, `Tags`; the others can be deleted before uploading. As far as we know, Shopify's standard order export does not carry the landing page or UTM tags of each order, so the channel per order comes from GA4 (file 2).
- **WooCommerce:** Orders, filtered by date, exported with order number, date, status, total and currency (WooCommerce's own export or a CSV export plugin the store already uses).

## 2. GA4 transactions

Explore > Free form. Rows: `Transaction ID`, `Date`, `Session source / medium`, `Session campaign`. Values: `Purchase revenue` (or `Purchases`). Show every row (raise the row limit), export as CSV. If GA4 hides rows as "(other)", narrow the date range.

## 3. Google Ads purchases per day and campaign

Campaigns report, segment by Day and by Conversions > Conversion action. Columns: `Campaign`, `Conversion action`, `Conversions (by conv. time)`, `Conv. value (by conv. time)`, `Cost`. Keep only the purchase action(s). Note the account currency and the action's click-through window (Goals > Conversions > Summary).

## 4. Meta purchases per day and campaign

Ads Manager > Campaigns, Breakdown > By time > Day. Columns: `Campaign name`, `Amount spent`, `Purchases`, `Purchases conversion value`, `Attribution setting`. Note the ad account currency. If the user wants to compare windows, export the same report once more with "Compare attribution settings" (7-day click only).

## 5. Optional: claims with order IDs

Only if the user already has one: an offline conversion upload file for Google Ads, the server log of Conversions API events with `event_id`, or an export from an attribution tool that lists order numbers per platform.

## 6. Optional: holdout test

Orders and spend by region (or by test and control group) for the test dates, plus the list of test and control regions.

## Privacy

The user can delete customer names, emails and addresses before uploading. The skill needs order numbers, dates, statuses, totals and channels.
