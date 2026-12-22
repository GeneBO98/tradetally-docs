# Settings

Configure how TradeTally calculates and displays your data, which AI provider it uses, how imports are grouped, and how to back up your data.

## Overview

Open **Settings** from the link near the bottom of the sidebar (`/settings`). The page is titled **App Settings** and has four tabs:

| Tab | What it covers |
|-----|----------------|
| **General** | Analytics preferences, default stops and targets, display currency, privacy, broker sync and API docs links, version info |
| **AI & Integrations** | Analysis instructions, your AI provider, and an optional separate AI provider for CUSIP resolution |
| **Trading** | Trading accounts, trade allocations, quality grading weights, import grouping, fee profiles, and trade enrichment |
| **Data Management** | Export all data, export trades to CSV, and import a TradeTally export |

Administrators also see a **System Logs** tab and extra admin-only cards. Those are covered in [Administration](../deployment/admin.md).

Some account-level options live on the [Profile](profile.md) page instead of Settings:

- **Timezone** and **time format**: Profile > Profile tab
- **Notification preferences** and price alert webhook destinations: Profile > Notifications tab
- **API keys**, two-factor authentication, and passkeys: Profile > Security tab. Changing or resetting your password automatically revokes all other active sessions, refresh tokens, OAuth tokens, and API keys while keeping your current session signed in.
- **What the AI should know about you** (About my trading and memory notes): Profile > Trading Profile tab

For developer webhooks, see [API Keys and Webhooks](api-webhooks.md#webhooks).

![Settings page, General tab](../assets/images/screenshots/settings.png)

## General Tab

### Analytics Preferences

These options change how statistics are calculated and how new trades are filled in. Click **Save Analytics Settings** at the bottom of the card to apply them.

| Setting | What it does |
|---------|--------------|
| **Statistics Calculation Method** | **Average (Mean)** or **Median** for figures like Average P&L, Average Win, and Average Loss. Medians are less affected by outliers. Labels across the app update to match. |
| **Win Rate by Whole Trade** | Groups multi-leg option positions (spreads, iron condors, straddles, and so on) into a single trade for win rate and trade counts. Legs are grouped when they share the account, underlying, expiration, and trade date, with fills within 5 minutes of each other. Common strategies are detected and shown as a badge in the trade list. Total P&L is unchanged. |
| **Weekly Edge Report** **(Pro)** | Emails you a weekly coaching digest every Monday: your numbers against last week, your best edge, your biggest leak, and one action item. The narrative is written by your AI provider when one is configured. See [Edge Report](edge-report.md). |
| **Breakeven Tolerance** | Counts trades near zero as breakeven instead of wins or losses. See [Breakeven Tolerance](#breakeven-tolerance) below. |
| **Display Currency** | Converts trade amounts to the currency you choose when an exchange rate is available. |
| **Default Trade Chart Resolution** | The candle interval used the first time you open a trade chart: 1 minute, 5 minutes, 15 minutes, 1 hour, or 1 day. A resolution you already picked for a specific trade takes precedence. |
| **Auto-Close Expired Options** | Automatically closes option positions that expired out of the money at $0 (long: -100%, short: +100%) once the underlying's split history is complete. Contracts that expired in the money are left open for your review. The check runs hourly. |
| **Default Stop Loss Type** | How a stop loss is filled in on trades that don't have one. See [Default Stop Loss](#default-stop-loss). |
| **Default Take Profit Type** | How a take profit is filled in on trades that don't have one. See [Default Take Profit](#default-take-profit). |

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Administrators see a **Manual exchange rates** section under Display Currency. Those rates apply to everyone on the server; see [Administration](../deployment/admin.md).

#### Breakeven Tolerance

Choose the unit with the **Ticks** or **Dollars** buttons, then enter the amount. Commissions and fees are ignored in both modes, and 0 counts only exact breakeven trades.

- **Dollars**: trades whose gross P&L is within plus or minus this amount are breakeven. Applies to stocks, options, futures, and combined multi-leg positions.
- **Ticks** (**Default Tick Amount**): trades whose gross P&L is within this many ticks of zero are breakeven. Applies to instruments with a tick size and point value, such as futures.

In Ticks mode you can add **Per-Instrument Overrides** by underlying symbol, for example 2 ticks on ES but 5 on NQ. Click **Add Instrument**, enter the symbol and tick count, and click **Remove** to delete a row. Instruments not listed use the default.

#### Default Stop Loss

Pick a **Default Stop Loss Type**:

| Type | Field | How the stop is calculated |
|------|-------|----------------------------|
| **Percentage** | Default Stop Loss Percentage | A fixed percentage below entry for longs, above entry for shorts. Example: 2% on a $100 long entry gives a $98 stop. |
| **Dollar amount** | Default Stop Loss (Dollars per Trade) | A fixed dollar risk for the whole position. For a long, stop = entry - (dollars / quantity); for a short, stop = entry + (dollars / quantity). Example: $100 on 50 shares is $2 per share, so a $100 long entry gets a $98 stop. |
| **Points** | Default Stop Loss (Points) | A fixed price distance from entry, regardless of quantity. Example: a 1.5-point stop on a long entry at 6000 is 5998.5. |
| **Low of Day (LoD)** | None | The low of the entry day for longs and the high of the entry day for shorts, for swing-style setups. |

With **Points**, you can also set **Per-instrument defaults**. Use futures roots such as ES, MES, NQ, or MNQ; a contract such as ESZ6 uses the ES value. Click **Add instrument**, enter the **Instrument** and **Points**, and click **Remove** to delete a row. Per-instrument values override the default points value.

Leave the value empty to have no default stop. Defaults apply to new and imported trades that don't have a stop loss. When you save a Percentage or Dollar amount default, trades that have no stop yet, or whose stop still matches your previous default, are updated too. Trades whose stop you changed yourself are left alone.

#### Default Take Profit

Pick a **Default Take Profit Type**:

| Type | Field | How the target is calculated |
|------|-------|------------------------------|
| **Percentage** | Default Take Profit Percentage | A fixed percentage above entry for longs, below entry for shorts. Example: 6% on a $100 long entry gives a $106 target. |
| **Risk / reward multiple** | Default Risk / Reward Multiple | A multiple of the trade's risk to its stop loss. A valid stop loss is required; a stop you set yourself takes precedence over the default stop. Example: $250 risk at 2R gives a $500 gross profit target. |
| **Dollar amount** | Default Take Profit (Dollars per Trade) | A fixed gross profit target for the whole position, using quantity and the stock, option, or futures multiplier. Example: $500 on 50 shares is a $10 move from entry. |

When you save a take profit default, it is also filled in on existing trades that have no target. Targets you already set are never overwritten.

### Privacy Settings

| Setting | What it does |
|---------|--------------|
| **Public Profile** | Lets others view your public trades. When on, trades you mark public are visible to all users, along with your username and avatar. Off by default. |

Click **Save Privacy Settings** to apply. See [Public Profile](profile.md#public-profile).

### Broker Sync

A shortcut card. Click **Manage Broker Sync** to open **Import > Broker Sync**, where you connect brokers and set up automatic syncing. See [Broker Sync](broker-sync.md).

### API Documentation

Click **Open API Docs** to open the interactive API reference (`/api-docs`) in a new tab. On production servers it is only served when the administrator has enabled it, and only to administrators. See [API Keys and Webhooks](api-webhooks.md#api-documentation).

### About TradeTally

Shows your **Current Version** and the **Latest Version** available. If an update is available, a **View Release Notes** link opens the release page. Click **Check for Updates** to check again; the time of the last check is shown below the button.

## AI & Integrations Tab

### Analysis Instructions

Personalize trade reviews and performance analysis. In **Your instructions**, describe things like your chart colors, your trading rules, or what you want the AI to focus on (up to 6,000 characters). The instructions apply to new analyses and their follow-up conversations.

Click **Save instructions** to save, or **Clear instructions** to remove them.

For facts about you and your trading that every AI feature should use, fill in **What the AI should know about you** on [Profile > Trading Profile](profile.md#what-the-ai-should-know-about-you).

### AI Provider Settings

Each user can choose their own AI provider. It is used for analytics recommendations, AI analysis (including screenshot trade analysis with cloud, self-hosted, and custom OpenAI-compatible vision providers), AI chat, and CUSIP lookups.

1. Choose an **AI Provider**: Google Gemini, Anthropic Claude, OpenAI, DeepSeek, Kimi, Ollama, LM Studio, Perplexity AI, Custom (OpenAI-compatible), or Local (Legacy).
2. Optionally enter a **Model**. For **Custom**, the model is required and must be the exact identifier the endpoint expects.
3. For Ollama, LM Studio, Custom, and Local, enter the **API URL** of the server.
4. Enter an **API Key** if the provider needs one. A saved key is never shown again; enter a new one to replace it.
5. Click **Save AI Settings**.

If you leave these settings empty, the defaults configured by your administrator are used.

!!! warning "Custom endpoints"
    With **Custom**, your prompts and relevant trading data are sent to the endpoint you enter. Use a service you trust.

Administrators and owners can also pick the OpenAI Codex CLI and Claude CLI providers, which run on the TradeTally server itself, and can set defaults for all users. See [Administration](../deployment/admin.md). For provider API keys and server-side setup, see [API Configuration](../getting-started/api-keys.md).

### CUSIP Resolution AI Provider

Optionally use a different AI provider just for resolving CUSIP codes to ticker symbols. **Use main AI provider for CUSIP resolution** is checked by default. Uncheck it to choose a separate **CUSIP AI Provider**, model, API URL, and API key, then save.

## Trading Tab

### Trading Accounts

Click **Manage Accounts** to open **Accounts > Trading Accounts**, where you manage the brokerage accounts trades are associated with. See [Accounts](accounts.md).

### Optional Accounting Tools

Expand **Optional accounting tools** to turn on **Trade allocations**. Allocations divide a trade proportionally across private accounting groups. They do not change brokerage records, legal ownership, tax lots, or your tags.

When the feature is on, create **Allocation groups** (a name and a color, then **Add group**). You need at least two groups before you can allocate a trade. Each group shows how many trades it is used on, and you can **Archive** groups you no longer need. Click **View allocation report** to see results by group.

### Quality Grading Weights

Control how much each metric contributes to a trade's setup quality score. Stocks and options are graded on different metrics, so pick **Stocks** or **Options** to edit each profile. Futures are not graded.

- Move each slider to set the metric's weight. The **Total Weight** must be exactly 100%.
- **Minimum Data Coverage** sets how much weighted metric data must be available before a score is given. Lower values allow scores from less market data. Missing metrics are excluded from a trade's score and the remaining weights are rescaled.
- Click **Reset to Defaults** to restore the default weights.
- Click **Update Stock Settings** or **Update Option Settings** to save. Saving re-grades every trade that already has a quality breakdown.

### Trade Import Settings

| Setting | What it does |
|---------|--------------|
| **Enable Trade Grouping** | Groups executions that fall within the time gap into a single trade when importing broker CSV files. Useful when you scale in or out. |
| **Time Gap for Grouping (minutes)** | The longest gap between executions that are still grouped into one trade. Default: 60 minutes. |

Click **Update Import Settings** to save. See [Importing Trades](../usage/importing-trades.md).

### Named Fee Profiles

Save each commission schedule once, then assign it to every account that uses it. A profile holds one or more rate rows (broker, instrument, commission per contract or per side, and exchange, NFA, clearing, and platform fees per contract). Imports use the profile assigned to the account before any older broker-level defaults.

### Trade Enrichment

Runs in the background on your existing trades and may take a few minutes.

- **Enrich Trades**: adds news events and sentiment, and quality grading based on stock metrics (float, volume, price range, gap, sentiment).
- **Recalculate Setup Quality**: re-runs setup quality for existing trades with the current calculation model and stores any partial metric breakdowns.

## Data Management Tab

| Action | What it does |
|--------|--------------|
| **Export All Data** | Downloads a JSON backup of your TradeTally data, including trades, journal entries, playbook entries, settings, tags, equity history, and your trading profile. |
| **Export Trades CSV** | Downloads all your trades as a CSV with generic headers that Excel, Google Sheets, and other journals can read (negative numeric amounts stay numeric). |
| **Import Data** | Click **Choose File**, pick a TradeTally JSON export, then click **Import Data**. The data is merged with your existing data without duplicating trades. |

To import trades from a broker, use **Import > CSV Import** instead. See [Importing Trades](../usage/importing-trades.md).

!!! tip "Back up before big changes"
    Export your data before deleting your account or making large bulk edits. Server-wide backups for self-hosted instances are covered in [Backup & Restore](../deployment/backup.md).
