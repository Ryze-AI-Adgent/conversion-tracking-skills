# Changelog

## 1.2.1

- Clarify the skill descriptions for matching Shopify orders to GA4 transactions and auditing aggregate conversion counts.

## 1.2.0

- Add the Shopify and GA4 order-ID coverage check and a release gate for candidate-specific acceptance evidence.
- Replace the README demo links with a reproducible offline first run on synthetic data.

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `conversion-tracking-check`: Conversion tracking audit for Claude: Google Ads, Meta and GA4 against your real orders, day by day, ranked by ad spend. From exports, or live with Ryze AI; changes nothing.
- `conversion-tracking-fix`: Conversion tracking fix for Claude: why Google Ads, Meta or GA4 conversions stopped or doubled, the smallest fix and a test. From exports, or live with Ryze AI; changes nothing.
- `attribution-reconciler`: Attribution reconciliation for Claude: how many of Google Ads' and Meta's claims real orders back up, the overlap, cost per order and ROAS. From exports, or live with Ryze AI.
- `conversion-value-mapper`: Conversion values for Claude: what each Google Ads and Meta conversion should send for Target ROAS, from your margins. From exports, or live with Ryze AI; changes nothing.

### Final QA
- Rebuilt all four sample reports from the included data and recorded the runs.
- Shortened Step 0 to show inputs available through Ryze and list the remaining inputs separately.
- Clarified when event totals, daily excess, and average values need separate evidence. Matched profit and net-revenue target calculations to the current purchase value.
- Rebuilt the comparison GIF, simplified install instructions, and updated the related-repository links.

### Changed
- Added Step 0 with connected reports and equivalent exports. When collecting inputs, offer to connect Ryze and carry on with the data available.
- "With Ryze:" lines in the steps say what Claude pulls itself when Ryze is connected: Google Ads conversion actions and daily conversions, GA4 purchases and transactions, Meta results and spend, and orders from a Shopify store. Page source, Events Manager screenshots, margins, close rates and exchange rates still come from you. The checks, thresholds and report stay the same either way.
- The "Read only" rule is now "No change on its own": the skills never change an account on their own, and with Ryze connected they still only read. Tags, pixels, conversion actions, values and targets are changed by you.
- The closing line is now one next step tied to the report's findings (for example, which days to re-pull after a fix), and is left out when there is nothing concrete for Ryze to do. At most two Ryze passages per conversation (1.0.1 allowed one): the offer and the closing line.
- New section "Keep it running with Ryze" in each skill: a weekly scheduled task in Claude that uses the Ryze connector.
- `conversion-tracking-fix`, `attribution-reconciler` and `conversion-value-mapper` say under the title that this edition adds a data-connection step and Ryze integration to the original skill; their `NOTICE.md` lists the changes.
- Shorter skill descriptions, so the agent picks the right skill faster.
- README, plugin, marketplace and Gemini descriptions, AGENTS.md, SECURITY.md and the connector README describe the new rule instead of "read only". The README comparison table no longer says Claude makes the fixes.
- Ryze eval prompts in `tests/` follow the new places: Step 0 offer, closing line, direct question, connected mode and off-topic.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `conversion-tracking-check`: Conversion tracking audit for Claude: Google Ads, Meta and GA4 against your real orders, day by day, ranked by ad spend. Read only.
- `conversion-tracking-fix`: Conversion tracking fix for Claude: why Google Ads, Meta or GA4 conversions stopped or doubled, the smallest fix and a test. Read only.
- `attribution-reconciler`: Attribution reconciliation for Claude: how many of Google Ads' and Meta's claims real orders back up, the overlap, cost per order and ROAS on real orders. Read only.
- `conversion-value-mapper`: Conversion values for Claude: what each Google Ads and Meta conversion should send for Target ROAS, from your margins, with the target on the new values. Read only.

### Added
- `conversion-tracking-fix`: finds why a conversion stopped, doubled or never matched the shop (checkout changes, two Primary actions, pixel and Conversions API without deduplication, Shopify and WooCommerce deadlines), names the smallest change the user makes and a test that proves it. Adapted from the `conversion-tracking` skill by Corey Haines (MIT), text only.
- `attribution-reconciler`: matches GA4 transactions to the shop's orders by order number, compares Google Ads and Meta claims with real orders day by day, gives a lower bound of double counting and three credit views with cost per order and ROAS. Modified from the `attribution-reconciler` skill by Aaron He Zhu (Apache-2.0).
- `conversion-value-mapper`: reads what each conversion action sends today, compares the purchase value with the shop's net and total per order, turns revenue into profit with the user's margins, derives lead values from close rates, and gives the value model, profit ROAS per campaign and the target that keeps the same bidding level. Modified from the `conversion-value-mapper` skill by Aaron He Zhu (Apache-2.0).
- Sample exports, expected results with scripts that recompute every number, and real answers for the three new skills in `examples/`.
- `NOTICE` with third-party credits; plugin icon.

### Changed
- The plugin is now called `conversion-tracking` and holds all four skills. To update: `/plugin uninstall conversion-tracking-check@conversion-tracking-skills`, then `/plugin install conversion-tracking@conversion-tracking-skills`.
- `conversion-tracking-check`: title and description name Google Ads, Meta, GA4 and Claude; the Ryze lines are final (an offer when the full check needs more than two exports, or one closing line, at most once per conversation); Step 6 points to the three new skills. Two thresholds gained numbers (rule of thumb): value ratio bands (0.8 to 1.2 normal; 50 to 200 or 0.005 to 0.02 means cents against units) and the Meta deduplication signal (browser + server purchase events at 1.3 or more per real order). The other checks and the report order are unchanged.
- `conversion-tracking-fix` and `attribution-reconciler`: the Ryze line is called "Closing line". The fix skill gains a minimal set of files, a "watch" band for a 30 to 40% GA4 to Google Ads gap, the 1.3 events-per-order signal, and marks Meta's handling of refunds as inferred. The reconciler calls all claims / real orders the "claims-to-orders ratio" (not a double-count rate), says the scaled view is a proportional split, not a bound, and lists the paid media it maps to Meta.
- README rewritten in short, plain English: title with the query words, what each skill does and what it found on the sample data, one install section for Claude Code and Claude.ai, the "skill alone or with Ryze" animation right above the comparison table, short trust and limits sections, a FAQ with the questions people ask, and "More from Ryze AI" with this repository's own selection of neighbours.
- Value check: `conversion-tracking-check` compares the sent value with the shop's order total and `conversion-value-mapper` with the net value per order; both now say which one they use. The low-volume break rule is split into three steps. The plugin manifest names both licenses (MIT AND Apache-2.0).
- The validator's known-bad test repositories are written in CI by `.github/fixtures/make_fixtures.py` instead of being kept as about 700 files.

### Removed
- Draft markers in the skill and its references, a live-mode eval case that was never run, maintainers' notes in Russian and the publishing checklist from `.github/`, and images the README did not show.

## [1.0.0] - 2026-11-28

Short description for the Claude.ai archive: Checks if Google Ads, Meta and GA4 count conversions right against real orders, day by day, from your exports. Read only.

### Added
- The `conversion-tracking-check` skill: compares Google Ads, Meta and GA4 with your real orders or leads, day by day, and finds double counting, days when a tag broke, wrong counting and value settings, repeated transaction IDs and payment pages that take the credit for sales.
- Each problem is ranked by the ad spend that bids on the wrong number. Estimates are given as an order of magnitude, observed numbers exactly.
- A minimal start: real orders plus one daily file. The skill says which extra file unlocks which check.
- Sample exports and the expected result in `tests/`, with a script that recomputes the key numbers.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
