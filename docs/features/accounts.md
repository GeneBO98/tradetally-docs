# Trading Accounts

Manage multiple brokerage accounts and track cashflow across your trading portfolio.

## Overview

TradeTally supports tracking trades across multiple brokerage accounts. Each account can be associated with trades during import, allowing you to:

- Track performance per account
- Monitor cashflow for each account
- Filter trades by account
- Organize multi-account portfolios

## Managing Accounts

### Accessing Account Management

Open the **Trading Accounts** page (`/accounts`) in any of these ways:

- **Accounts** > **Trading Accounts** in the sidebar
- **Settings** > **Trading** tab > **Trading Accounts** > **Manage Accounts**
- Click the account selector in the navigation bar and choose **Manage Accounts**

![Trading Accounts page with the account form and account list](../assets/images/screenshots/accounts.png)

### Creating an Account

1. Fill in the account details in the form at the top of the page:
   - **Account Name** (required) - A friendly name (e.g., "Schwab IRA", "IBKR Main")
   - **Account Identifier** - The broker's account number (privacy-redacted in display)
   - **Broker** - Select the broker this account belongs to
   - **Initial Balance** - Starting balance for cashflow tracking
   - **Balance Start Date** - Date of the initial balance
   - **Set as primary account** - Check if this is your main trading account
   - **Include in reports** - On by default. Turn off to keep the account's history without including its trades in P&L, win rate, or analytics charts
   - **Notes** - Optional notes about the account
2. Click **"Add Account"**

### Account Privacy

Account identifiers are automatically privacy-redacted throughout the application:

- Full identifier: `12345678` displays as `****5678`
- Only the last 4 characters are shown
- Original values are stored securely for matching during imports

### Account List

The **Your Accounts** list shows each active account with its name and badges for:

- **Primary** - your main account
- **Broker**
- **Fees** - the assigned [fee profile](#fee-profiles), if any
- **Excluded from reports** - when **Include in reports** is turned off

Below the name you will see the redacted identifier and the number of linked trades. A counter in the top-right corner shows how many accounts are active and archived.

### Editing an Account

1. Click the **pencil icon** next to the account
2. Update the desired fields
3. Click **"Update Account"**

### Archiving an Account

Archive accounts you no longer trade (closed accounts, old demo or prop-firm accounts) instead of deleting them.

1. Click **Archive** next to the account
2. Confirm in the dialog

When an account is archived:

- Its trades and cashflow history are kept
- It is hidden from active account selectors, including the global account filter in the navigation bar
- It is excluded from reports (P&L, win rate, and analytics charts)
- It moves to the **Archived accounts** section at the bottom of the list

From the **Archived accounts** section you can:

- **View history** - open the Trades list filtered to that account, including its excluded trades
- **Restore** - return the account to the active lists. Its current reporting preference is preserved, so turn **Include in reports** back on by editing the account if you want its trades counted again
- **Delete** - delete the account (see below)

!!! info "Reporting vs. Archiving"
    **Include in reports** can be turned off on any account, archived or not. Trades from an excluded account stay in the database and can still be viewed from the account's history, but they do not affect the default trade list, dashboard, analytics, or charts. Trades that are not linked to any managed account are always included.

### Deleting an Account

1. Click the **trash icon** next to the account
2. Optionally check **Also permanently delete all trades associated with this account** (only shown when the account has an identifier)
3. Click **Delete Account** (or **Delete Account and Trades**)

The account configuration and its cashflow transactions are removed. Investment holdings remain.

!!! warning "Deleting Accounts"
    By default, deleting an account does not delete its trades. The trades keep their account identifier, which then appears under **Unmanaged Account Identifiers** so you can add it back later.

    If you check the option to delete trades, every trade with that account identifier is permanently deleted and cannot be recovered. If broker auto-sync is still enabled for that account, the trades may be imported again on the next sync. Consider archiving instead if you only want to hide the account.

If the account is deleted but some related data fails to refresh afterward, TradeTally shows a warning with an option to retry the refresh. The deletion itself is not affected.

### Unmanaged Account Identifiers

If your trades or investments reference an account identifier that has no managed account (for example, after an import or after deleting an account without its trades), it is listed under **Unmanaged Account Identifiers**. Click **Add Account** next to an identifier to create a managed account for it, set a display name, and start tracking cashflow and balances.

## Account Detection During Import

### Automatic Detection

TradeTally automatically detects account columns in CSV files using flexible matching:

**Supported Column Names:**

- `Account`
- `Account ID` / `AccountId`
- `Account Number` / `AccountNumber`
- `AcctId` / `Acct_Id` / `Acct`
- `Account_Identifier`
- `Brokerage_Account`
- `Trading_Account`
- `Portfolio`

Column matching is case-insensitive and ignores separators (spaces, underscores, dashes).

### ThinkorSwim Header Detection

ThinkorSwim Account Statement exports include the account number in the header rows. TradeTally extracts this automatically:

```
Account Statement for 12345678
...
```

The account is extracted and redacted before associating with trades.

### Auto-Creation of Accounts

When importing trades with account identifiers that don't exist:

1. TradeTally automatically creates new accounts
2. Account names are generated based on broker (e.g., "Schwab Account")
3. New accounts appear in the Trading Accounts list
4. You can edit the auto-created accounts to add friendly names

## Import with Account Selection

### Trading Account Dropdown

The import page shows a **Trading Account** dropdown with three kinds of choices:

1. **Automatically detect from file** - Uses the account identifiers found in the file. The import page shows what was detected (for example, "Detected from file: Schwab IRA (****5678)") and warns when a detected identifier does not match an existing account; a new account will be created for it.
2. **An existing account** - Attaches every imported trade to that account, even if the file contains a different account column.
3. **"None (different broker/account)"** - Imports trades without linking them to any account. Account identifiers in the file are ignored and no accounts are auto-created.

### Import Priority

Account association follows this priority:

1. **Manual Selection** - A selected account always wins
2. **CSV Column** - With automatic detection, the detected value is used
3. **Auto-Create** - New identifiers create new accounts automatically (not when "None" is selected)

!!! tip "Duplicate Detection Is Per Account"
    When you import into a specific account, duplicate detection only compares against trades in that account. When you choose "None", it compares against trades that have no account. This lets you import identical-looking trades into two different accounts.

## Fee Profiles

Fee profiles let you save a commission schedule once and assign it to every account that uses it.

1. Go to **Settings** > **Trading** tab > **Named fee profiles**
2. Click **New fee profile**
3. Add one row for a broker-wide default, or additional rows for instrument-specific exceptions (commission and fees per row). Check **Zero-fee profile** for an account that pays no commissions, such as a simulated account.
4. Under **Assigned accounts**, select one or more accounts. Saving removes the profile from any accounts you deselect.

Imports use the assigned account's fee profile before any legacy broker defaults. Accounts without a profile continue to use the legacy broker defaults. The assigned profile is shown as a **Fees:** badge on the Trading Accounts page.

## Trade Allocations (Optional)

Trade allocations divide a trade proportionally across private accounting groups, for example to track how much of a trade belongs to "Core" versus "Partner" capital. This is an optional recordkeeping tool. It does not alter brokerage records, legal ownership, tax lots, or your tags, and normal analytics are unchanged.

### Enabling Allocations

1. Go to **Settings** > **Trading** tab
2. Expand **Optional accounting tools**
3. Turn on **Trade allocations**
4. Create at least two **Allocation groups**. Each group has a name and a color. Groups you no longer use can be archived.

### Allocating Trades

- **Single trade** - On a trade's detail page, click **Allocate** and split the trade across two or more groups by **Percentage** or **Quantity**. Use **Use remainder** to fill the last group, and **Clear allocation** to remove the split. Once saved, the split appears in a **Trade allocation** card on the trade.
- **Multiple trades** - Select trades in the Trades list and click **Allocate** (shown once allocations are enabled and at least two groups exist).

### Allocation Report

Open **View allocation report** from the settings section (or go to `/metrics/allocations`) to see:

- **Allocated P&L**, number of groups, allocated trades, and trades not allocated
- **Group performance** - trades, win rate, commission and fees, and P&L for each group. Each trade counts once in every group that shares it; dollar amounts are proportional.
- **Monthly allocation history** - allocated P&L by month for each group

Use the **Allocation group** dropdown to focus on a single group.

## Cashflow Tracking

Navigate to **Accounts** > **Account & Cashflow** in the sidebar to record deposits and withdrawals, link bank or brokerage accounts through Plaid, and see each account's daily cash movement (trades, fees, and transfers) and running balance. See [Cashflow & Equity Tracking](cashflow.md) for details.

## Prop Firm Rules

If an account is a prop firm evaluation or funded account, you can attach the firm's rules (daily loss limit, maximum drawdown, profit target, minimum trading days) to it on **Strategy** > **Prop Firm**. A rule profile needs an account with an **Account Identifier**, and each account can have one profile. See [Prop Firm](prop-firm.md).

## Filtering Trades by Account

### Global Account Filter

Click the account selector in the navigation bar to choose which account's data is shown across the app:

- **All Accounts** - combined data (excluding accounts that are excluded from reports)
- **Unsorted** - trades that are not linked to any account
- A specific account
- **Manage Accounts** - opens the Trading Accounts page

Archived accounts do not appear in the selector.

### In Analytics

The account filter applies to the dashboard, analytics, calendar, and other trade pages, showing:

- P&L for selected accounts
- Win rate for selected accounts
- Performance metrics per account

## Best Practices

### Naming Conventions

Use clear, descriptive names:

- Include broker name: "Schwab Day Trading"
- Include account type: "IBKR IRA"
- Include strategy: "ThinkorSwim Options"

### Primary Account

Set your most-used account as primary:

- Pre-selected on the Account & Cashflow page
- Highlighted with a **Primary** badge in the account list

### Archive Instead of Delete

When you close an account or finish with a demo or evaluation account, archive it. Its history stays available while your current statistics stay focused on the accounts you actively trade.

### Regular Reconciliation

Periodically verify:

- Account balances match broker
- Trades are associated with correct accounts
- Cashflow transactions are complete

## Troubleshooting

### Account Not Detected During Import

**Causes:**

- Column name not in supported list
- Column name has unusual characters

**Solutions:**

- Use manual account selection
- Rename CSV column to "Account"
- Select broker format that supports account detection

### Duplicate Accounts Created

**Causes:**

- Different identifier formats in CSV files
- Account number variations

**Solutions:**

- Delete the duplicate account (without deleting trades), then edit the remaining account or reassign trades
- Use consistent CSV exports

### Missing Account in Dropdown

**Causes:**

- Account was deleted
- Account is archived (archived accounts are hidden from selectors)
- Viewing different user's data

**Solutions:**

- Create the account in Trading Accounts, or add it from **Unmanaged Account Identifiers**
- Restore the account from the **Archived accounts** section
- Check user login

### Trades Missing from Statistics

**Causes:**

- The account has **Include in reports** turned off
- The account is archived

**Solutions:**

- Edit the account and turn **Include in reports** back on
- Use **View history** on an archived account to see its trades

## Next Steps

- [Importing Trades](../usage/importing-trades.md) - Learn about import options
- [Analytics](analytics.md) - Analyze performance by account
- [Dashboard](dashboard.md) - View account summaries
