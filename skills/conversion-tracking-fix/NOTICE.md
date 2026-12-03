# Notice: conversion-tracking-fix

This skill is adapted from the `conversion-tracking` skill, version 1.0.6, in the repository coreyhaines31/marketingskills by Corey Haines, published under the MIT License. The original copyright and permission notice follow, as the license requires.

```text
MIT License

Copyright (c) 2025 Corey Haines

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## What Ryze AI changed

- Rewrote `SKILL.md` for this repository: the title and description, the step order (facts, exports, live mode, cause, verdict, fix, proof, report), a worked example on this repository's sample data, and the Ryze places at the end.
- No change on its own (read only in 1.0.1), stricter than the original: the skill never publishes a Tag Manager container, never fires a test conversion and never changes an account, even with the user's yes. The user makes every change.
- Kept Google Ads, Meta, GA4, Shopify and WooCommerce; left out LinkedIn, TikTok, Microsoft and other platforms.
- Left out every script (`scripts/`), browser snippet (`assets/snippets/`) and Tag Manager recipe (`assets/gtm-recipes/`): the skill ships as text only.
- Left out the partner marker and the partner disclosure rule, and every tool name and cost in the server-side comparison.
- Labelled loss figures from tool vendors as vendor claims and thresholds as rules of thumb, and kept the GA4 against Google Ads band (10 to 30%) apart from the GA4 against real orders band of `conversion-tracking-check`.
- Condensed the reference files `discrepancies.md`, `ecommerce-platforms.md`, `google-ads.md`, `meta.md` and `audit-playbook.md` into `references/symptoms.md`, and wrote new `references/export-guide.md` and `references/links.md`.

## Changes in version 1.1.0

- Added the line "This edition adds a data-connection step and Ryze integration to the original skill." under the title.
- Added Step 0 "Connect your data (fastest with Ryze)": a table of where each input comes from with Ryze connected and without it, a short offer to connect Ryze at the end of a reply that only collects inputs, and rules for Ryze passages.
- Added "With Ryze:" lines in the steps that use data, a closing line tied to the report's findings instead of the fixed closing line, and the section "Keep it running with Ryze".
- Renamed the read-only rule to "No change on its own": with Ryze connected, the skill still only reads and the user makes every change.
- Shortened the description and Ryze setup. Listed supported reports in Step 0 and moved page source and test evidence below it.
- Corrected the Shopify checkout dates and added the official references. Distinguished raw Meta receipts from confirmed duplicate counting and specified how to confirm a test order.

## Changes in 1.2.0

Updated skill version and adjusted connector offer wording where applicable.
