# Tracking diagnosis after a WooCommerce checkout change

**GA4 purchase tracking stopped on 17 November, the day you moved to the Checkout block.** The GA4 import into Google Ads stopped that day too. The Google Ads website tag kept counting at about the same rate. The saved page and the timing point to the old plugin’s checkout integration.

| Finding | Evidence | Confidence |
|---|---|---|
| GA4 stopped recording purchases | **Observed:** 234 purchases for 268 orders before the change (87.3%). After the change GA4 recorded zero across all six days, with 207 orders. The saved page has Checkout block markup and no visible GA4 purchase call. **Reported:** the old plugin sent GA4 purchases. | Break confirmed. The old plugin is the likely cause. |
| Google Ads lost the GA4 import | **Observed:** 147 website-tag conversions plus 141 imports before the change, or 288 for 268 orders. After the change, 114 website-tag conversions and zero imports. Daily conversions fell from 36 to 19 (47.2%). Daily orders rose from 33.5 to 34.5. The website-tag count held near 55% of orders. | The import loss is confirmed. Both actions are Primary, but matching order IDs are needed to confirm that they counted the same orders. Campaign goals determine the effect on bidding. |
| Meta stopped receiving browser purchases | **Observed:** before the change, Events Manager recorded 257 browser receipts and 266 server receipts for 268 orders (1.951 receipts per order). After the change it recorded zero browser and 205 server receipts for 207 orders. The saved page fires only the Meta PageView event. **Inferred:** the old plugin lost its browser purchase trigger. | The split flags a deduplication check. Received counts alone cannot show whether Meta counted both copies before the change. |

## Fixes and tests

1. **Check Google Ads campaign goals first.** Review Settings → Goals in each campaign and open each custom goal. Check whether both purchase actions counted the same test order when both are working. Keep the website action Primary if it records correctly. If both actions count the same purchase and both guide bids, remove the extra action from the relevant goals. Use Secondary for the import if it should stay visible for reporting. Review custom goals explicitly. Bidding may take time to adjust.
2. **Restore GA4 purchases.** Update or replace the old purchase integration with one that supports WooCommerce Checkout blocks. Keep one GA4 purchase sender. Pass the order ID as `transaction_id`, with value and currency, and check that reloading the confirmation page does not create another purchase.
3. **Check Meta before restoring the browser Purchase event.** Keep the working server sender. If you also restore browser purchases, send the same `Purchase` event name and order ID through `eventID` in the browser and `event_id` on the server. Keep consent settings in effect.

Place a test order using WooCommerce’s test payment setup. Use [Google Tag Assistant](https://tagassistant.google.com) and GA4 DebugView to check the event, ID, value, and currency. In Meta Test events, check the two delivery methods and deduplication if you enable both. Wait for the Google Ads reports and check the purchase actions against the test evidence. After seven complete days and at least three days of reporting delay, compare daily counts against actual orders again.

**Status:** Fix and test pending. The sample has no campaign goal screenshots, per-action order IDs, event match quality, or ad spend.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=example_fix_followup), I could pull GA4 purchases and Google Ads conversions by action for the first seven complete days after you restore GA4.
