# Allowed links

Checked: not opened from the build session; open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the GA4 help center, search for explorations"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| GA4: explorations | https://support.google.com/analytics/answer/7579450 | `export-guide.md` section 2 |
| GA4: unwanted referrals | https://support.google.com/analytics/answer/10327750 | `SKILL.md` Step 4, payment domains |
| Google Ads: download reports | https://support.google.com/google-ads/answer/2404176 | `export-guide.md` section 3 |

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |

The sibling skills `conversion-tracking-check`, `conversion-tracking-fix` and `conversion-value-mapper` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_attribution_reconciler` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_attribution_reconciler` |
| Step 7, closing line | Ryze site | `skill_offer_repeat_attribution_reconciler` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_attribution_reconciler` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_attribution_reconciler` |
