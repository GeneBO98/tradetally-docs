# Analytics

Advanced performance analysis and insights for your trading activity.

## Overview

The Analytics page provides deep insights into your trading patterns, helping you identify strengths, weaknesses, and opportunities for improvement.

Navigate to **Reports** > **Performance** to open the Analytics page.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

![Analytics page with the Overview tab open](../assets/images/screenshots/analytics.png)

## Page Layout

Charts and tables are grouped into four tabs:

| Tab | Contents |
|-----|----------|
| **Overview** | Overview stats, detailed stats, Monte Carlo Equity & Risk-of-Ruin Simulation (Pro), and a link to the What-If Discipline Simulator (Pro) |
| **By Time** | Performance over time, drawdown, daily volume, day of week (Pro), hold time, hour of day (Pro), and MAE / MFE analysis (Pro) |
| **By Symbol & Strategy** | Sector performance (Pro), news sentiment correlation (Pro), tag performance, and strategy/setup performance (Pro) |
| **By Trade Size** | Trade distribution by price, performance by price, performance by volume, and performance by position size |

On free tradetally.io accounts, sections marked Pro show a short description of the feature in place of the chart.

### R-Multiple Mode

Turn on **Show charts in R-multiples** in the toolbar under the **Filters** card to show performance in risk units instead of dollar amounts. R-multiples use each trade's stop loss. See the [Dashboard](dashboard.md#hero-metrics-ribbon) for how R is calculated.

## Performance Analysis

### Performance Over Time

Cumulative and period P&L, grouped **Daily**, **Weekly**, or **Monthly** by each trade's local exit day so Performance totals match the Dashboard.

### Drawdown Analysis

Track peak-to-trough declines in your equity over the selected period. In R-multiple mode the drawdown is measured in R and uses only trades that have a stop loss. If no trade in the range has one, the chart says so instead of drawing empty axes.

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

### By Day of Week (Pro)

Identify your most profitable trading days:

- Monday through Friday analysis
- P&L per day
- Trade count per day

**Use Cases**:
- Avoid low-performing days
- Focus on high-win-rate days
- Identify weekly patterns
- Optimize trading schedule

### By Time of Day (Pro)

The **Hour of Day Performance** card breaks down results by the hour each trade was entered (in your timezone setting), so you can compare the open, mid-day, the last hour, and extended-hours trading. Use the segmented selector at the top of the card to switch between six views (your choice is remembered in your browser, and all views follow **Show charts in R-multiples**):

| View | What it shows |
|------|---------------|
| **P&L** | Summary cards for your **Worst hours** and **Best hours** (including what your net P&L or R would be without your worst hours) and a horizontal bar chart of total P&L or R by hour |
| **Win rate** | **Best win rate** and **Lowest win rate** hours ranked with Wilson score intervals (so an hour with only a few trades cannot top the list on a lucky streak), break-even win rate checks, and a bar chart with an overall win-rate reference line |
| **Activity** | **Busiest hours** summary cards showing share of total trades and a stacked bar chart of wins, losses, and breakeven trades per hour |
| **Focus** | Statistical assessment highlighting hours that make money consistently rather than by luck, grouped into **Focus**, **Promising**, and **Made money, but it could be luck**, plus a ranked bar chart |
| **Avoid** | Statistical assessment highlighting hours that lose money consistently rather than by bad luck, grouped into **Avoid** (with total cost and net P&L or R without them), **Caution**, and **Lost money, but could be bad luck**, plus a ranked bar chart |
| **Details** | Sortable table for every hour showing Trades, Breakeven (when present), Win rate (incl. and excl. BE), Avg win, Avg loss, **Win ÷ loss**, **Break-even win rate** (with pass/fail badge), Total P&L/R, Average/Median P&L/R, and **Without 2 best trades** |

On **Focus** and **Avoid**, click **How this works** to read the statistical method (bootstrap resampling, 20% trimmed mean, Benjamini–Hochberg false discovery rate, and split-half stability check). Hours with fewer than the minimum sample of trades (or trades with a stop loss in R mode) are not judged.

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

### MAE / MFE Analysis (Pro)

Maximum adverse excursion (MAE) and maximum favorable excursion (MFE) show how far each trade moved against you and in your favor while it was open:

- **MFE vs. Result** scatter chart with a dashed "Perfect exit" reference line
- **MAE Distribution: Winners** (how much heat your winning trades took)
- **Exit efficiency** and average profit left on the table for winners
- How far losing trades ran in your favor before closing
- After-trade continuation (how far price kept moving after you exited, within the configured post-exit window)

Options above the charts:

| Option | What it does |
|--------|--------------|
| Currency code (for example USD) / **Points** / **R-Multiples** | Show values in your display currency, in futures points, or in R. Points are available only when every trade shown is a futures trade with a quantity and point value. R needs a stop loss on the trades. |
| **Hide outliers** | Leave out trades whose MAE, MFE, or result is orders of magnitude beyond the rest (often bad data) from the stats and charts. A note lists the hidden symbols, with a **Show all** link. |
| **Log scale** | Compress large values so small and very large moves are readable on the same chart |

Click **How to read this** for an explanation of each measurement. MAE and MFE come from values you enter on a trade or are calculated for closed trades when market data is available.

## Sector Analysis

### Sector Performance (Pro)

Break down performance by sector:

- Total P&L and trade count per sector
- Automatic sector detection via Finnhub
- Symbols are categorized in the background; a progress bar shows how many are categorized, failed, or pending

!!! note "Requirements"
    Requires `FINNHUB_API_KEY` for automatic sector classification

## Tag and Strategy Performance

- **Tag Performance** -- results for each tag you use
- **Strategy/Setup Performance** (Pro) -- results for each strategy and setup

Use these tables to compare setups and confirm which ones actually produce your edge.

## What-If Discipline Simulator (Pro)

The What-If simulator has been unified into the **What-If Simulator** tab on **Reports** > **Behavioral** so every rule runs through a single engine (daily loss limits, max trades per day, entry cutoffs, post-loss rules, MAE-aware stop checks, broken-playbook/tag filters, AI pattern summaries, and the Strategy Builder). The **Overview** tab keeps a direct link to it in place so custom chart layouts keep their order. See [What-If Discipline Simulator](behavioral-analytics.md#what-if-discipline-simulator-pro).

## Monte Carlo Equity & Risk-of-Ruin Simulation (Pro)

The collapsible **Monte Carlo** card on the Overview tab resamples your filtered closed-trade P&L into simulated equity paths so you can see the range of outcomes your edge can produce—not just the one sequence that happened.

- **Outcome percentiles**: shows the distribution of simulated ending equity paths across percentiles.
- **Risk of ruin**: estimates the probability of hitting drawdown/ruin thresholds, including tighter ruin levels and an explanation when your starting buffer makes ruin unlikely.
- **Position size ladder and size multiplier**: test how scaling your position size up or down changes your risk of ruin.
- **Follows page filters**: simulations run on the trades matching your active filters and account filter, so you can test a single strategy, symbol, or time period.

## AI Analysis

### AI Assistant (Pro)

Click **AI Assistant** in the toolbar to open an AI conversation about the trades matching your current filters. Start an analysis, then ask follow-up questions in the same session. Click **New Analysis** to start over. For questions beyond the current filters, such as a stock you hold, use [AI Chat](ai-chat.md).

The Dashboard's **AI Insight of the Day** can also use your AI provider. See [Dashboard](dashboard.md#ai-insight-of-the-day-pro).

### AI Analysis Instructions

You can personalize every AI review in **Settings** > **AI & Integrations** > **Analysis instructions**:

1. Describe your chart colors, trading rules, or the areas you want the AI to focus on (up to 6,000 characters). For example: "Yellow lines indicate support; purple lines indicate resistance. Focus on entry timing and whether I followed my plan."
2. Click **Save instructions**

Saved instructions are applied to new trade reviews, performance analyses, AI insights, and their follow-up conversations. The standard analysis structure and your trade data remain part of every review. Click **Clear instructions** to remove them.

!!! note "Chart Screenshots"
    When you analyze an individual trade, up to five recent screenshots attached to the trade can be sent to your AI provider for visual analysis—including Google Gemini, OpenAI, Anthropic Claude, and self-hosted or custom OpenAI-compatible vision providers (such as Ollama or LM Studio). Chart legends in your instructions only describe markings that are visible in those images.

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
- Playbook review status (reviewed / not reviewed)

A badge on the **Filters** button shows how many filters are active. When you scroll past the filter panel, a thin **sticky filter bar** stays pinned to the top of the page showing active filters as chips, with a **Filters** button that opens the panel without losing your scroll position. The price, quantity, P&L, hold time, market session, day of week, option type, sector, news, broker, P&L type, quality grade, and playbook review filters are the Advanced Filters (Pro); see [Trades](trades.md#filters).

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

The toolbar under the **Filters** card has the layout controls:

- **Reorder Charts** -- drag chart sections into the order you prefer, then click **Done**. While reordering, **Reset to Default** restores the default order.
- **Show/Hide Charts** -- opens the **Chart Visibility & Size** dialog, where you show or hide each stat block, chart, and table, switch charts between **Full Width** and **Half Width**, or click **Reset to Defaults**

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

## Trade Management (Pro)

**Reports** > **Trade Management** analyzes how well you executed and managed trades, measured in R. It uses the same **Filters** panel as the Performance page.

### R-Multiple Performance

A cumulative chart of your filtered trades with three lines and summary figures:

- **Actual R (Net)**: the R you actually achieved, after commissions and fees
- **Target R (Net)**: the R you planned for, based on which level was hit first
- **Management R**: actual R minus planned R, which shows whether your management added or gave back R
- **R Left on Table**: target R minus actual R, for trades that have a take profit

Only trades with a stop loss are included. See the R calculation rules in the [Dashboard](dashboard.md#hero-metrics-ribbon) note.

### Individual Trade Analysis

Pick a closed trade under **Select a Trade to Analyze** to see:

- A candlestick chart with your entry, exit, stop, and targets (not shown for grouped multi-leg positions or unsupported instruments)
- **R-Multiple Analysis**: actual R against target R, and the R comparison
- **Trade Summary**: entry and exit, quantity, risk amount, risk:reward, actual and target P&L, and the **Trade Management Impact**. You can edit the stop loss and take profit here.
- Which level was hit first (take profit or stop loss). It is worked out from chart data when available, and you can set it manually.
- Any TradingView charts attached to the trade

If a trade has no stop loss, a form asks for one before the analysis runs. You can set a single take profit or **Multiple Targets**, use the **Quick set stop loss** buttons (1%, 2%, 3%, or 5% risk), and click **Save & Analyze**.

## Monthly Performance

**Reports** > **Monthly** shows one year at a time:

- Year totals: total P&L (or total R), total trades, win rate, best trade, and worst trade
- A month-by-month chart of P&L and win rate
- A **Month-by-Month Breakdown** table with trades, wins, losses, breakeven, win rate, total and average P&L, average win and loss, average and total R, and trading days

Choose the **Year**, filter by **Tags** or **Strategy / Setup**, and click **Show R** to switch the figures to R-multiples.

## Allocation Report

If you use the optional trade allocations feature, the **Allocation report** (`/metrics/allocations`) shows proportional results for each allocation group. Normal analytics are unchanged by allocations. See [Trading Accounts](accounts.md#trade-allocations-optional).

## Best Practices

### Regular Analysis

Establish routine:

- **Daily**: Quick dashboard review
- **Weekly**: Detailed performance analysis
- **Monthly**: Review **Reports** > **Monthly**, then go deeper with the AI Assistant using the **This Month** or **Last Month** period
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

Plain-language habit analysis and pattern detection for trading psychology, including revenge trading, trade size and results after winning streaks, holding losers too long, early exits, the What-If Discipline Simulator, and the Session Activity Timeline. See the dedicated [Behavioral Analytics](behavioral-analytics.md) page.

### Year Wrapped

An interactive year-in-review of your trading, upgraded with FX-normalized results in your display currency, user-timezone patterns, and breakeven-aware streaks. It covers profit factor, payoff ratio, drawdown, fees, R-multiples, long/short breakdown, instrument mix, journaling, discipline, quality grades, and achievements—grading each metric against trading benchmarks and your prior year to highlight strengths and focus areas.

- Interactive slides with animated count-ups, tilt cards, tap-to-reveal best trade, autoplay with pause, confetti, and a calm reduced-motion mode
- Dedicated **R-Multiple** and **Discipline** slides, a summary of strengths and focus areas, a **downloadable summary card**, and a **year switcher**
- Optional **Year Wrapped announcement email** (opt-in when SMTP is configured)

From December 17 to 31 a banner on the [Dashboard](dashboard.md#year-wrapped-banner) opens it. You can open any year at `/year-wrapped/<year>`.

### Gamification & Achievements

Track milestones and compete with peers through the XP-based achievement system and leaderboards. See the dedicated [Leaderboards & Achievements](leaderboards.md) page.

!!! note "Self-hosted"
    Gamification is on by default. Set `ENABLE_GAMIFICATION=false` in `.env` to turn it off.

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
