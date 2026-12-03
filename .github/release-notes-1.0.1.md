# Conversion tracking Claude skills 1.0.1

## Highlights
- Three new skills next to the audit: `conversion-tracking-fix` (why a conversion stopped or doubled, the smallest change and a test), `attribution-reconciler` (how many of Google Ads' and Meta's claims real orders back up) and `conversion-value-mapper` (what each conversion should send so Target ROAS bids on profit).
- Titles and descriptions name Google Ads, Meta, GA4 and Claude, so your agent picks the right skill.
- A shorter README with one install section and a FAQ with the questions people ask.

## Fixes
- Draft markers removed from the audit skill and its references.
- Plugin icon added for Claude Code.

## Upgrade notes
- Claude Code plugin: the plugin is now called `conversion-tracking`. Run `/plugin uninstall conversion-tracking-check@conversion-tracking-skills`, `/plugin marketplace update conversion-tracking-skills`, then `/plugin install conversion-tracking@conversion-tracking-skills`.
- `npx skills`: run `npx skills update`.
- Claude.ai: upload `conversion-tracking-check.zip`, `conversion-tracking-fix.zip`, `attribution-reconciler.zip` and `conversion-value-mapper.zip` attached to this release.

The audit's checks are the same as in 1.0.0, with two thresholds given numbers; its recorded test runs are from 1.0.0. The three new skills were each run once on sample data by the session that wrote them. Full list of changes: [CHANGELOG.md](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=release_notes_1_0_1) and Claude reads your Google Ads, Meta and GA4 numbers itself, with fewer exports.
