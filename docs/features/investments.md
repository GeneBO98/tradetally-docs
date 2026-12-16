# Investments

Track long-term holdings, research stocks with the 8 Pillars check and a fair-value calculator, and browse scan results for stocks that pass the 8 Pillars criteria.

## Overview

Navigate to **Investing** > **Investments** (Pro) in the sidebar, or go to `/analysis`.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

The Investments page has four tabs:

| Tab | What it does |
|---|---|
| **Stock Screener** | Look up a symbol and analyze it, or pick an idea from the **Start here** panel |
| **Holdings** | Track long-term positions, performance against a benchmark, target allocations, and portfolio alerts |
| **Stock Scanner** | Browse the latest 8 Pillars scan of US stocks and filter by pillar |
| **Income** | Dividend, interest, and fee activity from Plaid-linked investment accounts |

![Investments page with the Holdings tab open](../assets/images/screenshots/investments.png)

## Stock Screener

### Analyzing a Symbol

1. Open the **Stock Screener** tab.
2. Type a symbol in the search box (for example `AAPL`) and choose it from the suggestions.
3. Click **Analyze**.

The analysis shows, from top to bottom:

- **Stock Valuation Calculator**: historical metrics and a fair-value calculator (see [DCF Valuation](#dcf-valuation))
- **8 Pillars** card: pass or fail for each pillar, with **View Details**, **Add to Watchlist**, and **Add to Holdings** buttons
- **Key Metrics**: market cap, revenue, net income, P/E (TTM, forward and 5-year), PS and PEG ratios, margins, compound revenue growth, free cash flow, price to FCF, dividend yield, and enterprise value
- **Financial Statements**: balance sheet, income statement, cash flow, and 10-K / 10-Q filings, with an **Annual** / **Quarterly** toggle

For crypto symbols, the calculator, key metrics, and financial statements are not shown.

Click **Clear** to dismiss the analysis and return to the **Start here** panel. Symbols you have analyzed are listed under **Recent Searches**. Click the star on a symbol to mark it as a favorite, and use **Show Favorites** to list only favorites.

### Start Here

When nothing is being analyzed, the **Start here** panel shows ideas pulled from the latest 8 Pillars scan. Click any stock to run a fresh analysis.

| List | What it shows |
|---|---|
| **Value picks** | Stocks passing 6 or more pillars, lowest 5-year P/E first |
| **Most pillars passed** | Stocks passing 7 or 8 pillars, largest companies first |
| **Earnings in the next two weeks** | Stocks passing 5 or more pillars that report earnings soon, soonest first |

Very small companies (under $250 million market cap) are left out of the value and earnings lists, because their P/E ratios are often distorted. A line under the lists shows how many analyzed stocks they are based on and the date of the latest analysis. Click **Open full scanner** to switch to the [Stock Scanner](#stock-scanner) tab.

If there is no usable scan yet (for example, on a new self-hosted install), the panel explains why and offers a few well-known symbols to analyze instead. It also tells you when results are being refreshed because the last scan is more than a quarter old or used an older version of the 8 Pillars formula.

## The 8 Pillars

The 8 Pillars check is based on Paul Gabrail's value investing method. Each pillar passes or fails, and the analysis reports how many of the eight a stock passes.

| # | Pillar | Passes when |
|---|---|---|
| 1 | **5-Year P/E Ratio** | The average P/E over the last five years is above 0 and below 22.5. Five years of P/E data are required. |
| 2 | **5-Year ROIC** | The average return on invested capital over five years is above 10% |
| 3 | **Shares Outstanding** | The share count is the same as or lower than five years ago (no dilution) |
| 4 | **Cash Flow Growth** | Trailing twelve-month free cash flow is higher than five years ago |
| 5 | **Net Income Growth** | Trailing twelve-month net income is higher than five years ago |
| 6 | **Revenue Growth** | Revenue is higher than five years ago |
| 7 | **LT Debt / FCF** | Long-term debt divided by average free cash flow is below 5 |
| 8 | **5-Year Price/FCF** | Market cap divided by average annual free cash flow is below 22.5 |

A pillar fails when the data it needs is missing. Click a pillar on the stock analysis page to see the values used in its calculation.

!!! tip "Using the 8 Pillars"
    Passing more pillars suggests a more fundamentally sound business, but the check looks only at historical financials. Use it as one input alongside your own research.

## Stock Analysis Page

**View Details** on the 8 Pillars card, a row in the [Stock Scanner](#stock-scanner), or a watchlist's 8 Pillars section opens the full analysis for one symbol at `/analysis/analyze/<symbol>`. It shows:

- A summary with **Current Price**, **Market Cap**, **Industry**, and **Data Periods** (how many years of financials were analyzed)
- A price chart
- **8 Pillars Analysis**, with a row per pillar that expands to show its calculation, and the total **Pillars Passed**
- **Financial Statements**
- The **DCF Valuation Calculator**

Use **Refresh** to re-run the analysis and **Add to Holdings** to record a position with the current price filled in.

## DCF Valuation

The valuation calculator estimates a fair value from your own assumptions. It appears as **Stock Valuation Calculator** on the Stock Screener tab and as **DCF Valuation Calculator** on the stock analysis page.

1. Review the **Historical** columns, which show 1-year, 5-year, and 10-year values for ROIC, revenue growth, profit margin, gross profit margin, free cash flow margin, P/E, and P/FCF.
2. Under **My Assumptions**, enter **Bear**, **Base**, and **Bull** values for **Rev. Growth %**, **Profit Margin**, **Free Cash Flow Margin**, **P/E**, **P/FCF**, and **Required Annual Return**.
3. Choose the **Years of Analysis** (5, 10, or 15).
4. Click **Calculate Fair Value**.

The calculator projects revenue and earnings, values the stock with both a P/E multiple and a P/FCF multiple, and averages the two. Each scenario shows a fair value, whether the current price is above or below it, and the **Current Price Return** (the annual return you would get buying at today's price if that scenario plays out).

On the Stock Screener tab, each calculation is saved automatically to **Saved Valuations**. On the stock analysis page, click **Save Valuation** (with optional notes) to keep a calculation. Click a saved valuation to load its assumptions again, search by symbol or notes, or turn on **Show all symbols** to see valuations for other stocks.

!!! warning
    Fair value estimates depend entirely on your assumptions and on historical data that can be incomplete or revised. They are not a recommendation to buy or sell.

## Holdings

The **Holdings** tab tracks long-term positions separately from your trade journal. Open trades are included in the portfolio too, so a stock you still hold from a trade shows up here.

The tab follows the global account filter in the navigation bar. Choose an account there to see only its holdings.

### Adding a Position

1. Click **Add Position** (top right, shown on the Holdings tab).
2. Fill in the form:

| Field | Description |
|---|---|
| **Symbol** | Stock ticker. Common cryptocurrencies (for example BTC, ETH, SOL) are also available and labeled **Crypto**. |
| **Number of Shares** | Fractional quantities are supported |
| **Cost Per Share** | Your purchase price |
| **Purchase Date** | When you bought it |
| **Account (optional)** | Link the holding to a trading account. Only accounts with an account identifier can be linked; the broker is filled in from the account. |
| **Broker or custodian (optional)** | For example, a brokerage name or "Cold storage" |
| **Notes (optional)** | Anything you want to remember |

3. Click **Add Position**.

You can also add a stock from an analysis with **Add to Holdings**.

### Portfolio Overview

The top of the tab shows **Portfolio Value**, **Total Return**, **Dividend Income**, and the number of **Positions**.

The performance chart compares your portfolio with a benchmark (SPY by default; click the benchmark symbol to change it). Pick a period from **This Month** and **Last Month** through **1M**, **3M**, **6M**, **1Y**, **5Y**, **10Y**, **YTD**, and **ALL**. Below the chart you'll see **Return**, **Sharpe Ratio**, **Beta**, **Alpha**, **Volatility**, and **Max Drawdown** for the period. Click **Refresh** to reload prices.

### Allocation and Rebalancing

The **Allocation and Rebalancing** table lists each position with:

| Column | Description |
|---|---|
| **Symbol** | The holding |
| **Value** | Current market value |
| **Actual %** | Share of the portfolio today |
| **Target %** | Your target weight (editable) |
| **Drift** | Actual % minus target % (after targets are scaled to total 100%) |
| **Share Delta** | Shares to buy or sell to reach the target |
| **Trade Value** | Cash cost or proceeds of that change |
| **Actions** | **View** (holding detail) or **View Trades** (for positions from open trades), **Analyze**, and **Delete** |

Enter targets and click **Save all** to store them. If your targets don't add up to 100%, a notice explains how they are scaled, and **Normalize** saves the scaled weights as your new targets. A summary above the table shows whether the suggested trades are **Self-funded** (sells cover buys) or how much extra cash you would need, plus the realized P&L the sells would produce.

The suggestions are advisory only. They are not orders and nothing is sent to a broker.

### Holding Detail

Click **View** on a holding to open its detail page. From there you can:

- **Add Shares** to record another purchase lot
- **Record Dividend** to log a dividend payment
- Open **Web Mentions** to create a news-mention rule for the symbol (see [Watchlists](watchlists.md#web-mentions))
- **Run Analysis** for the 8 Pillars and valuation
- Keep **Position Notes**
- **Delete** the holding

The page lists each purchase lot (with gain or loss) and dividends received, including **Total Dividends Received** and **Yield on Cost**.

### Comparing Accounts

The **Account Comparison** panel lists each account's value, position count, return, and largest drift. Select two or more accounts to compare them side by side, then click **Compare in full** to open the **Compare Accounts** page (`/analysis/compare`). It shows total value, positions, max drift, return, Sharpe, beta, alpha, volatility, and max drawdown for each account, a performance chart against the benchmark, and each account's holdings. Click **Back to all** to clear the selection.

### Portfolio Alerts

Under **Portfolio Alerts**, set **Alert thresholds** for **Drift %** and **Drawdown %**. Holdings that cross a threshold appear under **Active now**. Check **Send drift and drawdown alerts to Notifications** to also get a notification; past notifications are listed under **Recent alerts**. See [Alerts and Notifications](alerts-notifications.md).

### DCA Reminders

Set up configurable recurring **dollar-cost averaging (DCA) reminders** on the Investments page to stay on schedule with periodic contributions. Once configured, recurring DCA reminders are also included in your [Calendar Feed (.ics)](integrations.md#calendar-feed-ics).

### Plaid Investment Accounts

If you link an investment account through Plaid on the [Account & Cashflow](cashflow.md#plaid-connections) page, its positions sync into Holdings automatically and are marked **Plaid** on the holding detail page. Synced lots mirror what the broker reports, so you can't delete those holdings from the Holdings table.

!!! warning "Avoid double counting"
    If you also entered lots by hand for the same holding, the detail page warns that shares may be double-counted. Remove the manual lots once the Plaid sync covers them.

The **Income** tab summarizes dividends, interest, and fees and taxes from Plaid-linked investment accounts by month and by symbol, for **YTD**, **1Y**, or **All**. Without a Plaid investment account it stays empty.

On self-hosted instances Plaid is off until an administrator configures it. See [Account & Cashflow](cashflow.md#plaid-connections).

## Stock Scanner

The **Stock Scanner** tab (**8 Pillars Stock Scanner**) lists Russell 2000 stocks from the latest scan with their pillar results.

- **Filter by Pillars**: click one or more pillar chips (**P/E Ratio**, **ROIC**, **Shares**, **Cash Flow**, **Net Income**, **Revenue**, **Debt/FCF**, **Price/FCF**) to show only stocks that pass all of the selected pillars. Click **Clear filters** to reset.
- **Sort by**: **Pillars Passed**, **Symbol**, **Company**, **Price**, or **Market Cap**.
- Click a row to open its [stock analysis page](#stock-analysis-page).

### Scan Schedule and Freshness

The status line at the top shows when the last scan finished and how many stocks were analyzed. While a scan runs it shows progress instead.

- A full scan runs automatically at 3 AM on the first day of each quarter (January, April, July, October).
- A daily catch-up check at 3:30 AM starts a new scan when there are no results, the latest results are more than about 100 days old, or they were produced by an older version of the 8 Pillars formula.

When the results are out of date, the status line adds a badge:

| Badge | Meaning |
|---|---|
| **Rescan pending** | The last scan is more than a quarter old |
| **Outdated formula, rescan pending** | The 8 Pillars formula changed after the last scan, so its results may not match what a stock's analysis page shows |

In both cases a fresh scan runs at the next daily check. Administrators see a **Trigger Scan** button next to the status line to start a scan immediately.

## Self-Hosting Notes

!!! note "Data sources"
    Fundamentals, quotes, and the 8 Pillars use the server's market data provider: Finnhub by default (`FINNHUB_API_KEY`), or Financial Modeling Prep when `MARKET_DATA_PROVIDER=fmp` and `FMP_API_KEY` are set. Crypto prices come from CoinGecko. Free API tiers have rate limits.

| Setting | Default | Effect |
|---|---|---|
| `ENABLE_STOCK_SCANNER` | `true` | Set to `false` to turn off both the quarterly scan and the daily catch-up check |
| `STOCK_SCANNER_CATCHUP_CRON` | `30 3 * * *` | Schedule for the daily catch-up check |

Background jobs, including the scanner, don't run when `DISABLE_BACKGROUND_JOBS=true`.

## Related

- [Watchlists](watchlists.md)
- [Retirement Planner](retirement.md)
- [Account & Cashflow](cashflow.md)
- [Trading Accounts](accounts.md)
