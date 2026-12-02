# Watchlists

Group the symbols you follow into watchlists, see live prices, news, and upcoming earnings for them, and set price alerts.

## Overview

Navigate to **Investing** > **Watchlists** (Pro) in the sidebar, or go to `/markets`.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

The Watchlists page has two tabs:

- **Watchlists**: create and manage your watchlists
- **Price Alerts**: view and manage your price alerts and the webhook destinations that receive triggered alerts

![A watchlist with live prices, daily change, and per-symbol actions](../assets/images/screenshots/watchlists.png)

For stock research, holdings, and the 8 Pillars scanner, see [Investments](investments.md).

## Creating a Watchlist

1. Open **Investing** > **Watchlists**.
2. Click **Create Watchlist**.
3. Enter a **Name** and, optionally, a **Description (optional)**.
4. Check **Set as default watchlist** if you want it listed first.
5. Click **Create**.

On tradetally.io you can have up to 20 watchlists, each holding up to 100 symbols. Self-hosted instances have no limit.

## Managing Watchlists

Under **Your Watchlists**, each card shows the watchlist name and description, the number of symbols, and the number of price alerts for its symbols. The default watchlist has a **Default** badge.

- Click a card to open the watchlist.
- Click **Edit** to change the name, description, or default setting, then click **Update**.
- Click **Delete** to remove the watchlist. The default watchlist can't be deleted.

## Adding Symbols

1. Open a watchlist.
2. Click **Add Symbol** in the top right.
3. Enter the **Symbol** (for example AAPL, TSLA, or SPY).
4. Optionally add **Notes (optional)**, for example "Watching for a breakout above 150".
5. Click **Add Symbol**.

## Watchlist Detail

An open watchlist (`/watchlists/<id>`) shows a table of its symbols:

| Column | Description |
|---|---|
| **Symbol** | Ticker and any notes you added |
| **Current Price** | Latest quote |
| **Change** | Dollar change from the previous close |
| **% Change** | Percentage change from the previous close |
| **Added** | When the symbol was added |
| **Actions** | **Alert**, **Edit**, and **Remove** |

For each symbol you can:

- **Alert**: open the Price Alerts page with a new alert for the symbol already started
- **Edit**: change the notes, then click **Update Notes**
- **Remove**: take the symbol off the watchlist

### Recent News

When the watchlist has symbols, **Recent News** lists articles about them with the related symbol, headline (linked to the source), summary, date, and source. Choose **Last 3 days**, **Last 7 days**, **Last 14 days**, or **Last 30 days**, and click **Refresh** to reload.

### Upcoming Earnings

**Upcoming Earnings** shows report dates for your symbols in the **Next 14 days**, **Next 30 days**, or **Next 60 days**, and whether each company reports **Before Market Open** or **After Market Close**.

### 8 Pillars Analysis

The **8 Pillars Analysis** section shows how many of the eight pillars each symbol passes, with a pass or fail marker per pillar. If nothing has been analyzed yet, click **Analyze All Symbols**. Click **Refresh** to re-run it, or **View Details** to open a symbol's full analysis. Results for watchlist symbols are also refreshed in the background once a day.

See [The 8 Pillars](investments.md#the-8-pillars) for what each pillar checks.

## Price Alerts

Price alerts notify you when a symbol reaches a price or moves by a percentage. Create them from a watchlist with **Alert**, or from the **Price Alerts** tab with **Create Alert**.

1. Enter the **Symbol** (filled in when you start from a watchlist).
2. Choose the **Alert Type**: **Price Above**, **Price Below**, or **% Change**.
3. Enter the **Target Price ($)** or **Change Percentage (%)**.
4. Choose your **Notification Methods**.
5. Click **Create**.

The **Price Alerts** tab lists your alerts with their type, target, current price, status, and notification methods. Filter by symbol, or switch between **Active Only** and **All Alerts**. From here you can edit, test, or delete alerts, and click **Webhook Destinations** to send triggered alerts to Slack, Discord, or a custom webhook.

See [Alerts and Notifications](alerts-notifications.md) for the full price alert reference.

## Web Mentions

**Web Mentions** (Pro) watches curated financial news feeds and notifies you when the symbols or terms you care about are mentioned.

Click **Web Mentions** at the top of a watchlist to start a rule for that watchlist's symbols. The same button on a holding's detail page in [Investments](investments.md) starts a rule for that symbol. Both open the Web Mentions page (`/web-mentions`) with the rule name and scope filled in.

In the **Rule Builder** you set:

| Field | Description |
|---|---|
| **Rule name** | A name for the rule |
| Symbols | Pick current holdings, use **Monitor Custom** to enter your own symbols, or keep the watchlist scope you started from |
| **Trusted sources** | Which curated feeds the rule checks |
| **Terms** | Optional words or phrases to match, such as product or company names |
| **Article threshold** | How many matching articles trigger an alert |
| **Term matches required** | How many of your terms an article must contain |
| **Window hours** | The period the article threshold is counted over (default 24) |
| **Cooldown hours** | The minimum time between alerts for the rule (default 12) |

Click **Save Rule**. Your rules appear under **Active Rules**, where you can **Enable** or **Disable**, **Edit**, or **Delete** each one. Matching articles are listed under **Recent Mentions**.

Matches are delivered as notifications in the **Web Mention Alerts** category. See [Alerts and Notifications](alerts-notifications.md).

!!! note "Self-hosted"
    Web mention feeds are checked by a background scheduler controlled by `ENABLE_WEB_MENTION_SCHEDULER` (on by default). It does not run when `DISABLE_BACKGROUND_JOBS=true`.

## Data Sources

Quotes, news, and earnings dates come from the server's market data provider (Finnhub by default, or Financial Modeling Prep when configured). Crypto prices come from CoinGecko. See [Investments](investments.md#self-hosting-notes) for configuration.

## Related

- [Investments](investments.md)
- [Alerts and Notifications](alerts-notifications.md)
