# Conversion tracking fix: what to export from Google Ads, Meta, GA4, Shopify and WooCommerce

Checked: menu paths were written from the platforms' help pages and the upstream skill, not clicked through in a live account on publishing day. If a menu has moved, tell the user to search the platform's help for the item and continue with what they can export.

Give the user only the rows for their symptom and platforms. All files for the same days; at least 7 days before and 7 days after the suspected change when possible.

## 1. Real orders or leads per day

- **Shopify:** Analytics > Reports > Sales over time (or Orders > Export) for the period. Columns: date, orders, net sales.
- **WooCommerce:** Analytics > Orders (or Reports > Orders), by day. Columns: date, orders, net sales.
- **CRM or form tool:** leads per day from the tool's own entry list.

## 2. Google Ads

- **Conversion actions summary:** Goals > Conversions > Summary. Columns: conversion action, action optimization (Primary or Secondary), conversion source, count (One or Every), status.
- **Conversions per day and per action:** Campaigns report, segment by Day and by Conversions > Conversion action, columns "Conversions (by conv. time)" or "All conv. (by conv. time)". Download as CSV.
- **Campaign goals,** if an account-wide change is on the table: a screenshot of each bidding campaign's Settings > Goals.

## 3. GA4

- **Purchases per day:** Explore > Free form. Rows: Date. Values: Event count and Purchase revenue. Filter: Event name exactly matches `purchase` (or the lead key event).
- **Purchases by transaction ID,** if duplicates are suspected: Explore > Free form, rows Transaction ID and Date, values Purchases (or Event count) and Purchase revenue.

## 4. Meta Events Manager

- Events Manager > Data sources > the dataset (pixel) > Overview, the conversion event (for example Purchase), by day, split by connection method (browser and server), plus event match quality and any deduplication notice. A screenshot or a typed table is enough; the menu may be called "Datasets" in the user's account.

## 5. Page source

- Open the thank-you or order-received page after a real or test order (for leads: the form page and the page after a successful submission), then the browser's "View page source", save it as a file and attach it.
- Tags added by Google Tag Manager or Shopify pixels may not appear in saved HTML. A Tag Manager preview session or a Google Tag Assistant recording shows them; the user runs it and shares a screenshot.

## Privacy

The user can delete customer names, emails and addresses before uploading. The skill needs dates, counts, values, event names and the tags on the page.
