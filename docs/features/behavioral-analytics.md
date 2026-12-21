# Behavioral Analytics

Identify destructive trading patterns, understand your psychological tendencies, and improve decision-making with data-driven behavioral insights.

## Overview

Behavioral Analytics **(Pro)** examines your completed trades to detect harmful psychological patterns such as revenge trading, overconfidence, loss aversion, and emotional decision-making. Rather than relying on self-reporting, TradeTally automatically analyzes your trade history to surface patterns you might not notice on your own.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Navigate to **Reports** > **Behavioral** to open the behavioral analytics dashboard.

![Behavioral Analytics Overview tab](../assets/images/screenshots/behavioral.png)

The page is organized into four tabs:

- **Overview** -- active alerts, summary cards, behavioral insights with an overall risk score, and your trading personality
- **What-If Simulator** -- the [What-If Discipline Simulator](#what-if-discipline-simulator-pro), AI pattern summary, and Strategy Builder
- **Patterns** -- revenge trading, the [Session Activity Timeline](#session-activity-timeline), loss aversion, [missed profit opportunities](#missed-profit-opportunities), and overconfidence
- **Settings** -- [detection settings](#behavioral-settings) and a risk level legend

Use the filter panel at the top to limit the analysis to a date range (including **This Month** and **Last Month** presets), symbols, and other trade filters. When you scroll down, a thin **sticky filter bar** keeps active filter chips and the **Filters** button accessible. The global account filter in the navigation bar also applies.

Money amounts are shown in your display currency (Settings > General > Analytics Preferences > **Display Currency**). Prices stay in each instrument's own currency, as they do on the trade pages.

## Behavioral Patterns Detected

TradeTally's detection engine runs across four primary behavioral categories. Each pattern is scored by severity (low, medium, high) and confidence level.

### Revenge Trading

Revenge trading occurs when a trader enters new positions impulsively after a significant loss, attempting to recover the money quickly. TradeTally detects this by analyzing:

- **Trigger events** -- losses that are large relative to your estimated account size (the threshold depends on your [detection sensitivity](#behavioral-settings))
- **Follow-up trades** -- positions opened within a short window after the loss (for example, at Medium sensitivity, two hours for the same symbol and one hour for a different symbol)
- **Position size escalation** -- whether the follow-up trades used larger monetary amounts compared to normal activity
- **Time proximity** -- how quickly after a loss the next trade was entered

When a revenge trading event is detected, the system records the trigger loss, all associated revenge trades, the cumulative P&L of those trades, and a recommended cooling-off period.

### Overconfidence

Overconfidence analysis looks for patterns where a streak of winning trades leads to riskier behavior. The system evaluates:

- Position size volatility after winning streaks
- Whether position sizes increase disproportionately following wins
- The performance of trades taken during overconfident periods versus baseline performance

### Loss Aversion

Loss aversion detection identifies situations where traders hold losing positions too long while cutting winners short. The analysis includes:

- Average hold time for winning trades versus losing trades
- Distribution of trade durations by outcome
- Whether exit timing correlates with the magnitude of unrealized losses
- Comparison of actual exits against optimal exit points (when Finnhub API data is available)

### Emotional Trading

The system also tracks broader emotional trading indicators by correlating trade outcomes with:

- Time of day patterns (trading outside of optimal hours)
- Frequency of trades in short windows (overtrading)
- Pattern deviations from your established trading personality

## Active Alerts

When the system identifies a behavioral pattern, it creates an alert shown under **Active Alerts** at the top of the **Overview** tab. Alerts are categorized into three levels:

| Alert Type | Description |
|---|---|
| **Warning** | A recognized pattern has been detected, such as a recent revenge trade sequence |
| **Recommendation** | A suggestion to adjust behavior, such as taking a break after consecutive losses |
| **Blocking** | A high-severity alert indicating dangerous behavior that may warrant stopping for the day |

Click **Acknowledge** to dismiss an alert from the list.

## What-If Discipline Simulator (Pro)

The **What-If Simulator** tab replays your filtered trade history through a unified discipline engine so you can measure what specific risk and habit rules would have changed.

The full **Filters** panel applies on this tab as well, so you can scope replays by date range, accounts, symbol, strategies, setups, tags, brokers, side, instrument types, market sessions, days of week, P&L/price/quantity bounds, quality grades, hold time, and playbook review status. Active filter chips stay visible in the sticky filter bar as you scroll, and the simulator requires at least **5 closed trades** matching your current filters to run a replay.

### Rules and Diagnostics

Each rule shows its individual impact row alongside the combined simulation:

- **Daily loss limit** and **Max trades per day**: stop trading for the day after reaching a loss threshold or trade count.
- **Post-loss and big-win rules**: test cooling-off rules after closed losses or big wins, including comparing **same-ticker re-entries** against **switching symbols** after a loss.
- **MAE-aware stop reality check**: checks whether a simulated stop loss would have been hit intraday using each trade's maximum adverse excursion (MAE).
- **Entry cutoff**: skip trades entered at or after a chosen time of day in your profile timezone (in half-hour steps).
- **Skip tagged trades** and **Skip broken-playbook trades**: remove trades with a chosen mistake tag or reviewed trades where you broke your [playbook](playbooks.md).
- **Hindsight picks** (**Skip Worst Symbol** and **Skip Worst Hour**): clearly labeled as hindsight picks (never counted as the top rule or included in best-plan search) to highlight concentrated leaks.

The simulator adapts to your trading profile and includes session bands and post-loss diagnostics.

### AI Pattern Summary

Click to generate an **AI Pattern Summary** of the findings that pass TradeTally's evidence check:

- Summarizes the exact slice of trades matching your active trade filters for the displayed replay (excluding rule toggles), so filtering by setup, symbol, tag, or session focuses both the replay and the AI summary.
- Only statistically supported (weak and strong) findings are sent to the model, in your display currency, linked to the rule or table that tests each one.
- Every AI reading is verified before display—numbers not present in the finding, guesses about motives, or claims of certainty are filtered out.
- Summaries are generated only on click (never on page load) and cached for 30 days. Own-provider and self-hosted requests are free; failed or empty calls are never charged.

### Strategy Builder, Library, and Sharing

Inside the **What-If Simulator** tab, you can also build, save, share, and replay custom rule strategies against your journal trades:

- **Strategy Builder**: combine entry, exit, and discipline rules into a reusable strategy definition.
- **Strategy Library**: save strategies to re-run against any combination of trade filters (date ranges, symbols, setups, tags, sessions, or accounts).
- **Import and share**: export or import strategies as JSON so you can back up or share rule sets with other traders (exported files include only rule settings, never account or trade data).

## Session Activity Timeline

The **Session activity timeline** on the **Patterns** tab is a review tool for a single trading session. It shows when your entries clustered, especially around losses, and compares that activity with your own recent sessions.

### Choosing a Session

- The most recent session with entries in the selected date range is shown by default
- Use **Previous** and **Next** to step through sessions that had entries
- Click the date to open a calendar. Dots mark sessions with entries; amber dots mark sessions with higher-than-typical activity after a loss

Sessions are grouped by calendar day in your timezone setting.

### Reading the Chart

- Each bar is the number of entries in a 15-minute block, read left to right
- Red dots mark losing trades
- Orange bars show entries made within 30 minutes after a loss
- A gray band and line show your typical range for that clock time

A summary above the chart states how many entries you made, how many came within 30 minutes after a loss, and how many 15-minute blocks were busier than your typical range. The timeline describes activity, not intent, and the typical range is not a recommended limit.

### Typical Range

The typical range is the middle 50% of your entry counts for each 15-minute block, calculated from your previous 20 active sessions within the last 90 days. At least **10 prior active sessions** are needed before the comparison is shown; until then the view is descriptive only.

### Loss Markers and Entries

- **Loss markers and follow-up activity** lists each losing trade in the session with its time, symbol, P&L, and how much entry activity followed it
- **Show entries in this session** expands a list of every entry, marking those made within 30 minutes after a loss

Click any symbol to open that trade.

!!! tip "Using the Timeline"
    Step back through the sessions marked with amber dots. If the busy blocks consistently follow a loss, consider a fixed pause after losing trades before taking the next entry.

## Missed Profit Opportunities

The **Top Missed Profit Opportunities** card on the **Patterns** tab lists trades where you exited early and price kept moving in your favor. Click **Find Early Exit Trades** to run the analysis. The card shows:

- **Trades Analyzed**, **Trades Exited Too Early**, **Total Missed Profit**, and **Avg Missed %**
- A ranked list of trades with the peak price after your exit, the potential profit, an exit quality score, and a better entry price where one can be found
- A recommendation for each trade

The analysis needs market data for the period after each exit.

## Analyze Historical Trades

Click the **Analyze Historical Trades** button to run a full scan of your completed trade history. This process:

1. Clears any previously detected patterns for the selected date range
2. Scans all completed trades ordered by entry time
3. Identifies significant losses that could serve as revenge-trade triggers
4. Detects follow-up trades within the two-hour revenge window
5. Scores overconfidence episodes based on position size changes after win streaks
6. Evaluates loss aversion by comparing hold times across winners and losers

!!! tip "Re-run After Importing Trades"
    After importing a new batch of historical trades, run the historical analysis again to ensure all patterns are detected across the full dataset.

## Trading Personality Profiling

The personality profiling section classifies your trading style based on actual behavior. A minimum of **20 completed trades** is required before a profile can be generated. The system scores your trading across four personality archetypes:

- **Scalper** -- short hold times, high frequency, small per-trade gains
- **Momentum** -- trades aligned with trend direction, moderate hold times
- **Mean Reversion** -- entries against prevailing moves, targeting reversals
- **Swing** -- longer hold times, larger per-trade targets

Each archetype receives a percentage score, and you can click any archetype to view the trades that matched that strategy pattern. A confidence rating and overall performance score are displayed alongside the primary personality classification.

## Health Analytics (Pro)

Navigate to **Reports** > **Health** to open the Health Analytics dashboard. It correlates health metrics with trading performance across four indicators:

- **Avg Heart Rate** -- average heart rate in BPM
- **Avg Sleep Score** -- sleep quality score out of 100
- **Avg Sleep Hours** -- hours of sleep per night
- **Avg Stress Level** -- a calculated stress percentage

Each indicator is compared with the previous period. The **Performance by Health Condition** table breaks down your trading results (trade count, win rate, average P&L, total P&L) across different health states. Click **Sync Health to Trades** to match health data to your trades.

When syncing health to trades, each trade is stamped with the heart rate reading closest to its entry time (within 10 minutes either side), along with that day's sleep hours and sleep score. A per-trade stress level is derived from the entry-time heart rate combined with sleep quality.

!!! note "Health Data Sources"
    Health data (sleep, recovery, and heart-rate readings) can be synced automatically from **Oura** or **WHOOP** on the [Integrations](integrations.md#health-and-wearable-syncs-oura-and-whoop) page, or submitted through TradeTally's health API (for example from Apple Health). The dashboard analyzes the last 90 days by default.

!!! note "Heart Rate Precision"
    Heart rate readings come from your device's background sampling. Apple Watch, for example, records at most one background reading per 5-minute window and only while you are still, so a trade may occasionally have no reading close enough to match. Readings taken during workouts are much more frequent.

The **Personalized Health Insights** section lists recommendations based on correlations between your health data and trading performance, written by your AI provider when one is configured. Each insight shows a confidence score and may be marked **Actionable**. Click **Refresh Insights** to rebuild them.

## Partial Exit Analytics (Pro)

Navigate to **Reports** > **Partial Exits** to analyze how your scaling-out strategy performs. Only trades with two or more exit executions are included.

The page shows:

- **Trades Analyzed** -- number of trades with partial exits
- **Max Partial Levels** -- the highest number of partial exits found on a trade
- **Partial Indices** -- the number of distinct exit levels being tracked

Use **Min Partials**, **Max Partials**, and **Min Eligible Trades** to narrow the analysis. The table shows results for each partial exit (first exit, second exit, and so on), including:

- **Abs. Hit %**: trades where this partial was profitable, out of all trades analyzed
- **Cond. Hit %**: trades where this partial was profitable, given the previous partial was also profitable
- R and average stop loss columns, shown as "--" for trades without a stop loss

## Monthly Performance and Year Wrapped

Month-by-month results are on **Reports** > **Monthly**. See [Analytics](analytics.md#monthly-performance).

Year Wrapped is an interactive year-in-review of your trading with benchmark grades, R-multiple and discipline slides, and a downloadable summary card. It is opened from a banner on the [Dashboard](dashboard.md#year-wrapped-banner) from December 17 to 31, or directly at `/year-wrapped/<year>`. It needs at least one completed trade in that year. See [Analytics](analytics.md#year-wrapped).

## Behavioral Settings

The **Settings** tab holds the detection settings. Changes save as you make them.

| Setting | What it does |
|---------|--------------|
| **Revenge Trading Detection** | Turn revenge trading detection on or off |
| **Detection Sensitivity** | How large a loss must be, relative to your account, to count as a trigger: **Low** (5% or more), **Medium** (3% or more, the default), or **High** (1% or more). Changing it reloads the analysis. |
| **Cooling Period** | The recommended break after a loss, in minutes (0 to 1440, default 30) |

The tab also explains the risk levels (high, medium, low) used in the analysis, and the difference between loss aversion analysis and missed profit opportunities.

## Next Steps

- [Analytics](analytics.md) - Performance charts and the What-If Mistake Simulator
- [Trading Journal](journal.md) - Record mindset and lessons with each session
- [Playbooks](playbooks.md) - Grade trades against your rules
