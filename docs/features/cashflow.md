# Cashflow & Equity Tracking

Track deposits, withdrawals, and account balances to keep a complete picture of your trading capital over time.

## Overview

The **Account & Cashflow** page shows the daily cash movement and running balance of each account: trade purchases and sales, fees, deposits, and withdrawals. You can record transfers by hand or sync them from a bank or brokerage through Plaid. Separately, **Equity History** lets you record your account equity by date, which the K-Ratio uses.

Navigate to **Accounts** > **Account & Cashflow** in the sidebar, or go to `/cashflow`.

![Account & Cashflow page with the daily cashflow table](../assets/images/screenshots/cashflow.png)

## Page Layout

- **Left (two thirds of the page):** date filter, summary cards, the **Account Equity Curve** (when Plaid accounts are linked), the **Plaid Review** queue, and the **Daily Cashflow** table
- **Right (one third):** **Plaid Connections**, the **Accounts** list, the **Add Transaction** form, and **Recent Transactions**

When the page opens, your primary account is selected (or your first account if none is primary).

## Selecting an Account

Click an account card in the **Accounts** list to select it. The selected account has a ring around it, and the summary cards, table, and recent transactions update to show that account only.

## Adding Transactions

Use the **Add Transaction** form to record money moving in or out of an account.

1. Select an **Account** (you need at least one account).
2. Choose the **Type**: **Deposit** or **Withdrawal**.
3. Enter the **Amount**.
4. Set the **Date**.
5. Optionally add a **Description (Optional)**, for example "Monthly deposit".
6. Click **Add Transaction**.

!!! tip "Record every transfer"
    Record every deposit and withdrawal so the running balance matches your broker statement, not just your trading P&L.

## Summary Cards

When an account is selected, three cards appear above the table:

| Card | Metric | Description |
|---|---|---|
| 1 | **YTD Deposits** | Deposits so far this calendar year |
| 1 | **YTD Withdrawals** | Withdrawals so far this calendar year |
| 2 | **Total Inflow** | All inflows in the selected date range |
| 2 | **Total Outflow** | All outflows in the selected date range |
| 3 | **Current Balance** | The account's running balance |

The YTD figures always cover the current year, whatever date range you choose.

## Daily Cashflow Table

The **Daily Cashflow** table has one row per day with activity, newest first, 25 rows per page. The header shows how many trading days are in the range.

| Column | Description |
|---|---|
| **Date** | The day |
| **Inflow** | Cash coming in: sales that close long positions, short sales, and deposits |
| **Outflow** | Cash going out: purchases, buys that cover shorts, withdrawals, and fees |
| **Net** | Inflow minus outflow |
| **Balance** | Running balance, starting from the account's initial balance |

Trade values are net of commission, as on a broker statement. Futures count only commissions and realized gains or losses, since contract value isn't a cash purchase. Simulated trades don't move account cash.

Click a row to expand it and see what made up that day:

- **Trades**: each entry or exit with symbol, action, quantity and price, the fee, the cash amount, and the P&L for exits
- **Deposits & Withdrawals**: each transfer with its description, marked **Plaid** if it came from a Plaid sync

### Date Range

Use the filter above the summary cards:

- Choose **This Month** or **Last Month** from the **Period** dropdown to apply that calendar month right away.
- Or enter a **Start Date** and **End Date** (the period switches to **Custom Range**) and click **Apply**.
- Click **Reset** to go back to the full history, from the account's initial balance date to today.

## Account Equity Curve

If you have linked accounts through Plaid, the **Account Equity Curve** card charts their combined daily balance. Use the range buttons to switch between **This Month**, **Last Month**, **30D**, **90D** (default), and **1Y**.

## Plaid Connections

The **Plaid Connections** panel links bank and investment accounts through Plaid so transfers sync automatically.

!!! note "Self-hosted"
    Plaid is off on self-hosted instances until an administrator sets `PLAID_CLIENT_ID`, `PLAID_SECRET`, and `PLAID_ENV` (plus `PLAID_COUNTRY_CODES` if needed) from a Plaid developer account. Plaid access tokens are encrypted with `BROKER_ENCRYPTION_KEY` (at least 32 characters), so that must be set too. Until Plaid is configured, the panel is hidden. Settings in `.env` reach the Docker container automatically (see [How Environment Variables Reach the Container](../deployment/docker.md#how-environment-variables-reach-the-container)).

### Linking an Account

1. Click **Bank** for a checking or savings account, or **Investment** for a brokerage account.
2. Sign in to your institution in the Plaid window.
3. For each account Plaid returns, either choose a TradeTally account and click **Link existing**, or click **Create new** to create a matching account.
4. Choose how transfers are read:
    - **Track directly**: money entering the Plaid account is a deposit to the linked TradeTally account, and money leaving it is a withdrawal.
    - **Funding source**: money leaving the Plaid account into the linked account is a deposit, and money coming back is a withdrawal. Use this for the bank account you fund your brokerage from.

Linked investment accounts also sync their positions into [Investments](investments.md#plaid-investment-accounts).

### Managing a Connection

Click a connection to expand it:

- **Sync now** fetches the latest activity.
- **Enable auto-sync** / **Disable auto-sync** turns the daily background sync on or off.
- **Reconnect** appears when the bank login needs attention.
- **Unlink** removes the link between a Plaid account and a TradeTally account.
- **Disconnect** removes the connection.

### Plaid Review

Synced transfers wait in the **Plaid Review** queue for the selected account before they count toward its cashflow. The queue has **Pending**, **All Activity**, and **Decisions** tabs and a search box.

- **Approve** a transaction as a **Deposit** or **Withdrawal** to add it to the account.
- **Reject** it if it isn't a transfer you want counted.
- **Untrack** an earlier decision to return it to pending.

Select several transactions to approve or reject them in bulk (**Clear** deselects them). When you act on one transaction, TradeTally offers to apply the same decision to pending transactions with matching descriptions.

## Managing Accounts

The **Accounts** panel lists your accounts with broker, primary flag, and trade count.

### Adding an Account

1. Click **Add Account**.
2. Enter the **Account Name**.
3. Optionally choose a **Broker** and an **Account Identifier** (pick one found in your trades or type it).
4. Enter the **Initial Balance** and **Initial Balance Date**. The running balance starts here.
5. Optionally check **Set as primary account** and add **Notes (Optional)**.
6. Click **Save Account**.

Archiving, the **Include in reports** setting, and fee profiles are managed on the [Trading Accounts](accounts.md) page.

### Editing and Deleting Accounts

- Click the pencil icon on an account card to edit it.
- Click the trash icon to delete it. If the account has an identifier, the dialog includes **Also permanently delete all trades associated with this account**.

!!! warning "Deleting accounts"
    Deleting an account removes the account and its cashflow transactions. Investment holdings remain. Unless you check the option to delete trades, the trades are kept and their identifier appears under **Unmanaged Account Identifiers** on the Trading Accounts page. Deleting trades is permanent. To hide an account without losing anything, [archive it](accounts.md#archiving-an-account) instead.

If the account is deleted but related data can't be refreshed afterward, a warning offers a **Refresh** option.

## Recent Transactions

**Recent Transactions** shows the five most recent deposits and withdrawals for the selected account, with type, amount, date, and description. Transfers from Plaid are labeled **Imported from Plaid**. Use the delete button on a row to remove a transaction.

## Equity History

Navigate to **Accounts** > **Equity History** in the sidebar, or go to `/equity-history`, to record your total account equity by date on a calendar.

![Equity History calendar with recorded equity values](../assets/images/screenshots/equity-history.png)

### Recording Equity

1. Move to the month you want with the arrow buttons.
2. Click a day.
3. Enter the **Account Equity** and, optionally, **Notes (Optional)**.
4. Click **Save**.

Days with a recorded value show the amount in green with a green dot in the corner. Today is marked with a dot in your theme color. To change or remove a value, click the day again and edit it or click **Delete Entry**.

Each date holds one value. Saving a new value for a date replaces the old one.

### Monthly Summary

Below the calendar:

- **Month Start**: the first value recorded in the displayed month
- **Month End**: the last value recorded in the displayed month
- **Monthly Change**: the difference between them, in currency and percent

### K-Ratio

The **K-Ratio** on the **Reports** > **Performance** page measures how steadily your equity grows. It is calculated from your Equity History entries:

**K-Ratio = average return between entries / standard deviation of those returns**

It uses all of your equity entries and needs at least 3. With fewer, the Performance page shows a notice with a link to Equity History. K-Ratio is one of the advanced metrics (Pro) on that page. See [Analytics](analytics.md).

!!! tip
    Record equity at a regular interval, for example weekly or monthly, so each return covers a similar period.

Equity History entries are separate from the cashflow balance. They are used for the K-Ratio and included in your data export, but they don't change the cashflow table or the dashboard equity curve.

## How It Fits Together

- Each **account** has an initial balance and date, and optionally a broker and identifier.
- **Trades** linked to the account by its identifier move cash in and out on their entry and exit dates.
- **Transactions** (manual or approved from Plaid) add deposits and withdrawals.
- The **Daily Cashflow** table combines both into a running balance.
- **Equity History** entries are independent point-in-time values used by the K-Ratio.

## Related

- [Trading Accounts](accounts.md)
- [Investments](investments.md)
- [Retirement Planner](retirement.md)
- [Analytics](analytics.md)
