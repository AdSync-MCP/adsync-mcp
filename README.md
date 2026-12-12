# AdSync MCP

Connect Meta Ads and Google Ads to Claude, ChatGPT, Claude Code, Grok Build (formerly Cursor), Grok Bot and Codex. Scoped access, paused by default, every call logged.

AdSync MCP is the hosted [Model Context Protocol](https://modelcontextprotocol.io) server behind [AdSync](https://getadsync.com). You connect your ad platforms once with OAuth in the AdSync dashboard, then add one connector URL to your AI assistant. The assistant can report, audit and make changes within the access you choose.

This repository holds setup instructions, client configs, the MCP Registry manifest and ready-to-use prompts. The server is hosted by AdSync; there is nothing to install or run.

**Pricing:** Free (2 ad accounts, 50 tool calls a week), Pro US$20/month (6 ad accounts, unlimited calls, 14-day trial), Team US$99/month (25 shared ad accounts, up to 5 people). See [Plans](#plans).

```
https://mcp.getadsync.com/
```

## What it covers

| Platform | Status | Tools |
| --- | --- | --- |
| Meta Ads | Live | 150+: campaigns, ad sets, ads, creatives, image and video upload, audiences, insights, lead forms, catalogs, Page and Instagram posts |
| Google Ads | Live | 70+: campaigns, ad groups, ads, keywords, negatives, bids, Performance Max, assets, Keyword Planner, reports, GAQL |
| Google Analytics 4 | Live, free | Reports, pivots, realtime |
| Google Search Console | Live, free | Queries, pages, URL inspection, sitemaps |
| Google Drive | Live, free | Upload creatives from files you pick |
| Microsoft Advertising, Reddit Ads, TikTok Ads, LinkedIn Ads, ChatGPT Ads | Coming soon | |

## Quick start

1. Sign in at [getadsync.com](https://getadsync.com/login). The free plan includes 2 ad accounts and 50 tool calls a week.
2. Connect Meta Ads or Google Ads, and turn on the ad accounts your assistant may use.
3. Add the connector to your assistant (below). An AdSync window opens: choose **Full access** or **Read-only**, then **Allow**.
4. Ask: "Compare last week with the week before, by campaign."

## Add it to your assistant

### Claude (claude.ai and desktop)

Settings, then Connectors, then **Add custom connector**. Name it `AdSync`, paste the URL, leave the OAuth fields blank, then click Connect.

```
https://mcp.getadsync.com/
```

### Claude Code

```bash
claude mcp add --transport http adsync https://mcp.getadsync.com/
```

Then run `/mcp` inside Claude Code, pick `adsync` and choose Authenticate.

### ChatGPT

Settings, then Apps, then Advanced settings, and turn on Developer mode. Create an app with this URL and choose OAuth:

```
https://mcp.getadsync.com/mcp/compact
```

ChatGPT, Grok Build and Codex load every tool up front, so they use the compact link, which finds the right tool when you ask.

### Grok Build (formerly Cursor)

Merge [`clients/cursor-mcp.json`](clients/cursor-mcp.json) into `~/.cursor/mcp.json` (Grok Build kept Cursor's folder name). Then open **Customize** in the sidebar, find `adsync` and sign in.

### Grok Bot

Open [Plugins in the Grok dashboard](https://grok.com/dashboard/plugins) and pick **Team** or **Personal**. Click **Create**, then **Custom MCP**. Name it `AdSync`, keep Transport on HTTP, paste the URL, leave the headers and OAuth fields blank, then click **Add server**. Sign in when Grok asks.

```
https://mcp.getadsync.com/
```

### Codex

```bash
codex mcp add adsync --url https://mcp.getadsync.com/mcp/compact
codex mcp login adsync
```

### VS Code

Merge [`clients/vscode-mcp.json`](clients/vscode-mcp.json) into `.vscode/mcp.json`, then start the server and sign in when prompted.

### Command line

```bash
uv tool install adsync-cli    # or: pipx install adsync-cli
adsync login
adsync meta list_ad_accounts
```

### Scripts and other MCP clients

Create a token in AdSync under Settings, then Access tokens, and send it as a header:

```
Authorization: Bearer ads_YOUR_TOKEN
```

Never commit a token. Revoke it in Settings and the next call fails.

## Access and safety

- **Read-only or full access.** Read-only tokens can report on everything and change nothing.
- **Only the accounts you turn on.** Turn an account off and every token loses it.
- **Paused by default.** New campaigns, ad sets and ads start paused.
- **Budget cap.** A budget change of more than 50% in one call is refused.
- **Ownership checks.** Every object must belong to an account you enabled.
- **Activity log.** Every call is recorded with its result, and writes keep before and after values.
- **Scoped tokens.** Pro limits a token to chosen tools; Team also to chosen ad accounts.

## Prompts

Ready-to-use prompts in [`prompts/`](prompts):

- [Weekly campaign audit](prompts/weekly-audit.md)
- [Google Ads search terms cleanup](prompts/search-terms-cleanup.md)
- [Meta creative fatigue check](prompts/creative-fatigue.md)
- [Budget pacing and rebalancing](prompts/budget-pacing.md)

## Plans

| | Free | Pro | Team |
| --- | --- | --- | --- |
| Price | US$0 | US$20/month | US$99/month |
| People | 1 | 1 | Up to 5 |
| Ad accounts | 2 | 6 | 25, shared |
| Tool calls | 50 a week | Unlimited | Unlimited |

GA4, Search Console and Drive never use an ad account slot. Current details: [getadsync.com/pricing](https://getadsync.com/pricing).

## Links

- Website: [getadsync.com](https://getadsync.com)
- Guides: [getadsync.com/guides](https://getadsync.com/guides)
- Security: [getadsync.com/security](https://getadsync.com/security)
- Support: [support@getadsync.com](mailto:support@getadsync.com)

AdSync is made by Adgo Interactive and is not affiliated with Meta, Google or any other platform named here. Product names belong to their owners.

## License

The docs, configs and prompts in this repository are MIT licensed. The AdSync service is proprietary and governed by the [AdSync terms](https://getadsync.com/terms).
