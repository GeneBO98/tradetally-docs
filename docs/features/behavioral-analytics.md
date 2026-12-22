# Behavioral Analytics

Identify destructive trading patterns, understand your psychological tendencies, and improve decision-making with data-driven behavioral insights.

## Overview

Behavioral Analytics **(Pro)** examines your completed trades to surface costly trading habits—such as jumping back in after losses, holding losers too long, increasing size or performing worse after winning streaks, and cutting winners early. Rather than relying on self-reporting, TradeTally measures your actual trade history and avoids calling differences habits when they could just be chance.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Navigate to **Reports** > **Behavioral** to open the behavioral analytics dashboard.

![Behavioral Analytics Overview tab](../assets/images/screenshots/behavioral.png)

The page is organized into four tabs:

- **Overview** -- active alerts, revenge trade summary and statistics, behavioral insights with an overall risk score, and your trading personality
- **What-If Simulator** -- the [What-If Discipline Simulator](#what-if-discipline-simulator-pro), AI pattern summary, and Strategy Builder
- **Patterns** -- a plain-language summary of what you win and lose, four habit checks sorted worst first (including the after-wins check and early-exit check), and the on-demand [Session Activity Timeline](#session-activity-timeline)
- **Settings** -- [detection settings](#behavioral-settings) and a risk level legend

Use the filter panel at the top to limit the analysis to a date range (including **This Month** and **Last Month** presets), symbols, and other trade filters. When you scroll down, a thin **sticky filter bar** keeps active filter chips and the **Filters** button accessible. The global account filter in the navigation bar also applies.

Money amounts are shown in your display currency (Settings > General > Analytics Preferences > **Display Currency**). Prices stay in each instrument's own currency, as they do on the trade pages.

## Patterns Tab

The **Patterns** tab presents your trading habits as a plain-language story measured directly from your closed trades in the selected date range and accounts. Differences that could be due to chance are not called habits.

### The Big Picture

Once the selected range includes at least **10 closed trades** (with both winning and losing trades), the top card summarizes:

- How much you give back or lose for every unit of currency you win
- Average win size compared with average loss size
- How many trades out of 100 you win versus how many you need to break even at those sizes
- Net P&L across the period
- **Clearest problem** (when a habit is clearly costing you money), with a **Show me** link that jumps to and expands that habit below

### Your Habits

Below the summary, four habit checks are listed **worst first**, each tagged with **Costing you**, **Keep an eye on it**, **Looks fine**, or **Not enough to tell**:

1. **Do you jump back in too fast after a loss?** (Revenge trading) -- checks whether you re-enter quickly after a significant loss (large relative to your estimated account size or dollar threshold, based on your [detection sensitivity](#behavioral-settings), comparing comparable position sizes). Expanding this row shows each episode with links to the individual trades, a suggested break duration, **Test other rules** (jumps to the What-If Simulator), **See the whole day** (opens the [Session Activity Timeline](#session-activity-timeline) for that date), and **What counts as jumping back in?** with a link to **Settings**.
2. **Do you hang on to losing trades too long?** -- compares the typical (median) hold time of losing trades against winning trades (requires at least 10 winners and 10 losers) and checks whether the difference is statistically meaningful rather than chance.
3. **Do you get carried away after a few wins?** (After-wins check) -- replaces the earlier overconfidence detector. Compares trades opened right after **3 or more consecutive wins** against all other trades (requires at least 10 trades in each group), showing how many trades were taken, their position size relative to your recent usual size, and their net result. Small or uneven differences are noted as not steady enough to call a habit.
4. **Do you sell your winners too soon?** (Early exits) -- checks recent winning trades that have post-exit market price history and compares what you made against the best-case extra price move shortly after you exited (with a reminder that the best post-exit price is only known in hindsight). Requires at least 5 checked winners to judge.

## Overview Tab & Active Alerts

The **Overview** tab shows:

- **Active Alerts** -- behavioral alerts categorized as **Warning**, **Recommendation**, or **Blocking**. Click **Acknowledge** to dismiss an alert from the list.
- **Revenge trades** -- summary card with the count and active detection rule, plus a four-card breakdown (**Losses followed by revenge trades**, **Revenge Trading Loss Rate**, **Avg Duration**, and **Total Losses Increased** / **Total Losses Recovered**) when events are present.
- **Behavioral Insights** -- an **Overall Risk Score** (0–100) with its component breakdown, individual insights, and **Recommended Actions**.
- **Trading Personality Profiling** -- see [Trading Personality Profiling](#trading-personality-profiling).

| Alert Type | Description |
|---|---|
| **Warning** | A recognized pattern has been detected, such as a recent revenge trade sequence |
| **Recommendation** | A suggestion to adjust behavior, such as taking a break after consecutive losses |
| **Blocking** | A high-severity alert indicating dangerous behavior that may warrant stopping for the day |

## What-If Discipline Simulator (Pro)

The **What-If Simulator** tab replays your filtered trade history through a unified discipline engine so you can measure what specific risk and habit rules would have changed.

The full **Filters** panel applies on this tab as well, so you can scope replays by date range, accounts, symbol, strategies, setups, tags, brokers, side, instrument types, market sessions, days of week, P&L/price/quantity bounds, quality grades, hold time, and playbook review status. Active filter chips stay visible in the sticky filter bar as you scroll, and the simulator requires at least **5 closed trades** matching your current filters to run a replay.

### Rules and Diagnostics

Each rule shows its individual impact row alongside the combined simulation:

- **Daily loss limit** and **Max trades per day**: stop trading for the day after reaching a loss threshold or trade count.
- **Post-loss and big-win rules**: test cooling-off rules after closed losses or big wins, including comparing **same-ticker re-entries** against **switching symbols** after a loss.
- **MAE-aware stop reality check**: checks whether a simulated stop loss would have been hit intraday using each trade's maximum adverse excursion (MAE), showing both losses capped and trades **Stopped early** (recovering winners and smaller losses stopped earlier) with trading costs included.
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

The **Session activity timeline** opens on demand from the bottom of the **Patterns** tab via **Look at a single day**, or directly for a specific date by clicking **See the whole day** on a post-loss re-entry episode. It shows when your entries clustered, especially around losses, and compares that activity with your own recent sessions.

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

## Analyze Historical Trades

Click **Analyze Historical Trades** on the **Overview** tab to re-scan your completed trade history for stored revenge trading patterns in the selected date range:

1. Clears previously stored revenge trading events for the selected date range
2. Scans completed trades ordered by entry time
3. Identifies significant losses that meet your detection sensitivity threshold
4. Detects qualifying follow-up trades within the configured same-symbol and same-industry windows

The **Patterns** tab (including the after-wins check and hold-time comparison) always computes directly from your current closed trades without needing a manual re-scan.

!!! tip "Re-run After Importing Trades"
    After importing a new batch of historical trades, run **Analyze Historical Trades** again so Overview totals and alerts reflect the full dataset.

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

The tab also shows the **Risk Level Legend** (high, medium, low) used in behavioral alerts and insights.

## Next Steps

- [Analytics](analytics.md) - Performance charts and the What-If Mistake Simulator
- [Trading Journal](journal.md) - Record mindset and lessons with each session
- [Playbooks](playbooks.md) - Grade trades against your rules
