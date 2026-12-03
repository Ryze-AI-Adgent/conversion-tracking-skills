# Export guide

Checked: menu paths were written from the platforms' help pages, not clicked through in a live account on publishing day. Platforms change menus. If a path is wrong, please open a "Platform changed" issue.

Use the same 30 complete days everywhere, ending at least 3 days ago. Give the user only the sections for platforms they use. If their screen looks different, describe what the file must contain and name the platform's help page from `links.md`.

## 1. Real orders or leads (ground truth)

**File:** orders or leads, one row each
**Path:** Shopify: Orders > Export > the date range > CSV. Other shops or a CRM: any export with one row per order or lead.
**Format:** CSV
**Columns the skill uses:** Shopify `Name` (order number), `Created at`, `Total`, `Financial Status`, `Cancelled at`; elsewhere date and time created, ID, value, status
**Can be removed before upload:** customer names, emails, phone numbers, addresses
**In the minimal set:** yes

Exclude test, cancelled and spam rows before comparing. A daily count typed into a table is acceptable if nothing else exists; say the check is weaker.

## 2. Google Ads conversion actions

**File:** conversion actions summary
**Path:** Goals > Conversions > Summary, then download the table as CSV
**Format:** CSV
**Columns the skill uses:** `Conversion action`, `Action optimization` (Primary or Secondary), `Conversion source`, `Category`, `Status`, `Count` (One or Every), `Click-through conversion window`, `All conv.`, `All conv. value`
**Also useful:** a screenshot of each primary action's settings page (counting, value, windows, enhanced conversions)
**In the minimal set:** no: unlocks check D

Help: https://support.google.com/google-ads/answer/1722054 (set up conversion tracking) and https://support.google.com/google-ads/answer/3438531 (counting options).

## 3. Google Ads conversions per day

**File:** conversions per day and per action, and spend per day
**Path:** Insights and reports > Report editor, rows `Day` and `Conversion action`, metrics `All conv. (by conv. time)` and `All conv. value (by conv. time)`. Spend per day: Campaigns table with the date range set, Segment > Time > Day, columns `Cost`, `All conv.`, `All conv. (by conv. time)`, `All conv. value (by conv. time)`.
**Format:** CSV
**In the minimal set:** yes, as the one daily file (or file 4 or 7)

Help on downloading reports: https://support.google.com/google-ads/answer/2404176.

## 4. GA4 key events per day, and transaction IDs

**File:** key events per day; purchases per transaction ID
**Path:** Explore > Free form. Rows: `Date`. Columns: `Event name`. Values: `Event count`. Filter: event name exactly matches each key event (purchase, generate_lead and so on). Export > CSV. Second tab: rows `Transaction ID`, values `Ecommerce purchases` (or `Transactions`) and `Purchase revenue`, all rows shown, export as CSV.
**Also useful:** a screenshot of Admin > Data display > Key events
**In the minimal set:** the daily tab is (as the one daily file); the transaction ID tab unlocks check E1

Keep this report apart from session reports: a filter on event name changes session counts. Help: https://support.google.com/analytics/answer/7579450 (explorations).

## 5. GA4 key events by source

**File:** traffic acquisition by session source / medium
**Path:** Reports > Acquisition > Traffic acquisition, primary dimension `Session source / medium`, metrics `Key events` (choose the purchase or lead event) and `Sessions`. Share > Download file > CSV. Also note the Unassigned row in the `Session primary channel group` view.
**In the minimal set:** no: unlocks checks E2 and E3

## 6. Meta Events Manager

**File:** a screenshot, not an export
**Path:** Events Manager > Data sources > the dataset (pixel) > Overview (the menu may be called "Datasets" in the user's account)
**What it must show:** each event with its total, the browser and server split (connection method), and the event match quality for Purchase or Lead
**In the minimal set:** no: unlocks check F

Help: https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events (deduplication).

## 7. Meta Ads results per day

**File:** results per day with spend
**Path:** Ads Manager > Campaigns tab, date range set, Breakdown > By time > Day. Columns `Amount spent`, `Results`, `Result indicator`, `Purchases` (or `Leads`), `Purchases conversion value`, `Attribution setting`. Reports > Export table data > CSV. Do the same on the Ad sets tab if ad sets optimise for different events.
**In the minimal set:** yes, as the one daily file (or file 3 or 4)

The `Attribution setting` column shows the window (often 7-day click). Totals for the last days of the period can still grow until that window closes.

## 8. Spend by campaign with bid strategy

**File:** spend per campaign or ad set
**Path:** Google Ads: Campaigns table with `Cost` and `Bid strategy type`. Meta: Ad sets table with `Amount spent`, `Result indicator` and the ad set's performance goal (the optimisation event; the result indicator alone can differ from it).
**In the minimal set:** no: unlocks money at stake. Often already covered by files 3 and 7 if those columns are added.

## 9. Google Ads conversions per campaign and per action

**File:** conversions per campaign and conversion action
**Path:** Report editor, rows `Campaign` and `Conversion action`, metrics `Conversions` and `All conv.`, same dates. Plus a screenshot of each spending campaign's Settings > Goals ("Use account goals", campaign-specific goals or a custom goal).
**In the minimal set:** no: unlocks the bidding part of check D and exact money at stake

An action counts in a campaign's Conversions column only if it is in that campaign's goals. Help: https://support.google.com/google-ads/answer/4677036 and https://support.google.com/google-ads/answer/9143218.
