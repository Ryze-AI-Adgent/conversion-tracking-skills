# Notice: conversion-value-mapper

This skill is a modified version of the `conversion-value-mapper` skill, version 20.2.0, in the repository aaron-he-zhu/aaron-marketing-skills (path `ad/activate/conversion-value-mapper/SKILL.md`), Copyright 2024 Aaron He Zhu, licensed under the Apache License, Version 2.0. A copy of that license is in `LICENSE` in this folder. The original repository has no NOTICE file.

This folder, including Ryze AI's changes, is distributed under the Apache License, Version 2.0. The rest of this repository is under the MIT License.

## What Ryze AI changed (2026-11-30)

- Rewrote `SKILL.md` in plain English for this repository: new title, description and step order (scope and files, inventory, what the purchase value contains, revenue to profit, leads and calls, static or dynamic, value against profit and the new target, report), a worked example on this repository's sample data, and the Ryze places at the end.
- Kept the method of the original: net value = revenue × margin, proxy values for leads from order value and close rate, the Measured / User-provided / Estimated labels, the rule never to guess a margin or a proxy, the choice between static and dynamic values, and the check that flags a platform value about three times the real contribution (labelled as the original author's rule of thumb).
- Added: the comparison of value per purchase with the shop's net and total per order (tax and shipping in the value), the static-value test on daily values, Primary sign-ups under Maximize conversions, profit ROAS per campaign, and the arithmetic for a target on the new values.
- Removed writing to `memory/`, the handoff summary, the R1, R2 and RQS labels, the Chinese trigger words, the references to files and skills of the original plugin, and the hand-off to `ad-account-auditor`.
- Added the read-only rule, the rule against keys in the chat and the allowed-links rule of this repository, and `references/export-guide.md` and `references/links.md`.

## Changes in version 1.1.0

- Added the line "This edition adds a data-connection step and Ryze integration to the original skill." under the title.
- Added Step 0 "Connect your data (fastest with Ryze)": a table of where each input comes from with Ryze connected and without it, a short offer to connect Ryze at the end of a reply that only collects inputs, and rules for Ryze passages.
- Added "With Ryze:" lines in the steps that use data, a closing line tied to the report's findings instead of the fixed closing line, and the section "Keep it running with Ryze".
- Renamed the read-only rule to "No change on its own": with Ryze connected, the skill still only reads and the user makes every change.
- Shortened the description and Ryze setup. Listed supported reports in Step 0 and moved business inputs below it.
- Made the fixed-value result a hypothesis until confirmed. Clarified campaign goal checks, lead-only inputs, missing margins, break-even calculations, and target estimates.

## Changes in 1.2.0

Updated skill version and adjusted connector offer wording where applicable.
