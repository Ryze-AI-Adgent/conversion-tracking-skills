# Conversion tracking fix: causes, evidence and fixes for Google Ads, Meta and GA4

Load this when Step 4 of `SKILL.md` points to a cause. Each row: what you see, what confirms it, the fix the user makes. Labels: **[documented]** a platform's own rule; **[rule of thumb]** practitioner experience, not a benchmark; **[vendor]** a figure published by a tool vendor, an upper bound at best. Adapted from the `conversion-tracking` skill by Corey Haines (MIT), see `NOTICE.md`.

## 1. Why the numbers never match exactly (not broken)

A perfect setup still diverges. Say this before diagnosing a "numbers don't match" question.

| Reason | Direction | Note |
|---|---|---|
| Date basis: Google Ads books a conversion to the click date, GA4 to the day it happened | Google Ads earlier; recent Google Ads days keep growing | compare by conversion time where the column exists |
| Attribution scope: each ad platform credits its own ads; GA4 splits credit across all channels | GA4 lower for paid channels | normal |
| View-through, engaged-view and cross-device conversions | Google Ads and Meta higher than GA4 | normal |
| Attribution windows: Google Ads 1 to 90 days after a click (30 by default), Meta at most 7-day click and 1-day view | Meta lower on long buying cycles | [documented] window ranges |
| Counting: "One" or "Every" (Google Ads), per event or per session (GA4) | either | check the action settings |
| Modelled conversions with consent mode: each platform models on its own | either | small accounts may get no modelling at all |
| Processing delay: GA4 24 to 48 hours, GA4 imports into Google Ads 1 to 3 days more | recent days low | never judge the last 3 days |
| Time zone and currency of each account | day edges shift | line them up first |

Normal against broken: a GA4 against Google Ads gap of 10 to 30% is normal and 30 to 40% is "watch: re-check next week" [rule of thumb]. Investigate when the gap is above about 40%, the direction flips, a stable gap changes suddenly, or one platform reads zero.

## 2. Loss with tracking installed correctly

| Cause | What you see | Confirm | Fix | Size |
|---|---|---|---|---|
| Consent banner blocks Tag Manager or the Google tag until consent | Every metric drops on the day the banner went live; worse in EU traffic | Private window, do not touch the banner, look for `gtm.js` and `collect` requests in the browser's network tab | Consent mode v2 so tags load and send cookieless pings when consent is denied | up to about half in strict EU markets [vendor] |
| Consent mode set up wrong | Google Ads conversions collapse while clicks and spend continue | Tag Manager preview, Consent tab; the `gcs` and `gcd` parameters | Send `ad_user_data` and `ad_personalization` correctly | can be most of Google Ads conversions [vendor] |
| Ad blockers | All platforms under the shop's count, most in tech audiences | Shop or form records against platform counts | Server-side sending recovers part; never all | roughly 15 to 60% depending on audience [vendor] |
| Safari limits on cookies (7 days, 24 hours when the landing URL carries `gclid` or `fbclid`) | More "direct" conversions, long buying cycles lose attribution | Safari share of traffic and of conversions | Cookies set by the site's own server; send hashed email and phone with the conversion | Safari share × buyers who take longer than 7 days |
| Cross-device journeys | Conversions without a source | Not visible in the page | Enhanced Conversions for web, Meta advanced matching, or server-side with hashed identity | depends on mobile share |

## 3. Site causes

| Cause | What you see | Confirm | Fix |
|---|---|---|---|
| Redirect drops the click ID (http to https, www, trailing slash, vanity URL, migration) | Google Ads clicks far above GA4 `google / cpc` sessions; Google Ads may warn that redirects lose click data | Open the ad's final URL with `?gclid=TEST` and see if it survives to the last page | Keep the query string on every redirect, or point ads at the final URL |
| Auto-tagging off, or the site's router strips query parameters | Paid traffic shows as `google / organic` | Look at the landing URL after load | Turn auto-tagging on; keep parameters on first load |
| Thank-you state never loads as a page (single-page app, AJAX form) | A page-view trigger never fires | Submit a test and watch for a page load | Fire on the success event the form pushes, not on a URL |
| Form in a cross-origin iframe (Typeform, Calendly, HubSpot and similar) | The site's Tag Manager sees nothing | The form's frame address is another domain | The tool's own callback or webhook, or its native integration |
| Duplicate firing | Platform above the real count | Tag Manager preview shows two fires; refresh the thank-you page | One sender per destination, a guard against refreshes, a shared event ID |

## 4. Store platforms

**Every store.** The order record is the truth. Every pair of senders shares an event ID (Meta: the same event name and `event_id`; GA4: `transaction_id`), or one sender goes. Decide once whether value includes tax and shipping and apply it on every sender; check store currency against shopper currency. Item IDs sent with the purchase must match the product feed for Shopping and remarketing.

**Refunds.** Google Ads supports conversion adjustments: restate a value after a partial refund, retract a conversion after a full one (with `gclid` or `gbraid`, usually needs the order ID, within 54 days, and within 7 days for bidding to use it) [documented, per the upstream skill]. GA4 has a standard `refund` event keyed on `transaction_id`. Meta's ad reporting keeps a sent purchase counted after a refund (inferred: no refund adjustment is known to this skill; to verify in Meta's help). On a store with many returns, every platform's ROAS is overstated by about the refund rate, and Meta looks better than Google for that reason alone.

**Shopify.**

| Date | What stopped |
|---|---|
| 1 Feb 2025 | Apps can no longer create script tags scoped to the order status page |
| 28 Aug 2025 | Shopify sunsets Additional Scripts and `checkout.liquid` on Thank you and Order status pages. Script tags stop there for Plus stores. |
| 26 Aug 2026 | Script-tag deadline for the remaining stores’ Thank you and Order status pages. |
| 1 Oct 2026 | Apps can no longer create or update storefront script tags; existing ones run until 1 Mar 2027 |
| 1 Mar 2027 | Storefront script tags stop |

What works now: the Google & YouTube channel (Google tag, purchase conversions, Enhanced Conversions) and the Facebook & Instagram channel (Conversions API at the "Enhanced" or "Maximum" data-sharing setting); for anything else, custom or app pixels under Settings > Customer events, subscribed to `checkout_completed` and the other standard events. Overcounting on Shopify is almost always two of these sending the same purchase without deduplication. See Shopify’s checkout deprecation and script-tag notes in `links.md`.

**WooCommerce.** Two checkouts behave differently. The classic shortcode checkout fires the PHP hooks and jQuery events that older plugins use; the Checkout block (default for new stores since WooCommerce 8.3) does not fire many of them. Tracking keyed on server-side order hooks (`woocommerce_payment_complete`, with `woocommerce_thankyou` on the page) survives both. Guard the thank-you page: record in the order that it was tracked, so a refresh does not count again. Aggressive page caching can serve stale thank-you markup; if tracking works when logged in and fails when logged out, suspect the cache. Audit order: which checkout; what updated that week; where the purchase event comes from (page template, plugin or order hook); senders and values as for every store.

## 5. Google Ads

| Cause | What you see | Fix |
|---|---|---|
| A website tag and a GA4 import for the same sale, both Primary | Google Ads above real orders, up to twice | Keep one Primary (usually the Google tag: faster, supports Enhanced Conversions); set the other Secondary after checking every campaign goal |
| One of two Primary actions stops | Conversions fall by about half overnight; orders do not | Same as above; check campaign goals to see whether both actions guided bids |
| Lead action counts "Every" | Repeat form submissions counted | "One" for leads, "Every" for sales [documented, link in `links.md`] |
| Primary action is a page view, click or add-to-cart in a business that sells or collects leads | Bidding buys browsers, not buyers | Make the real conversion Primary; the soft signal Secondary |
| Status Inactive, No recent conversions, Unverified or Needs attention | Campaigns spend on a dead action | Fix the tag; check the action's tag diagnostics |
| Enhanced Conversions off | Lower match on cross-device and Safari | Turn on Enhanced Conversions for web on the tag |

## 6. Meta

| Cause | What you see | Fix |
|---|---|---|
| Pixel and Conversions API both send the purchase without the same `event_id` | Browser and server receipts each approach the order count. Check deduplication diagnostics or Test events to see whether both copies were counted. | Send the order ID as `eventID` in the pixel and as `event_id` from the server, with the same event name [documented, link in `links.md`] |
| No server events | Matching weaker; losses to blockers | Conversions API through a native integration or plugin |
| Event match quality low on the optimisation event | Fewer conversions matched to people | More customer parameters (hashed email, phone); a value below 6 out of 10 is a rule of thumb for "weak" |
| Two pixels on one page | Double events | Remove one |

## 7. GA4

| Cause | What you see | Fix |
|---|---|---|
| The same `transaction_id` twice | Purchases above orders | Fire once per order (guard the thank-you page) |
| `transaction_id` "(not set)" | Duplicates cannot be removed | Send the order ID |
| Purchases credited to `paypal.com`, `stripe.com`, `klarna.com` or the site itself | The real source is lost | Add those domains to the unwanted referrals list [documented, link in `links.md`] |
| GA4 stops after a checkout change | Zero purchases while orders continue | A sender that supports the new checkout (Shopify pixel or channel; WooCommerce order hooks) |

## 8. Leads: conversions without real leads, and the reverse

- **Conversions, no real leads:** bot submissions (gibberish, empty messages, very high conversion rates with no callbacks), test submissions not excluded, duplicate counting, the form's own email failing (check the form tool's own entry list before blaming tracking), Search Partners or Performance Max placements. Fixes: spam protection, exclude tests, import qualified leads from the CRM so bidding learns from them.
- **Leads, no conversions:** consent, blockers, Safari; a thank-you page that never loads or an iframe; the click ID stripped (the lead shows as organic); a lead path with no tracking (phone, email, chat); the window expired; the action is Secondary; reporting delay.
