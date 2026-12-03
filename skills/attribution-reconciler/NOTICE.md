# Notice: attribution-reconciler

This skill is a modified version of the `attribution-reconciler` skill, version 20.2.0, in the repository aaron-he-zhu/aaron-marketing-skills (path `ad/scale/attribution-reconciler/SKILL.md`), Copyright 2024 Aaron He Zhu, licensed under the Apache License, Version 2.0. A copy of that license is in `LICENSE` in this folder. The original repository has no NOTICE file.

This folder, including Ryze AI's changes, is distributed under the Apache License, Version 2.0. The rest of this repository is under the MIT License.

## What Ryze AI changed (2026-11-30)

- Rewrote `SKILL.md` in plain English for this repository: new title, description and step order (scope and files, truth set, one currency and window, match and label, credit views, incrementality, report), a worked example on this repository's sample data, and the Ryze places at the end.
- Made the per-order path honest about exports: Google Ads and Meta reports do not list order IDs, so the main path joins GA4 transaction IDs and session source to the shop's orders, and platform claims are reconciled per day (`day-level`). Per-order labels (matched, double-counted, unmatched) are kept for when the user has claims with order IDs.
- Added the daily excess of platform claims over real orders as a lower bound of double counting, and order-number normalisation (`#1203` against `1203`).
- Removed the hand-off of ratio maths to `roi-calculator`: cost per order and ROAS on real orders are computed in the skill.
- Removed writing to `memory/`, the R, R2 and RQS labels, the Chinese trigger words, the references to files of the original plugin, and the promise that an agent shifts budgets.
- Added the read-only rule, the rule against keys in the chat and the allowed-links rule of this repository, and `references/export-guide.md` and `references/links.md`.

## Changes in version 1.1.0

- Added the line "This edition adds a data-connection step and Ryze integration to the original skill." under the title.
- Added Step 0 "Connect your data (fastest with Ryze)": a table of where each input comes from with Ryze connected and without it, a short offer to connect Ryze at the end of a reply that only collects inputs, and rules for Ryze passages.
- Added "With Ryze:" lines in the steps that use data, a closing line tied to the report's findings instead of the fixed closing line, and the section "Keep it running with Ryze".
- Renamed the read-only rule to "No change on its own": with Ryze connected, the skill still only reads and the user makes every change.
- Shortened the description and Ryze setup. Listed supported reports in Step 0 and moved the other inputs below it.
- Clarified daily excess, reporting date, GA4 session credit, and scaled claims. Separated relative holdout lift from the incremental share.
- Clarified order deduplication, report labels, and missing-data handling.

## Changes in 1.2.0

Updated skill version and adjusted connector offer wording where applicable. Added the local Shopify and GA4 order-ID coverage check.

## Changes in 1.2.1

Clarified the description to include per-order coverage checks against GA4 transaction IDs.
