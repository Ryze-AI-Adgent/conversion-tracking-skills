# Sample runs

Codex ran each version 1.1.0 skill with the included sample exports. Python recalculated the figures from those files. Each test folder includes the prompt, expected findings, and run notes.

| Skill | Data | Report | Test |
|---|---|---|---|
| Conversion tracking check | 30 days of Shopify, Google Ads, GA4, and Meta Ads data | [Audit](real-run.md) | [Prompt and run notes](../tests/conversion-tracking-check/runs.md) |
| Conversion tracking fix | 14 days of data and saved page source from a WooCommerce checkout change | [Diagnosis](real-run-fix.md) | [Prompt and run notes](../tests/conversion-tracking-fix/runs.md) |
| Attribution reconciler | Seven days of Shopify, GA4, Google Ads, and Meta Ads data | [Reconciliation](real-run-reconcile.md) | [Prompt and run notes](../tests/attribution-reconciler/runs.md) |
| Conversion value mapper | 28 days of Shopify sales, action settings, and margins | [Value check](real-run-values.md) | [Prompt and run notes](../tests/conversion-value-mapper/runs.md) |

## Conversion release gate

Use the [required cases](data/release-gate/required-cases.csv) and [test runs](data/release-gate/test-runs.csv) for the candidate checkout-v2. Follow the [quick start](../README.md#check-whether-a-checkout-candidate-is-ready) to reproduce the Hold result.
