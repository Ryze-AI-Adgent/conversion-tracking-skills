# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. The plugin stores the server address and comes without skills or executable code.

Ryze AI is an AI marketer that runs your SEO and paid ads from your connected accounts. Through the connector, ask about your Google Ads and Meta Ads data in plain language without opening dashboards or exporting files. Ryze supports 50+ integrations, and one connection covers up to 20 workspaces. For example, you can use one workspace per client. Your tools depend on the platforms connected to the workspaces you select.


## Install

Inside Claude Code, after adding this repository's marketplace:

```
/plugin install ryze-connector@conversion-tracking-skills
```

Claude.ai and Claude Desktop use a custom connector instead (Customize > Connectors > Add custom connector, same URL); the steps are in the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=connector_readme_claude). For your own agent or scripts, create an API key in Ryze (Workspace Settings > Profile > API keys) and send it as `Authorization: Bearer rk_live_...`.

Start a new chat after connecting. If you connect another platform in Ryze later, remove the connector, add it again and start a new chat, so the new tools show up.

## Permissions

Read-only Ryze tools retrieve account data. Write and delete tools can change live campaigns. The conversion tracking skills use only read tools, even with Ryze connected. You apply any fixes yourself. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=connector_readme_permissions)). Disconnecting removes access to every workspace at once.

To remove the plugin: `/plugin uninstall ryze-connector@conversion-tracking-skills`.
