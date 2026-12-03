# Allowed links

Checked: not opened from the build session; open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the Google Ads help center, search for conversion counting"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google Ads: counting, one vs every conversion | https://support.google.com/google-ads/answer/3438531 | `checks.md` row D1, `export-guide.md` section 2 |
| Google Ads: account-default goals | https://support.google.com/google-ads/answer/4677036 | `checks.md` row D2, `export-guide.md` section 9 |
| Google Ads: campaign-specific goals | https://support.google.com/google-ads/answer/9143218 | `checks.md` row D2, `export-guide.md` section 9 |
| Google Ads: set up conversion tracking | https://support.google.com/google-ads/answer/1722054 | `export-guide.md` section 2 |
| Google Ads: download reports | https://support.google.com/google-ads/answer/2404176 | `export-guide.md` section 3 |
| GA4: unwanted referrals | https://support.google.com/analytics/answer/10327750 | `checks.md` row E2 and GA4 table |
| GA4: explorations | https://support.google.com/analytics/answer/7579450 | `export-guide.md` section 4 |
| Meta: deduplicate pixel and server events | https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events | `checks.md` rows F1 and F2, `export-guide.md` section 6 |

## Platform tools

| Tool | Link | Used in |
|---|---|---|
| Google Tag Assistant | https://tagassistant.google.com | `SKILL.md` Step 5, test guide |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports` |
| Step 6, closing line | Ryze site | `skill_offer_repeat` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running` |

## This repository and sibling repositories

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills/issues/new?template=wrong-result.yml |
| Sibling skill `utm-tracking-generator` (marketing-skills, another owner) | https://github.com/irinabuht12-oss/ryze-claude-marketing-skills |
| Sibling skill `ai-traffic-report` (ryze-marketing, another owner; needs the Ryze connector) | https://github.com/MartinezMichaelDev/ryze-marketing |

The sibling skills `conversion-tracking-fix`, `attribution-reconciler` and `conversion-value-mapper` live in this repository and are named without a link.
