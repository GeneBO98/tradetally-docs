# Dashboard

The Dashboard provides a comprehensive overview of your trading performance and activity.

## Overview

The Dashboard is your central hub for monitoring:

- Current trading performance
- Open positions with real-time and daily P&L
- Recent trade activity
- Key performance metrics
- Market news and upcoming earnings (Pro)

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

![Dashboard with open positions, the journal card, news, and the daily win rate chart](../assets/images/screenshots/dashboard.png)

The Dashboard respects the global account filter in the navigation bar. When a specific account is selected, a **Viewing:** badge under the page title shows which account the numbers belong to.

## Main Sections

The Dashboard is built from sections you can reorder and hide (see [Customization](#customization)). The default layout shows the following sections, top to bottom.

### Hero Metrics Ribbon

A summary strip for the selected date range:

**Net P&L**:
- Net profit/loss for the selected range
- Small bar chart of recent daily P&L
- Color-coded (green for profit, red for loss)

**Win Rate**, **Profit Factor**, and **Streak**:
- Win rate for the range
- Profit factor with a plain-language rating (Strong, Solid, Marginal, Losing)
- Current streak, plus your longest run of consecutive winning days

**Score**: your Performance Score for the range (see below)

**$ / R Toggle**:
- Switch the ribbon between dollars and R-multiples
- Useful for sharing results without revealing dollar amounts
- Your choice is remembered and synced across devices

**Today strip**: on days you have closed trades, a line under the ribbon shows today's trade count, today's P&L (or R in R mode), and your average number of trades per day.

!!! note "How Dashboard R Is Calculated"
    R-multiples use each trade's own stop loss: `P&L / ((entry - stop) x quantity x multiplier)`. If you use a dollar-based default stop and a trade's current stop no longer defines positive risk (for example, after trailing it through breakeven), the configured dollar amount is used as a fallback so the trade is not dropped. A dollar default never overrides a valid stop stored on the trade.

### Performance Score

The **Score** tile rates the results in the selected range from 0 to 100. It appears once the range has 20 closed trades; until then the tile shows your progress (for example "12/20 trades"). Click the tile to show or hide the breakdown.

![Performance Score expanded to show its six factors](../assets/images/screenshots/performance-score.png)

The score combines six measures. Each is scored from 0 to 100 and weighted into the total:

| Factor | What it measures | Weight |
|--------|------------------|--------|
| **Profit factor** | Gross profit divided by gross loss | 25% |
| **Expectancy** | Average result per trade, in units of your average loss | 20% |
| **Drawdown control** | Net profit divided by your largest drawdown | 20% |
| **Consistency** | Share of trading days that finished positive | 15% |
| **Win rate** | Winning trades as a share of winners and losers | 10% |
| **Risk-adjusted return** | Average trade result divided by how much your results vary | 10% |

Consistency needs at least five trading days with a non-zero result. When a factor has no basis in the range, it is left out and the other weights are scaled up. Every factor is a ratio, so the score does not depend on account size or display currency.

The total falls into one of five bands:

| Score | Band |
|-------|------|
| 80-100 | Strong |
| 65-79 | Solid |
| 50-64 | Developing |
| 35-49 | Fragile |
| 0-34 | Weak |

The score follows the date range, filters, and account filter, so you can compare periods, strategies, or accounts.

### Today's Journal Entries

Shows your journal for today:

- Count of entries written today and the market bias of the latest one
- Your most recent entry, with a link to the journal for the rest. Expand the card to see key levels, watchlist, tags, whether you followed your plan, and lessons learned.
- **New Entry** starts another entry for today and **Edit** opens the latest one
- **View All** opens the journal

When there is no entry yet, click **Start today's entry** for a quick form with **Market Bias** and **Quick Notes**. See [Trading Journal](journal.md) for details.

### AI Insight of the Day (Pro)

A card of short observations about the trades in the current date range and filters: edges, tendencies, discipline, streaks, open positions, news, and upcoming earnings. Insights are built from your trade data and do not need an AI provider. When an AI provider is configured, an insight may be rewritten by it and shows an **AI** badge.

- Use the **Previous insight** and **Next insight** arrows, or the dots under the insight, to move between insights. The card does not rotate on its own.
- Click the refresh button to rebuild the insights.
- Some insights include a link to the related page or trade.

Your saved analysis instructions (Settings > AI & Integrations) are applied when the AI rewrites an insight. See [Analytics](analytics.md#ai-analysis-instructions).

### Equity Curve & Calendar

- **Cumulative P&L** line chart for the selected range
- Calendar heatmap of daily results (see [Calendar](calendar.md) for the full view)

### Open Positions

Real-time tracking of active positions, grouped by symbol.

**Columns (desktop)**:
- Symbol and side
- Shares held and average entry price
- Current price
- Cost (Basic view only)
- Value
- Unrealized P&L (amount and percent)
- Daily P&L
- Range or Stop/Target bar (Range and Stop & target views only)

When a symbol has several open trades, each trade is listed under the position row with a link to its detail page. On smaller screens positions are shown as cards with the same information. The first five positions are shown by default; click **Show all** to expand the list.

**Daily P&L**:
- Price change since the previous close multiplied by your current holdings
- Includes the futures point value or option contract size where applicable
- Shown as `-` when no previous close is available (for example, options priced manually)
- The total row is labeled **Partial** when one or more positions could not be included

**View Toggle**:

Use the **Basic / 52-week range / Stop & target** toggle in the section header to change the indicator shown for each position. Your choice is remembered and synced across devices.

| View | What it shows |
|------|---------------|
| **Basic** | Cost, value, and P&L columns with no indicator bar |
| **52-week range** | A bar from the 52-week low to the 52-week high with markers for your average entry and the current price, captioned "At 52w high", "At 52w low", or the percent below the high |
| **Stop & target** | A bar from your stop to your target with markers for entry and current price, the progress toward the target ("Target reached", "Stop hit", or "% to target"), and the change in value if the stop or target is reached |

The stop and target come from the newest open trade in the position. Positions without a stop or target show "No stop or target set". Range bars are not available for options.

**Option Positions**:
- Option quotes are fetched when an options data source is available
- Otherwise, enter the current premium in the price field to calculate unrealized P&L

**Multi-Currency Positions**:
- Prices and per-trade amounts stay in the instrument's own currency
- Row cost, value, and P&L are converted to your display currency (Settings > General > Analytics Preferences > Display Currency) at current exchange rates
- Totals are converted before they are added together; a position with no available exchange rate is left out and the total is marked partial
- UK listings quoted in pence are converted to pounds before any rate is applied
- Non-US listings that the Finnhub free tier cannot quote are priced from Yahoo Finance

**Real-Time Quotes and Auto-Refresh**:
- When `FINNHUB_API_KEY` is configured, TradeTally streams **real-time prices over the Finnhub WebSocket** during market hours, falling back to periodic polling when needed
- Polling refreshes every 15 seconds during regular market hours and every 30 seconds during pre-market and after-hours
- Paused while the market is closed and while the browser tab is hidden
- A countdown to the next refresh is shown under the page title next to the market status

!!! note "Real-time Data"
    Requires `FINNHUB_API_KEY` configured for live market prices and WebSocket streaming

### Momentum & Risk Signals

- **Momentum**: today's result plus your best and worst streaks
- **Risk Signals**: behavioral analysis of the last 90 days. Pro adds revenge-trade detection, a check on your trade size after wins, and real-time alerts. See [Behavioral Analytics](behavioral-analytics.md).

### Recent Trades & Win Rate

- Timeline of your most recent trades; click any trade to open it
- Win/loss breakdown for the selected range

### Market Risk Indicators

Macro valuation and market stress gauges. A summary line counts the indicators in the red, amber, and green zones, and each tile shows the current reading, its zone, and a short detail. Hover over or click an indicator name to read its definition:

| Indicator | Definition |
|-----------|------------|
| **Shiller CAPE ratio** | The S&P 500 price divided by its average inflation-adjusted annual earnings over the past 10 years |
| **Buffett Indicator** | The total value of US stocks divided by annual US GDP, as a percentage |
| **Tobin's Q** | The market value of companies divided by the estimated cost to replace their assets |
| **Yield curve (10y-2y)** | The 10-year US Treasury yield minus the 2-year yield. A negative spread is an inverted yield curve. |
| **S&P 500 / M2** | The S&P 500 index level divided by the M2 money supply |
| **VIX (volatility)** | Expected S&P 500 volatility over the next 30 days, from options prices |
| **High-yield credit spread** | The extra yield on lower-rated corporate bonds over US Treasuries |

Indicators without current data are not shown. Click **Full breakdown** to open the Market Risk Indicators page (`/market-risk`), which explains each indicator and how to read the zones.

### News & Earnings (Pro)

When you have open positions, news for those symbols and upcoming earnings appear in a right-hand rail beside the main dashboard (below it on mobile). For Pro accounts, the sidebar is shown by default unless you hide it in customize mode.

### Year Wrapped Banner

From December 17 to 31, a banner at the top of the Dashboard announces your Trading Wrapped for the year (using your profile timezone). Click **View Wrapped** to open the interactive year in review with benchmark grades, R-multiple and discipline slides, and a downloadable summary card, or dismiss the banner for the rest of the session. You can also open any year at `/year-wrapped/<year>`. See [Analytics](analytics.md#year-wrapped).

### Onboarding and Sample Trades

New accounts start with a guided onboarding experience tailored to your experience level (showing one banner at a time to keep the layout stable):

- **Automatic timezone detection**: new accounts detect your browser timezone at signup, and existing accounts still set to UTC are offered a one-click prompt to switch to their browser timezone.
- **Opt-in sample trades**: try out the Dashboard and analytics with sample data if you want—sample trades are isolated from real position matching and practice rewards, and TradeTally automatically removes them once you import your first real trades.
- **First-trade analytics explanations and metric spotlights**: highlights key live dashboard metrics based on your trading experience and explains how your first trades feed into analytics.

### Optional Sections

These sections are hidden by default and can be turned on in customize mode:

- **Key Metrics** -- Total P&L, win rate, profit factor, max drawdown, and more
- **Additional Metrics**
- **Win/Loss Doughnut**
- **Daily Win Rate & P/L Ratio Chart**
- **Performance by Symbol & Top Trades** -- per-symbol results plus your best and worst trades
- **Additional Statistics** -- including Sharpe ratio, symbols traded, trading days, and commissions
- **Recent Trades**, **Upcoming Earnings**, and **Trade News** as standalone sections

## Wrap Up Today's Session

Click **Wrap up** in the header to close out the day in about a minute. The Session Wrap-Up dialog shows today's net P&L, win/loss record, win rate, best and worst trades, and lets you record whether you followed your plan, your market read, execution and mindset tags, and one lesson for tomorrow. Saving it creates today's journal entry, or updates it if one exists. See [Session Wrap-Up](journal.md#session-wrap-up).

## Filters and Date Ranges

### Date Range

Click the date range button in the header to choose a period:

- This Month
- Last Month
- All Time (default)
- Last 7 Days
- Last 30 Days
- Year to Date
- Custom Range (shows start and end date inputs)

A dot on the button indicates that a range other than All Time is active. Month presets use your local calendar dates.

### More Filters

Click **Filters** to open the full trade filter panel (symbols, strategies, setups, tags, brokers, instrument types, and more). A badge on the button shows how many filters are active. When you scroll down the page, a thin **sticky filter bar** stays pinned at the top showing active filters as chips, with a **Filters** button that reopens the panel without losing your scroll position. These filters use the same options as the Trades list and [Analytics](analytics.md#filters-and-customization).

### Account Filter

The account filter lives in the navigation bar and applies to every page. See [Trading Accounts](accounts.md).

## Customization

### Section Layout

Click the gear button in the header to enter customize mode:

- Drag sections to reorder them
- Show or hide each section, including the news rail
- Click **Reset** to restore the default layout
- Click the check button to leave customize mode

If every section is hidden, the Dashboard shows a **Dashboard Sections Hidden** notice with **Customize** and **Reset Layout** buttons.

### Metric Preferences

Set in **Settings** > **General** > **Analytics Preferences**:

- Average vs. median statistics
- Breakeven tolerance (see [Analytics](analytics.md#breakeven-tolerance))
- Display currency

## Mobile View

Dashboard is fully responsive:

- Optimized for mobile devices
- Touch-friendly interface
- Open positions shown as cards
- Condensed layout

## Best Practices

### Daily Routine

1. **Morning Check**: Review open positions and overnight changes
2. **During Trading**: Monitor real-time and daily P&L on open positions, and switch to the Stop & target view to see how close each position is to its plan
3. **End of Day**: Click **Wrap up** to review the session and save a journal entry
4. **Weekly Review**: Analyze weekly performance and trends

### Metric Focus

**For Day Traders**:
- Performance Score and its factors
- Win rate
- Profit factor
- Net R for the day
- Real-time P&L tracking

**For Swing Traders**:
- Max drawdown
- Daily P&L on open positions
- Stop & target progress
- 52-week range context

## Performance Tips

### Dashboard Loading

- Limit date range for faster loading
- Use filters to reduce data
- Hide sections you do not use
- Check network connection for real-time data

### Real-time Updates

- Ensure Finnhub API key is configured
- Check rate limits not exceeded
- Verify symbols are valid
- Prices only refresh while the market is open

## Troubleshooting

### Real-time Prices Not Updating

**Causes**:
- API key not configured
- Rate limits exceeded
- Invalid ticker symbols
- Market closed (auto-refresh pauses outside market hours)
- Network connectivity issues

**Solutions**:
- Configure `FINNHUB_API_KEY`
- Wait for rate limit reset
- Verify symbols are correct
- Check internet connection

### Daily P&L Shows "-" or "Partial"

**Causes**:
- No previous close is available for the symbol
- The position is an option priced manually
- No exchange rate is available for a foreign-currency position

**Solutions**:
- Wait for the next quote refresh
- Check that the symbol is valid for your market data provider

### 52-Week Range or Stop & Target Bar Missing

**Causes**:
- The position is an option
- No quote or 52-week data is available yet
- No stop loss or take profit is set on the open trade

**Solutions**:
- Add a stop loss and take profit to the trade
- Wait for the quote to load

### Dashboard Not Loading

**Causes**:
- Too much data for date range
- Backend not responding
- Database connection issues

**Solutions**:
- Reduce date range
- Check backend server status
- Verify database connection
- Clear browser cache

### Incorrect Metrics

**Causes**:
- Filters applied
- Account filter set to a single account
- Account excluded from reports (see [Trading Accounts](accounts.md#archiving-an-account))
- Calculation preference mismatch

**Solutions**:
- Clear all filters
- Refresh dashboard
- Check calculation settings
- Re-import trades if needed

## Next Steps

- [Analytics](analytics.md) - Deep dive into performance
- [Importing Trades](../usage/importing-trades.md) - Add more data
- [Trading Accounts](accounts.md) - Manage brokerage accounts
