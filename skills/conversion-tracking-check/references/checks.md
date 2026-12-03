# Checks and their sources

Use this file when writing the findings table. Each fix says where to make it. Never apply a fix yourself.

| # | Check | Fails when | Type of rule | Source | Runs on the minimal set? |
|---|---|---|---|---|---|
| A1 | GA4 total against real orders | R below 0.80 (partial loss) or above 1.02 (duplicates, after checking that cancelled and refunded orders are treated the same on both sides) | rule of thumb | consent refusals and ad blockers lose some events, but GA4 cannot see more orders than really exist | yes, with the GA4 daily file |
| A2 | One ad platform against real orders | R above 1.00 for one platform alone | rule of thumb | a platform counts only orders it attributes to its own ads, so it should stay below the real count | yes, with that platform's daily file |
| B1 | Break | platform shows 0 on a day when the real count is at least 3 and at least 30% of its daily average; for ad platforms the expected platform count is also at least 3 that day, or summed over a run of zero days (then the change date is the first zero day and the trigger date is the day the sum reaches 3) | rule of thumb | below these counts a zero day happens by chance too often to call it broken | yes |
| B2 | Spike | R above 1.5 × baseline R for 2 or more windows in a row, with no matching rise in real orders | rule of thumb | one high day is noise; two in a row at 1.5 × the stable level rarely are | yes |
| C1 | Values | 0 or all values equal; else platform average value / real average order value outside 0.8 to 1.2 (50 to 200 or 0.005 to 0.02: cents against units) | rule of thumb | these ratios match the usual mistakes (cents as units, a static default value, no value sent) | yes, if the daily file has value |
| D1 | Counting option | a lead action counts "Every", or a purchase action counts "One" | documented rule | Google Ads help on counting options: https://support.google.com/google-ads/answer/3438531 | no: needs file 2 |
| D2 | Two primary actions for one event | two or more primary actions measure the same purchase or lead | documented rule (how goals work) | account-default goals: https://support.google.com/google-ads/answer/4677036; campaign-specific goals: https://support.google.com/google-ads/answer/9143218 | no: needs files 2 and 9 |
| D3 | Primary action status | status Inactive, No recent conversions, Unverified or Needs attention while campaigns spend | rule of thumb | a primary action that records nothing while money is spent means bidding has no signal | no: needs file 2 |
| E1 | Repeated transaction IDs | a transaction ID appears more than once, or is "(not set)" | rule of thumb | one real order has one ID; a repeat is a second count of the same order | no: needs file 4 (transaction IDs) |
| E2 | Lost sources | key events credited to paypal.com, stripe.com, klarna.com or the site's own domain | documented rule (fix) | unwanted referrals: https://support.google.com/analytics/answer/10327750 | no: needs file 5 |
| E3 | Unassigned traffic | Unassigned channel above 5% of key events | rule of thumb | a few percent of untagged visits is common; more points to links without UTM tags | no: needs file 5 |
| F1 | Server events | no Conversions API (server) events | documented rule (fix) | deduplication of pixel and server events: https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events | no: needs file 6 |
| F2 | Deduplication | browser and server receipts at 1.3 or more per real order flag a check (rule of thumb). Confirm with deduplication diagnostics or Test events | documented rule (fix) | same page as F1 | no: needs the real count and Events Manager diagnostics |
| F3 | Event match quality | below 6 out of 10 on the optimisation event | rule of thumb | Meta shows this score from 0 to 10 in Events Manager; 6 is the level the earlier version of this skill used | no: needs file 6 |

Every number in the "Fails when" column has its source in the same row. A threshold without a source is not used.

**Not enough data:** a break on an ad platform needs at least 3 expected conversions on the day (or summed over a run of days); a GA4 break needs the real-count rule in B1; a spike needs 2 windows in a row above the line; a baseline needs at least 7 stable days. Below that, write "not enough data" instead of a verdict. Source: rule of thumb, because smaller counts swing by chance.

## Preparing the ground truth

- Remove test, cancelled and fully refunded orders, and spam leads. Say how many you removed. GA4 and the ad platforms usually keep a purchase that was later cancelled or refunded, so when a platform comes out above the real count, also compare it with the count before these removals.
- Count by the date the order or lead was created, in the shop's time zone.
- If one customer places several orders in a day, keep them all: ad platforms count orders, not people (unless the action counts "One").

## Reconciliation ratio R

| Platform | Normal range | Below | Above |
|---|---|---|---|
| GA4 purchases or leads | 0.80 to 1.02 (rule of thumb) | Tag missing on a path: external checkout domain, a payment method that skips the thank-you page, a form plugin, consent mode blocking without modelling | Duplicates: thank-you page reloads, tag fired twice, purchase sent from both Tag Manager and a plugin |
| Google Ads (one conversion type, by conversion time) | below 1.00; the level depends on how much of the business comes from ads | Normal if ads drive a small share; check status and tag if near 0 | Over-counting: two primary actions for one event, "Every" on leads, a broad action such as a page view marked as purchase |
| Meta (one result type) | below 1.00 | Pixel missing on the thank-you page, consent blocking, no Conversions API | Pixel and Conversions API not deduplicated, pixel installed twice, or two pixels |
| Sum of ad platforms | may exceed 1.00 | (none) | Attribution overlap: several platforms claim the same order. Not a tracking error; budget decisions should use the real count |

## Breaks and spikes

- Two or more broken days in a row are an incident; report the window and the spend inside it.
- The change date often matches a site release, a new plugin or a Tag Manager publish. Ask the user what changed that day.
- For Meta and for Google Ads click-time columns, use 3-day rolling sums.
- A GA4 import into Google Ads that stops shows up in that action's own daily series (file 3, per action); a mixed total only hints at it.

## Values

| Evidence | Likely cause | Fix |
|---|---|---|
| Platform average value about 100 × real | value sent in cents | change the data layer or the tag to send units |
| All conversions have the same value | static default value in the action | use the transaction-specific value |
| Value 0 or missing | value not passed | pass value and currency with the event |
| Value includes tax and shipping in one platform but not in another | different definitions | pick one definition and use it everywhere |

## Google Ads

| Evidence | Fix and where |
|---|---|
| Two primary actions for one event | Report three facts separately: which actions each bidding campaign's goals include (campaign Settings > Goals), which actions appear in each campaign's Conversions column (file 9), and whether the same order is really counted twice (matched order or transaction IDs, or a test purchase seen by both actions; until then "likely, not confirmed"). Before any account-level change, check every bidding campaign and every custom goal that uses the actions. Only after the duplicate is confirmed and the goals are known, explain the manual fix: set one action to Secondary in Goals > Conversions > Summary for standard goals, or remove the extra action from the custom goal that uses it |
| Lead action counting "Every" | open the action > Count > One |
| Purchase action counting "One" | open the action > Count > Every |
| Primary action Inactive, No recent conversions or Unverified while spending | check the tag on the conversion page with Tag Assistant; fix the trigger or the import |
| Primary action is a page view, click or add-to-cart | first check the intended optimisation event and every affected campaign goal; if the campaign really bids on the wrong event, explain the manual goal change for that setup |
| Enhanced conversions off | consider turning it on (Goals > Conversions > Settings) for better matching |

Warn: changing which actions are primary changes what Smart Bidding optimises for in every campaign on account-default goals. Expect a period of relearning and watch cost per conversion for 1 to 2 weeks. A secondary action inside a custom goal is still used for bidding by the campaigns on that goal.

## GA4

| Evidence | Fix and where |
|---|---|
| Transaction IDs appearing more than once | stop the purchase event firing on reload; GA4 removes repeated transaction IDs only in some cases, so fix it at the source. Confirm with a test purchase in DebugView: one `purchase` event, one `transaction_id` |
| Transaction ID "(not set)" | send transaction_id with every purchase event |
| Purchases from paypal.com, stripe.com, klarna.com or the own domain | Admin > Data streams > the web stream > Configure tag settings > Show all > List unwanted referrals (https://support.google.com/analytics/answer/10327750). It does not fix past data |
| Unassigned above 5% of key events | tag campaign links with utm_source, utm_medium and utm_campaign; check that the tag loads before redirects |
| The business event is not marked as a key event | Admin > Data display > Key events |

## Meta

| Evidence | Fix and where |
|---|---|
| Only browser events | set up the Conversions API (partner integration in the shop, or Events Manager > the dataset > Settings) |
| Browser and server events, Meta purchases about equal to or above real orders | send the same event name and event ID from pixel and server so Meta can deduplicate. Confirm with a test purchase in Events Manager > Test events: both events arrive with the same event ID and one is marked deduplicated |
| Event match quality below 6 for the optimisation event | send more customer information with server events (hashed email, phone, external ID, click ID) |
| Two pixel IDs on the site | remove the old pixel or make sure each fires only once per event |

## Money in findings

- **Observed numbers are exact:** counts, ratios, dates and spend in the period come straight from the exports, with the formula shown once.
- **Projections are an order of magnitude:** a saving, a loss or a monthly effect is written as "tens / hundreds / thousands of EUR a month at current spend" (in the account's currency), never as an exact amount. The noise on a projection is too large for an exact figure.
- **Never promise a saving.** Spend that bids on a wrong number is "spend steered by a wrong signal", not money lost.
- **Never add overlapping amounts.** The same campaign can be exposed to two problems; give each finding its own amount.
- **Upper bounds are named as such.** If the data cannot tell which campaigns are affected, the amount is an upper bound and the report says so.

## Spend at stake, per platform

- **Google Ads:** cost of campaigns with conversion-based bid strategies (Target CPA, Target ROAS, Maximize conversions, Maximize conversion value) whose goals include the affected action. If goals per campaign are unknown, the sum over all such campaigns is an upper bound. Campaigns on manual bidding or click bidding are affected only in reporting.
- **Meta:** spend of ad sets whose optimisation event is the affected event (check the performance goal, not only the result indicator). For a resolved break or spike, count only their spend during the incident. For an ongoing one, count from the change date to the end of the period.
- **GA4:** problems affect bidding only if the affected key event is imported into Google Ads and used in a campaign's goals. A standard goal can use a biddable Primary import; a custom goal can also include a Secondary import. If that is unknown, check the goals before you attribute spend. If the action is not used for bidding, the impact is reporting only.
