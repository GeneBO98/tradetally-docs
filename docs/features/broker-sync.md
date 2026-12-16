# Broker Sync

Import trades from your brokerage accounts automatically through each broker's API instead of uploading CSV files.

## Overview

Broker Sync **(Pro)** connects to your brokerage account and pulls in executions on demand or on a schedule. Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Supported brokers:

| Broker | Connection method | Notes |
|--------|-------------------|-------|
| Interactive Brokers (IBKR) | Flex Web Service token and Flex Query IDs | Multiple accounts. Optional same-day fills |
| Charles Schwab | OAuth | One connection per TradeTally account |
| Tradovate | OAuth | Futures and prop firm accounts. Multiple logins. Shown only when the server is configured for it |
| TradeStation | OAuth | One connection per TradeTally account |
| Alpaca | OAuth | One live and one paper connection |
| Webull | OAuth (Webull Connect API) | One connection per TradeTally account |
| Trading 212 | API key and secret | One live and one demo connection |
| OANDA | Personal access token (v20 API) | Practice or live accounts. Forex, metals and CFDs |
| ProjectX | API credentials | Futures and prop firm accounts |
| TradeLocker | API credentials | Forex, CFDs, and prop firm accounts |
| Coinbase | API key and secret | Crypto spot/exchange trades |
| Kraken | API key and secret | Crypto trades |
| Hyperliquid | Wallet / API credentials | Crypto perpetuals and spot trades |
| tastytrade | API credentials | Stocks, options, and futures |

Open **Import** > **Broker Sync** in the sidebar to manage your connections. **Settings** > **Broker Sync** also has a **Manage Broker Sync** link to the same page.

![Broker Sync page with connected brokers, the Add Broker Connection cards and Sync History](../assets/images/screenshots/broker-sync.png)

On a self-hosted server, the administrator must set up encryption and the OAuth broker credentials first. See [Self-Hosting Setup](#self-hosting-setup).

## Interactive Brokers (IBKR)

IBKR sync uses the Flex Web Service. You create an Activity Flex Query in IBKR, generate a token, and give both to TradeTally.

### Setting Up an Activity Flex Query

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
    IBKR finalizes Activity Flex data once a day after overnight processing, so trades normally appear on the first sync after the next business day. To see today's fills sooner, add a [Trade Confirmation query](#same-day-fills-trade-confirmation-query). For advisor or linked accounts, the token is only available from the master account.

See IBKR's [Flex Web Service documentation](https://www.interactivebrokers.com/campus/ibkr-api-page/flex-web-service/) for details.

### Connecting IBKR to TradeTally

1. Open **Broker Sync**.
2. Click the **Interactive Brokers** card.
3. Fill in the form:
    - **Account Label**: optional name for the connection
    - **Flex Token**
    - **Activity Flex Query ID**
    - **Trade Confirmation Flex Query ID (optional)**: see the next section
    - **Auto-Sync** and **Sync Time**: optional schedule
    - **Sync Trades From**: how far back to import
4. Click **Connect**.

TradeTally checks the token and query with IBKR before saving the connection. If you swap the two query IDs by mistake, the check tells you.

You can connect more than one IBKR account. Each connection keeps its own token, query IDs and schedule.

### Same-Day Fills (Trade Confirmation Query)

Activity reports only contain finalized data. To import fills during the trading day, add a second query:

1. In IBKR, create a **Trade Confirmation Flex Query** with **Executions** detail and intraday coverage.
2. Include these fields: Account ID, Symbol, Asset Class, Conid, Exec ID, Trade ID, Date/Time, Buy/Sell, Quantity, Price, Commission, Currency and Multiplier. For options, also include Underlying Symbol, Strike, Expiry and Put/Call. Include Brokerage Order ID for spreads.
3. Use the same date/time formats and reporting timezone as your Activity query.
4. In TradeTally, enter the query's ID in **Trade Confirmation Flex Query ID (optional)**. It uses the same Flex token.
5. Set **Confirmation sync interval (minutes)**: any multiple of 15 from 15 to 1440 (24 hours). Enter 60 for hourly checks. The interval applies while Auto-Sync is on.

You can add or change the Trade Confirmation query ID later in the connection's **Settings**.

How confirmations work:

- With Auto-Sync on, the card shows "Same-day fills checked every ..." and TradeTally checks for new confirmations on your interval. With Auto-Sync off, use **Sync today's fills** in the connection menu.
- Commissions and P&L from confirmations are preliminary. When the next Activity report arrives, TradeTally reconciles those trades with the finalized data. Sync History shows how many trades are awaiting Activity reconciliation.
- If IBKR has no confirmation report available yet, the check finishes with a warning and the next scheduled check tries again.
- If confirmation checks keep failing, the delay between attempts grows (30 minutes, doubling up to 24 hours). Errors that are neither temporary nor token problems pause confirmation checks: the card shows "Confirmation sync:" followed by the error and asks you to update the optional Query ID in **Settings** to resume. Activity syncing continues separately.

### IBKR Sync Behavior

- **Date ranges**: IBKR allows at most 365 days per Flex request, so TradeTally requests history in 365-day windows. **All Time** imports up to the latest 10 years. Scheduled syncs re-request the last 7 days before the previous sync to catch late corrections.
- **Reporting lag**: because Activity Flex reports are finalized once daily, the Activity sync window ends on the previous day in your timezone.
- **Timezone**: IBKR Flex timestamps have no offset. Broker Sync interprets them in the timezone set in your [profile](profile.md). This is different from CSV import, where you choose the **IBKR report timezone** on the Import page (default America/New_York). If your profile timezone is not the timezone your IBKR reports use, synced times are shifted by the difference.
- **Report retrieval**: TradeTally downloads each report from the statement URL IBKR returns, polls no faster than IBKR's rate limit (10 requests per minute per token), and waits up to 12 minutes for slow reports.
- **Option legs**: multi-leg option executions that share a brokerage order ID are grouped together.
- **Open Positions**: when a stock position has no execution history in the report (for example, transferred-in shares), TradeTally creates an open position from IBKR's Open Positions data using IBKR's cost basis. If the Open Positions quantity does not match the quantity rebuilt from executions, no adjustment is made and a warning is recorded in Sync History.

### IBKR Reauthorization

When IBKR rejects the token or query (error codes 1010 through 1016 and 1020), TradeTally marks the connection **expired** and notifies you once with an in-app notification. An email is also sent if you have email notifications turned on and the server has SMTP configured. A "Broker reconnect required" banner appears on the Broker Sync page. Existing trades are not affected, but new trades will not sync until you fix the connection.

To reconnect:

1. Generate a new token in IBKR (**Performance & Reports** > **Flex Queries** > **Flex Web Service Configuration**) and set **Should Expire After** to **1 Year**.
2. Choose **Reconnect** on the connection card, or **Reconnect Interactive Brokers** in the connection menu.
3. Paste the new token and save. Your query IDs, trades and sync settings are kept.

The Activity Flex Query ID cannot be changed when reconnecting. If the query itself is wrong (for example, error 1014 or a legacy query), disconnect and connect again with the correct query ID. Duplicate detection prevents re-importing trades you already have.

### Deleted IBKR Trades Stay Deleted

When you delete a trade that came from IBKR sync (individually, in bulk, or with **Delete All Trades** on the connection), TradeTally remembers it and skips it on future syncs. These trades are listed in **Trades excluded from IBKR sync** on the Broker Sync page. Click **Allow future import** to let the next sync import a trade again. Sync History shows how many trades were skipped this way ("excluded by you").

## Charles Schwab

Schwab connects through OAuth. On a self-hosted server, the administrator must first register a Schwab developer app (see [Self-Hosting Setup](#self-hosting-setup)).

### Connecting Schwab

1. Open **Broker Sync**.
2. Click the **Charles Schwab** card.
3. Approve the OAuth request at Schwab.
4. Return to TradeTally and confirm the success message.

Only one Schwab connection is allowed per TradeTally account. New Schwab connections start with auto-sync turned off; turn it on in the connection's **Settings**.

### Choosing Which Schwab Accounts to Sync

If your Schwab login has several accounts, open the connection menu and choose **Settings**. Under **Accounts included in sync**, clear the checkbox for any account you want to skip. Excluded accounts are skipped before trade history is downloaded. Click **Refresh** to reload the account list from Schwab.

Changing this setting does not delete trades already imported from an excluded account.

Trades from different Schwab accounts are matched separately, so a buy in one account is never paired with a sell in another.

### Schwab Sync Behavior and Deleted Trades

- **Multi-leg spreads and open positions**: TradeTally parses every leg of a Schwab spread transaction and attaches synced closes to your stored open leg in place (matched by broker entry order ID), preserving your trade ID, notes, tags, strategy, stop loss, and targets. Closes you already recorded manually are not overwritten.
- **Deleted Schwab trades stay deleted**: When you delete a trade that came from Schwab sync, TradeTally records an exclusion (matched by exit fills for closes and entry fills for opens) so future syncs skip it. Excluded Schwab trades are listed on the Broker Sync page where you can allow future import again.

### Schwab Reauthorization

Schwab requires you to sign in again every 7 days. TradeTally warns you before the authorization lapses:

- **24 hours before expiry**: an in-app notification and a banner ("Schwab authorization expires soon") appear with a **Reauthorize Schwab** button. An email is also sent if you have email notifications turned on and the server has SMTP configured.
- **After expiry**: the connection is marked expired, a "Broker reconnect required" banner appears, and you receive a notification (and email, if enabled). New trades will not sync until you reconnect. Existing trades and sync settings are not affected.

Reconnect from the banner's **Reconnect Schwab** button, the connection's **Reconnect** button, or **Reconnect Charles Schwab** in the connection menu.

### Schwab Limitations

!!! warning "Former TD Ameritrade Users"
    The Schwab API only returns trades made natively on Schwab. Historical TD Ameritrade trades are not available through the Schwab API.

Recommended workflow:

1. Import a full Schwab CSV once for historical data (see [Importing Trades](../usage/importing-trades.md)).
2. Use Broker Sync for ongoing native Schwab trades.
3. Let duplicate detection skip already-imported rows.

## Tradovate

Tradovate sync uses Tradovate's partner OAuth API and works for Tradovate accounts and Tradovate-based prop firm accounts. The **Tradovate** card only appears when the server has Tradovate credentials configured (see [Self-Hosting Setup](#self-hosting-setup)).

### Connecting Tradovate

1. Open **Broker Sync**.
2. Click the **Tradovate** card ("Futures & prop firms via OAuth").
3. Sign in at Tradovate and approve access.
4. Return to TradeTally and confirm the success message.

You can connect more than one Tradovate login. After the first connection, the card reads "Connect another login".

### Tradovate Sync Behavior

- Fills are grouped by order and matched into round-trip trades the same way as a Tradovate Orders CSV import.
- Each Tradovate account under a login is matched separately and tagged with its account name, so prop firm users who trade the same contract in several evaluation accounts get separate positions.
- Commissions are read from Tradovate's fill fees when Tradovate returns them.
- Point values come from the contract's product, so futures P&L uses the correct multiplier.
- Tradovate does not issue refresh tokens to every partner app. When the authorization can no longer be renewed, the connection is marked expired. Choose **Reconnect** to sign in to Tradovate again.

## TradeStation

On a self-hosted server, TradeStation needs API credentials from the administrator (see [Self-Hosting Setup](#self-hosting-setup)). TradeTally requests read-only account access (`openid offline_access ReadAccount`).

### Connecting TradeStation

1. Open **Broker Sync**.
2. Click the **TradeStation** card.
3. Approve the request at TradeStation and return to TradeTally.

One TradeStation connection is allowed per TradeTally account.

## Alpaca

Click **Alpaca Live** or **Alpaca Paper** on the Broker Sync page and approve the request at Alpaca. You can connect one live and one paper account; they appear as separate connections.

On a self-hosted server, Alpaca needs OAuth app credentials from the administrator (see [Self-Hosting Setup](#self-hosting-setup)).

## Webull

Webull sync uses the Webull Connect API. On a self-hosted server, the administrator needs Connect API credentials, which Webull issues manually (see [Self-Hosting Setup](#self-hosting-setup)).

### Connecting Webull

1. Open **Broker Sync**.
2. Click the **Webull** card.
3. Sign in at Webull and approve access.
4. Return to TradeTally and confirm the success message.

One Webull connection is allowed per TradeTally account. If your Webull login has several accounts, trades from each are imported and tagged with the last four digits of the account number so the global account filter can tell them apart.

### Webull Sync Behavior and Limitations

- Only filled and partially filled orders are imported. Stocks and options are supported; futures and event contracts are skipped.
- Webull order history does not include commissions or fees, so synced Webull trades have commission and fees set to 0. Edit the trades if you need to record costs.
- Webull limits order-history requests to 2 every 2 seconds, so large first-time syncs take longer.
- Webull access tokens last 30 minutes and are refreshed automatically. If the refresh token expires, the connection is marked expired and must be reconnected.

## Trading 212

Trading 212 connects with an API key pair generated in your Trading 212 account. No server-side Trading 212 credentials are needed.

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

## OANDA

OANDA connects to a v20 account with a personal access token. It imports the forex, metals and CFD instruments available in your region. No server-side OANDA credentials are needed.

### Connecting OANDA

1. In your OANDA account, generate a personal access token under **Manage API Access**.
2. In TradeTally, open **Broker Sync** and click the **OANDA** card.
3. Choose the **Environment**: **Practice account** or **Live account**.
4. Paste the token into **Personal access token** and click **Load accounts**.
5. Pick the **Account** to sync.
6. Optionally enter an **Account label (optional)** and a **Sync trades closed from (optional)** date. Leave the date blank to import all history.
7. Optionally turn on **Sync automatically each day** and choose a **Daily sync time**.
8. Click **Connect account**.

TradeTally only reads your account, but OANDA personal tokens also permit trading and give access to your other subaccounts. The token is encrypted when saved, and you can revoke it in OANDA at any time.

To replace a token, choose **Reconnect OANDA Practice** or **Reconnect OANDA Live** in the connection menu. The environment and account stay the same; enter the new token.

### OANDA Sync Behavior

- Closed trades are imported with their entry and exit fills. Open trades are included with their full execution history.
- Commissions are recorded as commission. Financing and dividend adjustments are recorded as fees (credits reduce fees).
- Prices are converted to USD from the instrument's quote currency, and P&L, commissions and fees are converted from your account currency.

## Key-Based Broker Syncs (ProjectX, TradeLocker, Coinbase, Kraken, Hyperliquid, tastytrade)

In addition to the OAuth and token brokers above, TradeTally supports key-based sync for **ProjectX**, **TradeLocker**, **Coinbase**, **Kraken**, **Hyperliquid**, and **tastytrade**.

1. Open **Import** > **Broker Sync** and click the broker's card.
2. Enter the broker's API credentials (stored in an encrypted credential bundle using `BROKER_ENCRYPTION_KEY`), optional account label, sync range, and auto-sync schedule.
3. Click **Connect** to validate credentials and start syncing.

No server-side OAuth app registration is required for these brokers.

## Sync Features

### Manual Sync

Use **Sync Now** on any connected broker card to start a sync immediately. Results appear in **Sync History**. When a connection has expired, the button reads **Reconnect** instead. For IBKR and OANDA it asks for a new token; for Schwab, Tradovate, TradeStation, Alpaca and Webull it sends you back through the broker's sign-in.

### Connection Menu

Each connected broker card has a menu with:

| Action | Description |
|--------|-------------|
| Settings | Edit the account label, auto-sync, frequency, sync time and sync range. Also the Schwab account selection and the IBKR Trade Confirmation query and interval |
| Reconnect *broker* | Shown for expired connections and for every OANDA connection. Renews the authorization without losing settings |
| Sync today's fills | IBKR connections with a Trade Confirmation query. Imports today's fills now |
| Test Connection | Check that the stored credentials still work |
| Delete All Trades | Permanently delete every trade imported through this connection. CSV imports and manual trades are not affected |
| Disconnect | Remove the connection. Imported trades are kept |

When a Tradovate, TradeStation, Alpaca or Webull connection expires, choose **Reconnect** and sign in to the broker again. The existing connection, its settings and its sync history are kept.

### Failed Syncs and Retries

- **Temporary failures** (IBKR still generating a statement, a busy server, a rate limit, a network error) do not count against the connection. TradeTally retries a scheduled sync after 30 minutes, doubling the wait after each further temporary failure up to 24 hours, until a sync succeeds.
- **Other failures**: after three failed syncs in a row, the connection shows an error and automatic syncing stops. Fix the cause shown on the card, then click **Sync Now**. A successful sync turns automatic syncing back on.
- **Authorization failures** mark the connection expired. See [IBKR Reauthorization](#ibkr-reauthorization) and [Schwab Reauthorization](#schwab-reauthorization).

### Auto-Sync Scheduling

Available frequencies:

| Frequency | Description |
|-----------|-------------|
| Every hour | Every hour |
| Every 4 hours | Six times per day |
| Every 6 hours | Four times per day |
| Every 12 hours | Twice per day |
| Daily | Once per day at your chosen time |
| Manual only | Only when you click **Sync Now** |

Daily sync times are interpreted in the timezone set in your [profile](profile.md). The server checks for due syncs every 15 minutes, so a sync can start up to 15 minutes after its scheduled time. IBKR Trade Confirmation checks run on their own interval, separate from the Activity schedule.

### Sync Range

**Sync Trades From** limits imports to trades on or after a date. Presets are **All Time**, **This Year**, **Last 30 Days**, **Last 90 Days**, **Last 1 Year**, and **Custom**. **All Time** pulls the full history the broker makes available (up to 10 years for IBKR).

### Sync History

Sync History lists each sync with its broker, type, status, imported count, duplicates, review items, and date.

- IBKR syncs show whether they used the **Activity** or **Trade Confirmation** report.
- Automatic IBKR confirmation checks are grouped into one **Daily summary** row per day, showing the number of checks and how many had warnings. Click **Show checks** to see the individual checks. Failed syncs and syncs that need review stay on their own rows.
- The Imported column also shows updated trades, trades awaiting Activity reconciliation, and trades you excluded.
- Syncs that finish with warnings show an expandable **View N warnings** list.
- When a sync finds trades it cannot import without your input, a **Review** button opens them so you can decide how to save them.

Click **Refresh** to reload the list, and **Load older history** (when shown) to see older entries.

## Self-Hosting Setup

### Required for All Brokers

| Variable | Purpose |
|----------|---------|
| `BROKER_ENCRYPTION_KEY` | Encrypts stored broker credentials and OAuth tokens. Generate one with `openssl rand -hex 32` |
| `FRONTEND_URL` | Your public TradeTally URL. After an OAuth broker approves access, TradeTally sends you back to `FRONTEND_URL/settings/broker-sync` |

!!! warning
    Without `BROKER_ENCRYPTION_KEY`, broker sync does not work. Keep the same key once connections exist, because stored credentials are encrypted with it.

IBKR, Trading 212 and OANDA need nothing else: each user enters their own token or API key.

### OAuth Broker Credentials

Each OAuth broker needs an app registered with that broker. The redirect URI registered with the broker must exactly match the `*_REDIRECT_URI` value, and every callback has the form `https://yourdomain.com/api/broker-sync/connections/<broker>/callback`. Restart the server after changing these values.

| Broker | Variables | Notes |
|--------|-----------|-------|
| Charles Schwab | `SCHWAB_CLIENT_ID`, `SCHWAB_CLIENT_SECRET`, `SCHWAB_REDIRECT_URI` | Register at [developer.schwab.com](https://developer.schwab.com). App approval can take a few days. Schwab requires an HTTPS callback URL |
| Tradovate | `TRADOVATE_CLIENT_ID`, `TRADOVATE_CLIENT_SECRET`, `TRADOVATE_REDIRECT_URI`, `TRADOVATE_ENV` | Credentials come from Tradovate's partner program. `TRADOVATE_ENV` is `live` (default) or `demo`; demo connections are labeled "Tradovate Demo". The card is hidden until the first three are set |
| TradeStation | `TRADESTATION_CLIENT_ID`, `TRADESTATION_CLIENT_SECRET`, `TRADESTATION_REDIRECT_URI` | API key and secret from TradeStation |
| Alpaca | `ALPACA_CLIENT_ID`, `ALPACA_CLIENT_SECRET`, `ALPACA_REDIRECT_URI` | OAuth app from Alpaca. Separate from `ALPACA_API_KEY_ID` / `ALPACA_API_SECRET_KEY`, which are used for options market data |
| Webull | `WEBULL_CLIENT_ID`, `WEBULL_CLIENT_SECRET`, `WEBULL_APP_KEY`, `WEBULL_APP_SECRET`, `WEBULL_REDIRECT_URI` | Request Connect API credentials from `connect.api@webull-us.com`. The app key and secret sign API requests. Optional: `WEBULL_SCOPE` (default `user:trade:wr`) and `WEBULL_ENVIRONMENT=uat` for Webull's test environment during app approval |

If a broker's credentials are missing, clicking its card shows "*Broker* integration is not configured on this server". Tradovate's card is hidden instead.

### Scheduler

Self-hosted servers run the sync scheduler by default. Set `ENABLE_BROKER_SYNC_SCHEDULER=false` (or `DISABLE_BACKGROUND_JOBS=true`) to turn off automatic syncing; manual syncs still work.

## Troubleshooting

### IBKR Validation or Sync Fails

TradeTally translates IBKR error codes into specific messages. Common ones:

| IBKR message | What to do |
|--------------|------------|
| Flex Token has expired (1012) | Generate a new token with **Should Expire After** set to **1 Year**, then choose **Reconnect** on the connection |
| Flex Token is invalid (1015) | Generate a new token in Flex Web Service Configuration, then choose **Reconnect** |
| IP restriction (1013) | Add your server's IP address to the Flex Web Service settings, then choose **Reconnect** and enter your token |
| Query is invalid (1014) | Check the Query ID belongs to an Activity Flex Query. If the ID is wrong, disconnect and connect again with the right ID |
| Legacy Flex Queries are no longer supported (1010) | Recreate the query as an Activity Flex Query, then disconnect and connect again with the new ID |
| Rate limit reached (1018) | Wait a minute before trying again |
| Token temporarily locked (1025) | IBKR locked the token after too many failed report attempts. Stop retrying and wait before testing the connection again |
| Statement not available (1003) | The query may have no data for its period, or was just created. Run it manually in IBKR first |

Also confirm the Activity query includes the **Trades** section with **Executions** selected. If the report contains no recognized Trades or Open Positions section, the sync fails with that message.

### Schwab OAuth Fails

- verify `SCHWAB_CLIENT_ID`, `SCHWAB_CLIENT_SECRET`, and `SCHWAB_REDIRECT_URI`
- verify the callback URL matches the Schwab developer app exactly
- try reconnecting after clearing cookies if you get an OAuth state error

### OAuth Broker Fails (Tradovate, TradeStation, Alpaca, Webull)

- verify the broker's variables are set (see [OAuth Broker Credentials](#oauth-broker-credentials)), then restart the server
- verify the redirect URI registered with the broker matches the `*_REDIRECT_URI` value exactly
- verify `FRONTEND_URL` points at your TradeTally site so you return to the right page
- complete the broker sign-in within 10 minutes of clicking the card; older OAuth requests are rejected as invalid
- for Webull, confirm `WEBULL_ENVIRONMENT` matches the environment your credentials were issued for
- for Tradovate, confirm `TRADOVATE_ENV` matches whether your login is live or demo

### Trading 212 Validation Fails

- confirm the key and secret were copied from the same Trading 212 key pair
- confirm **Live account** or **Demo account** matches where the key was created
- confirm the API key has account and historical-order read access
- if Trading 212 reports a rate limit, wait for the reset window and test again

### OANDA Validation Fails

- confirm **Practice account** or **Live account** matches where the token was generated
- generate a new token under **Manage API Access** if the old one was revoked, then use **Reconnect** in the connection menu

### Sync Imports Nothing

- check the duplicates count in Sync History
- for IBKR, check **Trades excluded from IBKR sync** for trades you deleted earlier
- for IBKR same-day trades, add a Trade Confirmation query; Activity reports only include finalized days
- for Schwab, check that the account is included in the connection's **Settings**
- verify the source account actually has trades in the requested period
