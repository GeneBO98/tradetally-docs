# Analytics

Advanced performance analysis and insights for your trading activity.

## Overview

The Analytics page provides deep insights into your trading patterns, helping you identify strengths, weaknesses, and opportunities for improvement.

Navigate to **Metrics** > **Performance** to open the Analytics page.

## Page Layout

Charts and tables are grouped into four tabs:

| Tab | Contents |
|-----|----------|
| **Overview** | Overview stats and detailed stats |
| **By Time** | Performance over time, drawdown, daily volume, day of week, hold time, hour of day, and MAE / MFE analysis |
| **By Symbol & Strategy** | Sector performance, news sentiment correlation (Pro), tag performance, and strategy/setup performance |
| **By Trade Size** | Trade distribution by price, performance by price, performance by volume, and performance by position size |

### R-Multiple Mode

Open the filter panel and turn on **Display Charts in R-Multiples** to show performance in risk units instead of dollar amounts. R-multiples use each trade's stop loss. See the [Dashboard](dashboard.md#hero-metrics-ribbon) for how R is calculated.

## Performance Analysis

### Performance Over Time

Cumulative and period P&L, grouped **Daily**, **Weekly**, or **Monthly**.

### Drawdown Analysis

Track peak-to-trough declines in your equity over the selected period.

### By Hold Time

Analyze performance across different hold durations:

- **< 1 min**
- **1-5 min**
- **5-15 min**
- **15-30 min**
- **30-60 min**
- **1-2 hours**
- **2-4 hours**
- **4-24 hours**
- **1-7 days**
- **1-4 weeks**
- **1+ months**

### By Day of Week

Identify your most profitable trading days:

- Monday through Friday analysis
- P&L per day
- Trade count per day

**Use Cases**:
- Avoid low-performing days
- Focus on high-win-rate days
- Identify weekly patterns
- Optimize trading schedule

### By Time of Day

The **Hour of Day Performance** table breaks down results by the hour each trade was entered (in your timezone setting), so you can compare the open, mid-day, the last hour, and extended-hours trading.

### By Price

**Trade Distribution by Price** and **Performance by Price** group trades by entry price:

- **< $2**
- **$2-4.99**
- **$5-9.99**
- **$10-19.99**
- **$20-49.99**
- **$50-99.99**
- **$100-199.99**
- **$200+**

Entry prices in other currencies are converted to US dollars before bucketing.

### By Volume and Position Size

**Performance by Volume** groups trades by the number of shares or contracts traded, from **2-4** up to **20K+**. **Performance by Position Size** groups trades by position value (entry price x quantity, in US dollars) into dollar ranges sized to your largest positions.

**Insights**:
- Size preferences
- Best size ranges
- Whether results change as size grows

### MAE / MFE Analysis

Maximum adverse excursion (MAE) and maximum favorable excursion (MFE) show how far each trade moved against you and in your favor while it was open:

- **MFE vs. Result** scatter chart with a dashed "Perfect exit" reference line
- **Exit efficiency** and average profit left on the table for winners
- Average heat (MAE) on winning trades
- How far losing trades ran in your favor before closing
- After-trade continuation (how far price kept moving after you exited)

## Sector Analysis

### Sector Performance

Break down performance by sector:

- Total P&L and trade count per sector
- Automatic sector detection via Finnhub
- Symbols are categorized in the background; a progress bar shows how many are categorized, failed, or pending

!!! note "Requirements"
    Requires `FINNHUB_API_KEY` for automatic sector classification

## Tag and Strategy Performance

- **Tag Performance** -- results for each tag you use
- **Strategy/Setup Performance** -- results for each strategy and setup

Use these tables to compare setups and confirm which ones actually produce your edge.

## AI Analysis

### AI Assistant

Click **AI Assistant** in the page header to open an AI conversation about the trades matching your current filters. Start an analysis, then ask follow-up questions in the same session. Click **New Analysis** to start over.

The Dashboard's **AI Insight of the Day** uses the same AI provider. See [Dashboard](dashboard.md#ai-insight-of-the-day).

### AI Analysis Instructions

You can personalize every AI review in **Settings** > **AI & Integrations** > **Analysis instructions**:

1. Describe your chart colors, trading rules, or the areas you want the AI to focus on (up to 6,000 characters). For example: "Yellow lines indicate support; purple lines indicate resistance. Focus on entry timing and whether I followed my plan."
2. Click **Save instructions**

Saved instructions are applied to new trade reviews, performance analyses, AI insights, and their follow-up conversations. The standard analysis structure and your trade data remain part of every review. Click **Clear instructions** to remove them.

!!! note "Chart Screenshots"
    When you analyze an individual trade with Google Gemini, OpenAI, or Anthropic Claude, up to five recent screenshots attached to the trade are sent to the provider for visual analysis. Chart legends in your instructions only describe markings that are visible in those images.

### Setup Requirements

Configure an AI provider in **Settings** > **AI & Integrations**. Supported providers:

- Google Gemini
- Anthropic Claude
- OpenAI
- DeepSeek
- Kimi
- OpenAI Codex CLI and Claude CLI (native self-hosted installs only; the CLI must be installed and signed in for the account running the backend, and is not included in the Docker image)
- Ollama
- LM Studio
- Perplexity AI
- Custom (OpenAI-compatible)

## Filters and Customization

### Filters

Click **Filters** at the top of the page to expand the filter panel. You can combine:

- Time period
- Symbols
- Strategies and setups
- Status (open or closed)
- Side (long/short)
- Instrument types and option types
- Tags
- Price, quantity, and P&L ranges
- Hold time
- Market session (pre-market, market, post-market)
- Day of week
- Sectors
- News
- Brokers
- P&L type
- Quality grade

A badge on the **Filters** button shows how many filters are active.

**Time Period Options**:

- Today
- This Month
- Last Month
- Custom Range
- Last 7 Days
- Last 30 Days
- Last 90 Days
- Year to Date
- Last Year
- All Time

**This Month** and **Last Month** cover full calendar months using your local dates. When you return to the page later, a saved month preset is recalculated, so "This Month" always means the current month.

The global account filter in the navigation bar also applies to all analytics. Trades from accounts with **Include in reports** turned off (including archived accounts) are left out. See [Trading Accounts](accounts.md#archiving-an-account).

### Chart Layout

- **Reorder Charts** -- drag chart sections into the order you prefer, then click **Done**
- **Chart Visibility & Size** -- show or hide each stat block, chart, and table, and switch charts between **Full Width** and **Half Width**
- **Reset to Default** -- restore the default layout

### Metric Preferences

Customize calculations in **Settings** > **General** > **Analytics Preferences**:

- **Average vs. Median**: Choose statistical method
- **Breakeven Tolerance**: How close to zero a trade must be to count as breakeven (see below)
- **Display Currency**: Convert trade amounts to your display currency when an exchange rate is available

### Breakeven Tolerance

Trades that finish close to zero can be counted as breakeven instead of wins or losses. Choose the unit with the **Ticks / Dollars** toggle:

**Ticks** (default):
- Trades whose gross P&L falls within this many ticks of zero are breakeven
- Applies to instruments with a tick size and point value, such as futures
- **Per-Instrument Overrides** let you set a different tolerance per underlying symbol (for example, 2 ticks on ES but 5 on NQ). Instruments not listed use the default.

**Dollars**:
- Trades whose gross P&L falls within plus or minus this dollar amount are breakeven
- Applies to stocks, options, futures, and combined multi-leg positions

In both modes, commissions and fees are ignored, and a value of 0 counts only exact breakeven trades. Breakeven trades are excluded from win and loss counts across the dashboard, analytics, and trade management statistics.

## Allocation Report

If you use the optional trade allocations feature, the **Allocation report** (`/metrics/allocations`) shows proportional results for each allocation group. Normal analytics are unchanged by allocations. See [Trading Accounts](accounts.md#trade-allocations-optional).

## Best Practices

### Regular Analysis

Establish routine:

- **Daily**: Quick dashboard review
- **Weekly**: Detailed performance analysis
- **Monthly**: Deep dive with the AI Assistant, using the **This Month** or **Last Month** period
- **Quarterly**: Strategy review and adjustments

### Focus Areas

**For New Traders**:
- Win rate improvement
- Risk management
- Consistency building
- Psychology awareness

**For Experienced Traders**:
- Fine-tuning strategies
- Sector optimization
- Risk-adjusted returns
- Exit efficiency (MAE / MFE)

### Action Steps

After analysis:

1. Identify top 3 improvement areas
2. Set specific, measurable goals
3. Implement changes systematically
4. Track progress over time
5. Review and adjust regularly

## Related Analytics Features

TradeTally offers several specialized analytics modules beyond the core analytics page:

### Behavioral Analytics (Pro)

Deep pattern detection for trading psychology, including revenge trading, overconfidence, loss aversion analysis, and a session activity timeline. See the dedicated [Behavioral Analytics](behavioral-analytics.md) page.

### Monthly Performance

Month-by-month breakdown of trading results with comparison tools and trend identification.

### Year Wrapped

Annual summary of your trading year, including top trades, achievements earned, and key statistics. Available at the end of each calendar year.

### Gamification & Achievements

Track milestones and compete with peers through the XP-based achievement system and leaderboards. See the dedicated [Leaderboards & Achievements](leaderboards.md) page.

!!! note "Requirements"
    Enable with `ENABLE_GAMIFICATION=true` in backend `.env`

## Troubleshooting

### Sector Data Not Loading

**Causes**:
- Finnhub API not configured
- Rate limits exceeded
- Symbols not recognized

**Solutions**:
- Configure `FINNHUB_API_KEY`
- Wait for rate limit reset
- Verify symbol validity

### AI Analysis Not Working

**Causes**:
- AI provider not configured
- API key invalid
- Insufficient trade data

**Solutions**:
- Configure AI provider in **Settings** > **AI & Integrations**
- Verify API key is correct
- Import more trades for analysis

### Charts Not Displaying

**Causes**:
- No data for selected period
- Filters too restrictive
- Chart hidden in **Chart Visibility & Size**
- Browser compatibility

**Solutions**:
- Expand date range
- Clear filters
- Re-enable the chart or click **Reset to Default**
- Try different browser
- Check browser console

### Statistics Differ from Expectations

**Causes**:
- An account is excluded from reports or archived
- Breakeven tolerance is counting near-zero trades as breakeven

**Solutions**:
- Check **Include in reports** on the [Trading Accounts](accounts.md) page
- Review **Breakeven Tolerance** in Settings

## Next Steps

- [Dashboard](dashboard.md) - Overview of performance
- [Behavioral Analytics](behavioral-analytics.md) - Psychology and pattern detection
- [Playbooks](playbooks.md) - Structured trading setups and adherence reviews
- [Trading Journal](journal.md) - Daily journaling and reflection
- [Calendar](calendar.md) - Visual trade calendar with P&L heatmap
- [API Configuration](../getting-started/api-keys.md) - Enable advanced features
