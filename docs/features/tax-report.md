# Tax Report

Realized gains and losses for a tax year, laid out the way US returns ask for them: Form 8949 lines, Schedule D totals, and a section 1256 figure for futures and broad-based index options.

## Overview

Go to **Reports** > **Tax Report** in the sidebar.

The report turns your closed trades into tax lines:

- **Stocks, equity/ETF options, and crypto** become Form 8949 lines, one per lot sold, split into short-term and long-term, with wash sale adjustments.
- **Futures and broad-based index options** (such as SPX, NDX, RUT, and VIX) are summarized as section 1256 contracts for Form 6781, treated as 60% long-term and 40% short-term whatever the holding period.

![Tax Report with headline figures and Schedule D totals](../assets/images/screenshots/tax-report.png)

!!! warning "An estimate, not tax advice"
    This report is an estimate built from your journal, not a tax document. File from your broker's Form 1099-B, and use this report to preview the year, check the 1099-B, and catch wash sales across accounts that no single broker can see. A tax professional covers anything the report leaves out.

## Choosing a Tax Year

Use the **Tax year** selector in the page header. The list contains every year in which you closed a trade, and the report opens on the most recent one. If you have no closed trades yet, the page shows **Nothing to report yet** with an **Import trades** button.

The report follows the global account filter in the navigation bar, so you can view one account's lines at a time. Wash sales are still detected across all of your accounts (see [Wash Sales](#wash-sales)).

All amounts are in US dollars, whatever your display currency is set to.

## Headline Figures

| Card | Description |
|------|-------------|
| **Net gain or loss** | The year's total across all categories, including section 1256 futures and index options |
| **Short-term** | Net gain or loss and number of short-term sales |
| **Long-term** | Net gain or loss and number of long-term sales |
| **Wash sale losses disallowed** | Total loss disallowed by wash sales, and the number of sales adjusted |

## Totals for Schedule D

A table with one row per category and columns for **Proceeds**, **Cost basis**, **Adjustments**, and **Gain or loss**:

| Category | Where it goes |
|----------|---------------|
| **Short-term** | Form 8949 Part I. Held one year or less. |
| **Long-term** | Form 8949 Part II. Held more than one year. |
| **Futures and index options (section 1256)** | Form 6781. Net result only. Shown when you closed futures or broad-based index option trades in the year. |

When section 1256 contracts are included, a note under the table splits the net result into its 60% long-term and 40% short-term portions.

A sale counts as long-term when it happens after the first anniversary of the purchase.

### Notices

A yellow box under the totals lists anything that was estimated or left out:

- **Estimated** lines: the fills or dates on a trade did not add up, so it is reported as a single sale from the trade totals.
- Closed trades in a currency other than US dollars are left out.
- Futures trades with no point value are left out. Set the contract multiplier on the trade to include it.
- Trades that could not be read (missing prices, quantities or dates) are left out.

## Form 8949 Lines

Every sale for the year, 100 per page. Use the buttons above the table to show **All**, **Short-term**, **Long-term**, or **Wash sales** only.

| Column | Description |
|--------|-------------|
| **Description** | Quantity and security. Click it to open the trade. |
| **Acquired** | Date the lot was opened |
| **Sold** | Date the lot was closed |
| **Proceeds** | Sale amount, less commissions and fees on the sale |
| **Cost basis** | Purchase amount plus commissions and fees on the purchase, plus any disallowed loss carried in from an earlier wash sale |
| **Adjustment** | Wash sale amount, marked **W** |
| **Gain or loss** | Proceeds minus cost basis, plus the adjustment |
| **Term** | Short or Long |

Badges on a line:

- **Short sale**: the position was opened by selling short.
- **Estimated**: the line was built from the trade totals instead of individual fills.

On a phone, each sale is shown as a compact block with the same figures.

## How It Is Calculated

The **How this is calculated, and what it leaves out** section at the bottom of the page summarizes the method.

### Lot Matching

Within each trade, closing fills are matched to opening fills first in, first out (FIFO). Each matched portion becomes one Form 8949 line. Commissions and fees on a purchase are added to cost basis; those on a sale reduce proceeds. Dates use your account timezone.

For the most accurate lines, keep each trade's executions (fills) complete. A trade whose fills do not add up is reported as one estimated line.

### Wash Sales

A loss is disallowed when the same stock, or the same option contract, is bought within 30 days before or after the sale. The disallowed loss moves into the cost basis of the replacement, so it comes back when that position is sold.

- Wash sales are checked across **every account** you have in TradeTally, even when the account filter shows only one. This catches wash sales between brokers that no single 1099-B can show.
- They are checked across **tax years**. A December loss washed by a January purchase shows its disallowed amount in December, and the carried-in basis appears on the January lot's line when that lot is sold.
- Crypto is listed on Form 8949 but is not subject to wash sale rules.

### Short Sales

Short sales are reported in the year they are closed, as short-term.

### Not Handled

- Options are not matched against their underlying stock for wash sales.
- A replacement's holding period is not extended by the lot it replaced.
- Futures and index options still open at year end are not marked to market, which Form 6781 requires.
- Trader tax status with a section 475 election, corporate actions, option exercise and assignment, dividends, and interest are outside this report.

## Exporting (Pro)

The report is available on every plan. The file exports are Pro. Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

In the **Export** section:

1. Under **How your broker reported these sales**, choose the Form 8949 box that matches your 1099-B:

    | Option | Form 8949 box |
    |--------|---------------|
    | **On a 1099-B, with cost basis** | A (short-term) / D (long-term) |
    | **On a 1099-B, without cost basis** | B / E |
    | **Not on a 1099-B** | C / F |

2. Click one of:
    - **TurboTax file (.txf)**: Tax Exchange Format file for desktop tax software. The box you chose sets the Form 8949 category of each line.
    - **Form 8949 CSV**: every line in Form 8949 column order (description, dates, proceeds, basis, adjustment code and amount, gain or loss), plus term, symbol, and account columns, for a spreadsheet or your tax preparer.

Both files include wash sale adjustments and cover the selected tax year and account filter. Futures and index option totals are not in either file; enter the section 1256 figure on Form 6781.

### Importing Into TurboTax

The .txf file works with TurboTax Desktop, and with H&R Block and TaxAct desktop software. In TurboTax Desktop, choose **File** > **Import** > **From Accounting Software** and pick the file. Each sale arrives as its own Form 8949 line.

TurboTax Online does not read .txf files. There, enter the short-term and long-term totals from the **Totals for Schedule D** table as summary entries, and keep the CSV as the supporting statement.

## Next Steps

- [Trades](trades.md) - Check fills on a trade marked Estimated
- [Trading Accounts](accounts.md) - Manage the accounts the report covers
- [Importing Trades](../usage/importing-trades.md) - Bring in a full year of trades
