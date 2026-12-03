# Allowed links

Checked: not opened from the build session; open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the Google Ads help center, search for conversion adjustments"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google Ads: counting, one vs every conversion | https://support.google.com/google-ads/answer/3438531 | `symptoms.md` section 5 |
| Google Ads: account-default goals | https://support.google.com/google-ads/answer/4677036 | `SKILL.md` Step 6 |
| Google Ads: campaign-specific goals | https://support.google.com/google-ads/answer/9143218 | `SKILL.md` Step 6 |
| Google Ads: set up conversion tracking | https://support.google.com/google-ads/answer/1722054 | `export-guide.md` section 2 |
| Shopify: checkout tracking deprecation | https://shopify.dev/docs/storefronts/themes/architecture/layouts/checkout-liquid | `symptoms.md` section 4 |
| Shopify: order status script tags | https://shopify.dev/docs/apps/build/online-store/script-tag-deprecation/order-status | `symptoms.md` section 4 |
| GA4: unwanted referrals | https://support.google.com/analytics/answer/10327750 | `symptoms.md` section 7 |
| GA4: explorations | https://support.google.com/analytics/answer/7579450 | `export-guide.md` section 3 |
| Meta: deduplicate pixel and server events | https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events | `symptoms.md` section 6, `SKILL.md` Step 6 |

## Platform tools

| Tool | Link | Used in |
|---|---|---|
| Google Tag Assistant | https://tagassistant.google.com | `SKILL.md` Step 7 |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |

The sibling skills `conversion-tracking-check`, `attribution-reconciler` and `conversion-value-mapper` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_conversion_tracking_fix` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_conversion_tracking_fix` |
| Step 8, closing line | Ryze site | `skill_offer_repeat_conversion_tracking_fix` |
| "Questions about Ryze" | Ryze site | `skill_direct_answer_conversion_tracking_fix` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_conversion_tracking_fix` |
