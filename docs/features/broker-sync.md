# Broker Sync

Automatically import trades from your brokerage accounts via API instead of manual CSV uploads.

## Overview

Broker Sync connects directly to your brokerage account and pulls in trade data automatically. This eliminates repetitive CSV exports and keeps your TradeTally dashboard current with minimal manual work.

Currently supported brokers:

- **Interactive Brokers (IBKR)** -- via Flex Query API
- **Charles Schwab** -- via OAuth API
- **Trading 212** -- via API key and historical orders API
- **TradeStation** -- via OAuth API
- **Alpaca** -- via OAuth API for live and paper accounts
- **Webull** -- via OAuth (Webull Connect API)

Open **Import** > **Broker Sync** in the sidebar to manage your connections. The page is also linked from **Settings** > **Broker Sync**.

## Prerequisites

Before setting up any broker connection, configure this environment variable on your server:

| Variable | Purpose | How to generate |
|----------|---------|-----------------|
| `BROKER_ENCRYPTION_KEY` | Encrypts stored broker credentials and OAuth tokens at rest | `openssl rand -hex 32` |

!!! warning
    Without `BROKER_ENCRYPTION_KEY`, broker sync will not function.

OAuth brokers (Schwab, TradeStation, Alpaca, Webull) also need:

- `FRONTEND_URL` set to your public TradeTally URL. After the broker approves access, TradeTally redirects you to `FRONTEND_URL/settings/broker-sync`.
- A redirect URI registered with the broker that exactly matches the matching `*_REDIRECT_URI` variable. Every OAuth callback has the form `https://yourdomain.com/api/broker-sync/connections/<broker>/callback`.

If a broker's client ID, client secret, or redirect URI is missing, clicking its card shows "*Broker* integration is not configured on this server".

## Interactive Brokers (IBKR)

### Setting Up a Flex Query

1. Log in to the [IBKR Client Portal](https://www.interactivebrokers.com/sso/Login).
2. Navigate to **Performance & Reports** > **Flex Queries** (labeled **Reporting** in some accounts).
3. Under **Activity Flex Query**, click **+** to create a new query.
4. Name the query, set its period to **Last N Calendar Days: 365**, select the **Trades** and **Open Positions** sections, and choose **CSV** or **XML** format.
5. In the Trades section options, make sure **Executions** is selected. Order-only or summary data cannot be imported.
6. For multi-leg options, include the **BrokerageOrderID** field in the Trades section so TradeTally can group legs from the same order.
7. Save the query and copy the **Query ID** shown next to it.
8. Open **Flex Web Service Configuration** (gear icon), enable **Flex Web Service Status**, and save.
9. Set **Should Expire After** to **1 Year**. IBKR tokens expire after 6 hours by default, which breaks sync the same day.
10. Generate or copy your **Current Token**.

!!! note
    IBKR updates Activity Flex data once daily after the close of business, so new trades appear on the first sync after the following business day. For advisor or linked accounts, the token is only available from the master account.

See IBKR's [Flex Web Service documentation](https://www.interactivebrokers.com/campus/ibkr-api-page/flex-web-service/) for details.

### Connecting IBKR to TradeTally

1. Open **Broker Sync**.
2. Click the **Interactive Brokers** card.
3. Enter:
    - an optional account label
    - your Flex Token
    - your Flex Query ID
    - optional auto-sync settings (daily sync time)
    - the **Sync Trades From** range
4. Click **Connect**.

TradeTally validates the token and query with IBKR before saving the connection.

### Multiple IBKR Accounts

You can connect more than one IBKR account. Each connection keeps its own token, query ID, and sync schedule.

### IBKR Sync Behavior

- **Date ranges** -- IBKR allows at most 365 days per Flex request, so TradeTally requests history in 365-day windows. **All Time** imports up to the latest 10 years. Scheduled syncs re-request the last 7 days before the previous sync to catch late corrections.
- **Reporting lag** -- because Activity Flex reports are finalized once daily, the sync window ends on the previous day in your timezone.
- **Timezone** -- IBKR Flex timestamps have no offset. TradeTally interprets them in the timezone set in your profile, matching how IBKR CSV imports are handled.
- **Report retrieval** -- TradeTally downloads each report from the statement URL IBKR returns, polls no faster than IBKR's rate limit (10 requests per minute per token), and waits up to 12 minutes for slow reports.
- **Option legs** -- multi-leg option executions that share a brokerage order ID are grouped together.
- **Open Positions** -- when a stock position has no execution history in the report (for example, transferred-in shares), TradeTally creates an open position from IBKR's Open Positions data using IBKR's cost basis. If the Open Positions quantity does not match the quantity rebuilt from executions, no adjustment is made and a warning is recorded in Sync History.
- **Transient failures** -- if a scheduled sync fails for a temporary reason (IBKR still generating the statement, server busy, rate limit, network error), TradeTally retries it in about 30 minutes.

### Deleted IBKR Trades Stay Deleted

When you delete a trade that came from IBKR sync (individually, in bulk, or with **Delete All Trades** on the connection), TradeTally remembers it and skips it on future syncs. These trades are listed in **Trades excluded from IBKR sync** on the Broker Sync page. Click **Allow future import** to let the next sync import a trade again. Sync History shows how many trades were skipped this way ("excluded by you").

## Charles Schwab

### Required Environment Variables

| Variable | Purpose |
|----------|---------|
| `SCHWAB_CLIENT_ID` | Your Schwab API application client ID |
| `SCHWAB_CLIENT_SECRET` | Your Schwab API application client secret |
| `SCHWAB_REDIRECT_URI` | OAuth callback URL: `https://yourdomain.com/api/broker-sync/connections/schwab/callback` |

Register your application at [developer.schwab.com](https://developer.schwab.com). Schwab app approval can take a few days.

!!! note
    Schwab requires HTTPS for production callback URLs.

### Connecting Schwab

1. Open **Broker Sync**.
2. Click the **Charles Schwab** card.
3. Approve the OAuth request at Schwab.
4. Return to TradeTally and confirm the success message.

Only one Schwab connection is allowed per TradeTally account. New Schwab connections start with auto-sync turned off; enable it in the connection's **Settings**.

### Choosing Which Schwab Accounts to Sync

If your Schwab login has several accounts, open the connection menu and choose **Settings**. Under **Accounts included in sync**, clear the checkbox for any account you want to skip. Excluded accounts are skipped before trade history is downloaded. Click **Refresh** to reload the account list from Schwab.

Changing this setting does not delete trades already imported from an excluded account.

Trades from different Schwab accounts are matched separately, so a buy in one account is never paired with a sell in another.

### Schwab Reauthorization

Schwab requires you to sign in again every 7 days. TradeTally warns you before the authorization lapses:

- **24 hours before expiry** -- an in-app notification and a banner ("Schwab authorization expires soon") appear with a **Reauthorize Schwab** button. An email is also sent if you have email notifications enabled and the server has SMTP configured.
- **After expiry** -- the connection is marked expired, a "Broker reconnect required" banner appears, and you receive a notification (and email, if enabled). New trades will not sync until you reconnect. Existing trades and sync settings are not affected.

Reconnect from the banner, the connection's **Reconnect** button, or **Reconnect Schwab** in the connection menu.

### Schwab Limitations

!!! warning "Former TD Ameritrade Users"
    The Schwab API only returns trades made natively on Schwab. Historical TD Ameritrade trades are not available through the Schwab API.

Recommended workflow:

1. Import a full Schwab CSV once for historical data.
2. Use Broker Sync for ongoing native Schwab trades.
3. Let duplicate detection skip already-imported rows.

## TradeStation

### Required Environment Variables

| Variable | Purpose |
|----------|---------|
| `TRADESTATION_CLIENT_ID` | Your TradeStation API key |
| `TRADESTATION_CLIENT_SECRET` | Your TradeStation API secret |
| `TRADESTATION_REDIRECT_URI` | OAuth callback URL: `https://yourdomain.com/api/broker-sync/connections/tradestation/callback` |

TradeStation access is requested with the `openid offline_access ReadAccount` scopes.

### Connecting TradeStation

1. Open **Broker Sync**.
2. Click the **TradeStation** card.
3. Approve the request at TradeStation and return to TradeTally.

One TradeStation connection is allowed per TradeTally account.

## Alpaca

### Required Environment Variables

| Variable | Purpose |
|----------|---------|
| `ALPACA_CLIENT_ID` | Your Alpaca OAuth app client ID |
| `ALPACA_CLIENT_SECRET` | Your Alpaca OAuth app client secret |
| `ALPACA_REDIRECT_URI` | OAuth callback URL: `https://yourdomain.com/api/broker-sync/connections/alpaca/callback` |

These OAuth credentials are separate from `ALPACA_API_KEY_ID` / `ALPACA_API_SECRET_KEY`, which are used for options market data, not broker sync.

### Connecting Alpaca

Click **Alpaca Live** or **Alpaca Paper** on the Broker Sync page and approve the request at Alpaca. You can connect one live and one paper account; they appear as separate connections.

## Webull

Webull sync uses the Webull Connect API. Connect API credentials are issued manually by Webull; request them from `connect.api@webull-us.com`.

### Required Environment Variables

| Variable | Purpose |
|----------|---------|
| `WEBULL_CLIENT_ID` | Client ID issued by Webull |
| `WEBULL_CLIENT_SECRET` | Client secret issued by Webull |
| `WEBULL_APP_KEY` | App key issued with your Connect application. Used to sign token and API requests |
| `WEBULL_APP_SECRET` | App secret issued with your Connect application. Used to sign token and API requests |
| `WEBULL_REDIRECT_URI` | OAuth callback URL: `https://yourdomain.com/api/broker-sync/connections/webull/callback` |
| `WEBULL_SCOPE` | Optional. Scope string issued with your credentials. Defaults to `user:trade:wr` |
| `WEBULL_ENVIRONMENT` | Optional. Set to `uat` to use Webull's UAT (test) environment during app approval. Leave unset for production |

### Connecting Webull

1. Open **Broker Sync**.
2. Click the **Webull** card.
3. Sign in at Webull and approve access.
4. Return to TradeTally and confirm the success message.

One Webull connection is allowed per TradeTally account. If your Webull login has several accounts, trades from each are imported and tagged with the last four digits of the account number so the global account filter can tell them apart.

### Webull Sync Behavior and Limitations

- Webull order history goes back at most 2 years. Earlier sync start dates are limited to the last 2 years.
- Only filled and partially filled orders are imported. Stocks and options are supported; futures and event contracts are skipped.
- Webull order history does not include commissions or fees, so synced Webull trades have commission and fees set to 0. Edit the trades if you need to record costs.
- Webull limits order-history requests to 2 every 2 seconds, so large first-time syncs take longer.
- Webull access tokens last 30 minutes and are refreshed automatically. If the refresh token expires, the connection is marked expired and must be reconnected.

## Trading 212

Trading 212 connects with an API key pair generated in your Trading 212 account. No Trading 212 application credentials are required in the TradeTally server environment; only the shared `BROKER_ENCRYPTION_KEY` is needed to encrypt each user's key and secret.

### Connecting Trading 212

1. Open Trading 212 and go to your account settings.
2. Create an API key pair with read access to account data and historical orders.
3. In TradeTally, open **Broker Sync**.
4. Click the **Trading 212** card.
5. Choose **Live account** or **Demo account** to match the API key.
6. Enter the API key, API secret, optional account label, sync range, and schedule.
7. Click **Connect**.

You can connect one live account and one demo account. TradeTally validates the credentials against the selected environment before saving them.

### Trading 212 Sync Behavior

TradeTally retrieves filled historical orders, follows Trading 212's cursor pagination, and matches buy and sell fills into completed or open positions. Fractional quantities are supported. Connection-specific account identifiers are attached to imported trades so the global account filter can distinguish accounts.

### Trading 212 Limitations

!!! warning
    The Trading 212 Public API is currently in beta and is available only for Invest and Stocks ISA accounts. CFD accounts cannot be synced.

- The historical-orders endpoint is rate limited. Large first-time imports can take several minutes; selecting a shorter initial sync range reduces the number of requests.
- API keys are environment-specific. A live key cannot connect to the demo environment, or vice versa.
- Trading 212 does not currently expose multi-currency accounts fully through the API; account and result values are reported in the primary account currency.
- TradeTally imports actual trade fills and ignores corporate-action history items such as stock splits and distributions.

See the [Trading 212 Public API documentation](https://docs.trading212.com/api) for current availability and API-key instructions.

## Sync Features

### Manual Sync

Use **Sync Now** on any connected broker card to trigger an immediate sync. Results appear in **Sync History**.

### Connection Menu

Each connected broker card has a menu with:

| Action | Description |
|--------|-------------|
| Settings | Edit the account label, auto-sync, frequency, sync time, and sync range (and Schwab account selection) |
| Test Connection | Check that the stored credentials still work |
| Delete All Trades | Permanently delete every trade imported through this connection. CSV imports and manual trades are not affected |
| Disconnect | Remove the connection. Imported trades are kept |

When a TradeStation, Alpaca, or Webull connection expires, disconnect it and connect again from its card. Duplicate detection prevents trades from being imported twice.

### Auto-Sync Scheduling

Available frequencies:

| Frequency | Description |
|-----------|-------------|
| Manual only | Manual only |
| Every hour | Every hour |
| Every 4 hours | Six times per day |
| Every 6 hours | Four times per day |
| Every 12 hours | Twice per day |
| Daily | Once per day at your chosen time |

Daily sync times are interpreted in the timezone set in your [profile](profile.md). The server checks for due syncs every 15 minutes, so a sync can start up to 15 minutes after its scheduled time.

Self-hosted servers run the scheduler by default. Set `ENABLE_BROKER_SYNC_SCHEDULER=false` (or `DISABLE_BACKGROUND_JOBS=true`) to turn off automatic syncing; manual syncs still work.

### Sync Range

**Sync Trades From** limits imports to trades on or after a date. Presets are **All Time**, **This Year**, **Last 30 Days**, **Last 90 Days**, **Last 1 Year**, and **Custom**. **All Time** pulls the full history the broker makes available (up to 10 years for IBKR and 2 years for Webull).

### Sync History

Sync History lists each sync with its broker, type, status, imported count, duplicates, and date. Syncs that finish with warnings show an expandable **View N warnings** list. When a sync finds trades it cannot import without your input, a **Review** button opens them so you can decide how to save them.

## Troubleshooting

### IBKR Validation or Sync Fails

TradeTally translates IBKR error codes into specific messages. Common ones:

| IBKR message | What to do |
|--------------|------------|
| Flex Token has expired (1012) | Generate a new token, set **Should Expire After** to **1 Year**, and update the connection |
| Flex Token is invalid (1015) | Generate a new token in Flex Web Service Configuration |
| IP restriction (1013) | Add your server's IP address to the Flex Web Service settings |
| Query is invalid (1014) | Check the Query ID belongs to an Activity Flex Query |
| Legacy Flex Queries are no longer supported (1010) | Recreate the query as an Activity Flex Query |
| Rate limit reached (1018) | Wait a minute before trying again |
| Statement not available (1003) | The query may have no data for its period, or was just created. Run it manually in IBKR first |

Also confirm the query includes the **Trades** section with **Executions** selected. If the report contains no recognized Trades or Open Positions section, the sync fails with that message.

### Schwab OAuth Fails

- verify `SCHWAB_CLIENT_ID`, `SCHWAB_CLIENT_SECRET`, and `SCHWAB_REDIRECT_URI`
- verify the callback URL matches the Schwab developer app exactly
- try reconnecting after clearing cookies if you get an OAuth state error

### OAuth Broker Fails (TradeStation, Alpaca, Webull)

- verify the broker's client ID, client secret, and redirect URI variables are set, then restart the server
- verify the redirect URI registered with the broker matches the `*_REDIRECT_URI` value exactly
- verify `FRONTEND_URL` points at your TradeTally site so you return to the right page
- complete the broker sign-in within 10 minutes of clicking the card; older OAuth requests are rejected as invalid
- for Webull, confirm `WEBULL_ENVIRONMENT` matches the environment your credentials were issued for

### Trading 212 Validation Fails

- confirm the key and secret were copied from the same Trading 212 key pair
- confirm **Live account** or **Demo account** matches where the key was created
- confirm the API key has account and historical-order read access
- if Trading 212 reports a rate limit, wait for the reset window and test again

### Sync Imports Nothing

- check the duplicates count in Sync History
- for IBKR, check **Trades excluded from IBKR sync** for trades you deleted earlier
- for Schwab, check that the account is included in the connection's **Settings**
- verify the source account actually has trades in the requested period
