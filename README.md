<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-conversion-tracking-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4</h1>

<p align="center">Audit conversion tracking for Google Ads, Meta Ads, and GA4. Start with Shopify and GA4 exports to find missing orders and duplicate transactions, then compare what your ad platforms report.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-conversion-tracking-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/c11c0144-b95c-406f-a79e-78e453daa8c9

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4 workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Reconcile conversion counts against Shopify or CRM records | ✅ | ✅ |
| Review the release gate using local test evidence | ✅ | ✅ |
| Map conversion value using supplied data | ✅ | ✅ |
| Read available Shopify orders directly | ❌ | ✅ |
| Read available Google Ads conversion actions directly | ❌ | ✅ |
| Run reports for a connected GA4 property | ❌ | ✅ |

These skills check conversion tracking from the reports and order data you provide without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling live data from connected accounts.

## Quick start

Unpack the v1.2.1 source package and run this command with Python 3.9 or later. It uses sample [Shopify orders](examples/data/reconcile/shopify-orders.csv) and [GA4 transactions](examples/data/reconcile/ga4-transactions.csv).

```bash
python -B skills/attribution-reconciler/scripts/order_coverage.py examples/data/reconcile/shopify-orders.csv examples/data/reconcile/ga4-transactions.csv
```

**Expected result.** 64 eligible orders, 57 matched (89.06%), 7 missing, duplicate GA4 ID 1230, and GA4 ID 1214 outside the eligible orders.

Use exports from the same store for the same dates. ID coverage shows which orders also appear in GA4. For a comparison of platform-reported conversions and revenue, see the [full attribution example](examples/real-run-reconcile.md).

**In Claude.** [Install](#install) the [attribution-reconciler skill](skills/attribution-reconciler/SKILL.md), attach the same files, and ask: “Compare the eligible order IDs and GA4 transaction IDs. Report coverage, duplicate IDs and GA4 IDs outside the eligible ledger. Use these files only.”

### Check whether a checkout candidate is ready

```bash
python -B skills/conversion-release-gate/scripts/release_gate.py examples/data/release-gate/required-cases.csv examples/data/release-gate/test-runs.csv --candidate checkout-v2
```

The sample candidate returns **hold**. The command exits with status 0 when it completes a valid evaluation. Read the JSON `decision` field for the outcome. Desktop with consent passed. Mobile with consent sent two events, though the test expected one. Mobile without consent had no evidence for this candidate. See the [release gate skill](skills/conversion-release-gate/SKILL.md) for the test matrix and required evidence.

## Install

**Claude Code from an unpacked source ZIP.** In your terminal, run:

```bash
claude plugin marketplace add "/absolute/path/to/ryze-ai-agent-conversion-tracking-skills" --scope user --json
claude plugin install conversion-tracking@conversion-tracking-skills --scope user --json
claude plugin list --json
```

Use the full path to the folder containing `.claude-plugin/marketplace.json`. These commands were verified with Claude Code 2.1.333 on an unpacked v1.2.0 candidate.

**Claude Code from GitHub.** Run these commands at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills
/plugin install conversion-tracking@conversion-tracking-skills
```

Shell alternative for Claude Code: `npx skills add Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills -a claude-code`.

**Claude.ai or Claude Desktop.** Zip a folder from `skills/` so the archive contains `<skill>/SKILL.md`. Enable code execution. Go to **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill.

<details>
<summary>Update the skills</summary>

In Claude Code, run `/plugin marketplace update conversion-tracking-skills`, then update the plugin in `/plugin`. For Claude.ai or Desktop, upload the new ZIPs. See the [changelog](.github/CHANGELOG.md).

</details>

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Conversion tracking check](skills/conversion-tracking-check/SKILL.md) | “Are Google Ads, Meta Ads, and GA4 counting my orders correctly?” | Daily counts, gaps, spikes, and the ad spend affected |
| [Conversion tracking fix](skills/conversion-tracking-fix/SKILL.md) | “GA4 stopped counting purchases when we changed checkout. How do I fix it?” | The likely cause, the exact change to make, and a test |
| [Attribution reconciler](skills/attribution-reconciler/SKILL.md) | “Why do my ad platforms claim more sales than I had?” | Claims against real orders, overlap, cost per order, and return on ad spend (ROAS) |
| [Conversion value mapper](skills/conversion-value-mapper/SKILL.md) | “What should each conversion be worth if I want to bid on profit?” | Values for orders and leads, plus estimated targets for the new values |
| [Conversion release gate](skills/conversion-release-gate/SKILL.md) | “Do these checkout results clear my release checks?” | Ready or hold, with failed and missing cases |

## What to export

Start with orders or leads and one daily report for the same dates. For a deeper check, use the export guide for [tracking](skills/conversion-tracking-check/references/export-guide.md), [fixes](skills/conversion-tracking-fix/references/export-guide.md), [attribution](skills/attribution-reconciler/references/export-guide.md), or [values](skills/conversion-value-mapper/references/export-guide.md).

## Files and hosted connector

Run the file examples without connecting an account. Each skill lists any other exports or screenshots it needs.

### Connect [Ryze AI](https://www.get-ryze.ai/)

Use the hosted MCP connector for live reports. The offline checks run without account authorization and make no live requests. Before using a connected account, check the available tools and permissions in your client.

In Claude Code, run `/plugin install ryze-connector@conversion-tracking-skills`. In Claude.ai or Claude Desktop, add `https://connector.get-ryze.ai/mcp` as a custom connector under **Connectors**. Connect your platforms in [Ryze](https://www.get-ryze.ai/) and start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=readme_connect_help)

## Trust

**Read-only checks.** Claude reads your exports or reports from connected accounts. You apply fixes and run test conversions. Remove customer names, email addresses, and addresses before sharing exports. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=readme_permissions)

## Limits

Aggregate ad reports cannot identify individual orders. Tag diagnosis may need page source or an Events Manager screenshot. Profit estimates need margins from your business. See the [test runs](tests/README.md).

## FAQ

<a name="why-do-google-ads-meta-ads-and-ga4-report-different-conversion-counts"></a>

<details>
<summary>Why do Google Ads, Meta Ads, and GA4 report different conversion counts?</summary>

Google Ads and Meta Ads can credit the same purchase to their own ads. GA4 has its own reporting rules and can miss purchases due to consent choices, blockers, or a broken tag. Compare complete dates in the same time zone and account for attribution windows and reporting delays.

</details>

<a name="can-claude-tell-which-platform-drove-an-order"></a>

<details>
<summary>Can Claude tell which platform drove an order?</summary>

It can match order IDs to GA4 transactions or to platform logs that include the order IDs. Daily ad totals show where platform-reported conversions differ from your order counts. A controlled test can estimate how many sales would have happened without the ads.

</details>

<a name="does-this-work-with-leads"></a>

<details>
<summary>Does this work with leads?</summary>

Yes. Use confirmed leads or sales from your CRM as the baseline. For lead values, provide the close rate, average net order value, and margin.

</details>

<a name="can-claude-audit-my-conversion-tracking-without-csv-exports"></a>

<details>
<summary>Can Claude audit my conversion tracking without CSV exports?</summary>

Yes. With the [Ryze](https://www.get-ryze.ai/) MCP connector, Claude can read the Google Ads, Meta Ads, GA4, and Shopify accounts you connect. Bring an export for other shops or CRMs.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/) builds and maintains these skills. Support the project by starring it, sharing it, or [using it with Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=readme_sponsor_connect).

## Contributing

Report a wrong result with a sample export stripped of personal data. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.
- [Ryze AI - Meta Ads Claude Skills for Facebook and Instagram Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills): Meta Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for Facebook and Instagram audits, creative fatigue, overlap, and A/B tests.
- [Ryze AI - Google Analytics MCP and Google Analytics skill pack for Claude](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp): Claude skills to analyze GA4 acquisition, landing pages and key events from exports or authorized hosted reports.

## License

[MIT](LICENSE)

The attribution reconciler and conversion value mapper retain their Apache 2.0 licenses. See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
