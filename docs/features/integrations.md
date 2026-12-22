# Integrations

Connect TradeTally to AI assistants, calendars, chat apps, trading automation, spreadsheets, and health wearables from one page.

## Overview

Open **Import** > **Integrations** in the sidebar to manage your integrations. Each integration appears as a collapsible card and is shown only when that integration is configured on the server.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

## Remote MCP Server (Pro)

TradeTally includes a read-only [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server at `POST /api/mcp` over Streamable HTTP. Connect it to Claude, ChatGPT, Cursor, or any other MCP client to query your journal in plain language (for example, "What was my win rate on gap-ups last month?" or "Show my five worst trades and my notes").

### Available Tools

All tools are read-only and return amounts in your display currency and dates in your profile timezone:

| Tool | Scope | What it returns |
|------|-------|-----------------|
| `get_trading_vocabulary` | `trades:read` | Your tags, strategies, setups, symbols, accounts, timezone, and display currency |
| `get_performance_summary` | `analytics:read` | Trade counts, win rate, net/gross P&L, costs, profit factor, drawdown, R, and top winning/losing symbols |
| `list_trades` | `trades:read` | Up to 50 trades (newest first or ranked by P&L) with IDs and filters |
| `get_trade` | `trades:read` | Full details for one trade: executions, stop/target, MAE/MFE, notes, playbook reviews, linked journal entries, and news |
| `get_journal_entries` | `trades:read` | Up to 20 diary or playbook entries filtered by date range, type, or search text |
| `get_behavioral_insights` | `analytics:read` | 90-day behavioral patterns (such as revenge trading), trade size and results after winning streaks over the last year (`size_after_wins`), current streak, and 180-day habits |
| `get_open_positions` | `trades:read` | Up to 50 open positions with cached quotes and unrealized P&L |
| `get_calendar_pnl` | `analytics:read` | Daily realized P&L, green/red day counts, and best/worst days |

### Connecting an MCP Client

TradeTally supports **OAuth 2.1** (PKCE S256, Client ID Metadata Documents, Dynamic Client Registration, and refresh token rotation) as well as personal [API keys](api-webhooks.md#api-keys):

- **Claude** (claude.ai, Desktop, mobile): Go to **Customize** > **Connectors** > **Add** > **Add custom connector**, enter your server URL (`https://<your-domain>/api/mcp`), and approve access in TradeTally. For Claude Code, run `claude mcp add --transport http tradetally https://<your-domain>/api/mcp` and sign in with `/mcp`.
- **ChatGPT** (web): Add a custom MCP server with OAuth authentication and your `/api/mcp` URL, then approve access on the first tool call.
- **Cursor and other clients**: Connect via OAuth or pass your API key in the `Authorization: Bearer tt_live_...` header.

!!! note "Self-hosted configuration"
    The MCP server is on by default (`MCP_SERVER_ENABLED=false` turns it off). Reverse proxies must forward `/api/`, `/oauth/token`, `/oauth/revoke`, and `/.well-known/` to the backend while letting the frontend serve `GET /oauth/authorize`.

## Calendar Feed (.ics)

Subscribe to your TradeTally schedule in Apple Calendar, Google Calendar, Outlook, or any app that supports `.ics` feeds.

A private, hashed feed URL can include:

- Closed trades
- Journal reminders
- Weekly review reminders
- Recurring **DCA reminders** configured on the [Investments](investments.md#dca-reminders) page
- Upcoming **earnings** for symbols you hold **(Pro)**

Anyone with the feed URL can read it, so treat it as secret. You can rotate or disable the URL from the Calendar Feed card at any time.

## Trade Intake Webhook (Pro)

The **Trade Intake Webhook** gives you a private URL (`POST /api/trade-intake/in/<token>`) that accepts JSON payloads directly from TradingView strategy alerts, NinjaTrader/MetaTrader scripts, Zapier, Make, n8n, or custom scripts—no cookies or API key headers required.

Create the URL on the **Integrations** page and copy it right away (it is shown once). You can send:

- **Executions (`"type": "execution"`)**: individual fills (`symbol`, `action`, `quantity`, `price`, `time`, optional `id`, `account`, `commission`, `fees`). TradeTally automatically groups fills into round-trip trades, handles scaling in/out, and splits reversals.
- **Whole trades (`"type": "trade"`)**: complete or open trades (`symbol`, `side`, `quantity`, `entryPrice`, `entryTime`, and optional `exitPrice`/`exitTime`).

Key details:

- Send a single JSON object, an array, or `{"items": [...]}` (up to 50 items and 64 KB per request; 60 requests/minute).
- Include a unique `id` per fill or trade for safe, idempotent retries.
- **Optional request signing**: create a signing secret to require HMAC-SHA256 verification (`X-TradeTally-Timestamp` and `X-TradeTally-Signature` headers). Leave signing off for TradingView alerts, which cannot send custom headers.
- The card displays the last 50 requests with status, item counts, and any validation errors.

## Telegram and Discord Bots

Link your Telegram or Discord account to query your journal and receive automated summaries in private chat.

### Commands

| Command | What it does |
|---------|--------------|
| `/pnl [today\|week\|month]` | P&L summary in your profile timezone and display currency |
| `/trades` | Last 5 closed trades |
| `/note <text>` | Appends a note (up to 2,000 characters) to today's journal entry |
| `/card` | Generates a share card for your latest closed trade today (on Discord, `/card share:True` posts it publicly in the channel) |
| `/help`, `/unlink` | Lists commands or disconnects your account |

### Automated Pushes

Configure per linked account on the **Integrations** page:

- **Daily recap**: sent once per trading day after your chosen time (default 16:15 in your timezone) on days with closed trades.
- **Trade-closed alerts (Pro)**: notifies you when trades close (batches of more than three from an import or broker sync are combined into one summary).

### Privacy and Linking

Click **Connect Telegram** or **Connect Discord** to generate a single-use 10-minute link code. Data commands work only in private chats on Telegram and return ephemeral (private) replies on Discord. Disconnect anytime from either the chat (`/unlink`) or the Integrations page.

## Data Export Syncs (Google Sheets and Notion)

Sync your trades automatically to **Google Sheets** or **Notion** from the **Export Sync** card on the Integrations page. Once connected, you can trigger syncs on demand or keep your external spreadsheet or database up to date with new trades.

## Health and Wearable Syncs (Oura and WHOOP)

Connect **Oura** or **WHOOP** from the **Wearables** card to import sleep and recovery metrics automatically into [Behavioral & Health Analytics](behavioral-analytics.md#health-analytics-pro), where they are correlated with your trading results.

## Zapier

TradeTally provides a Zapier integration built on the [REST API v1](api-webhooks.md#rest-api-v1) and webhooks:

- **Triggers**: react to trade and journal events in your Zaps
- **Actions**: **Create Trade** and **Find Trade**

Connect Zapier using a personal API key with `trades:read` and `trades:write` permissions.

## Related

- [API Keys and Webhooks](api-webhooks.md)
- [Broker Sync](broker-sync.md)
- [Calendar](calendar.md)
- [Behavioral & Health Analytics](behavioral-analytics.md)
