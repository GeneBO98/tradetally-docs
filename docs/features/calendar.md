# Calendar

Visualize your trading performance across time with a color-coded calendar view.

## Overview

The **Calendar** page displays your trading activity as a year-at-a-glance heatmap, with each day colored by its profit or loss (net by default, or gross -- see [Net and Gross P&L](#net-and-gross-pl)). Expand any month into a detailed weekly grid to analyze day-by-day results, or click individual days to drill down into the specific trades that contributed to that day's performance.

Open it from **Calendar** in the sidebar. The page is titled **Trading Calendar**.

![Trading Calendar with a month expanded](../assets/images/screenshots/calendar.png)

## Yearly Overview

The default view shows all 12 months of the selected year as a grid of mini-calendars. Each mini-calendar displays:

- Month name with an **Open** button to expand
- A 7-column grid (Sunday through Saturday) with each day colored by P&L
- Green shading for profitable days, red shading for losing days
- Neutral coloring for days with no trades

### Year Navigation

Use the left and right arrow buttons next to the year label to switch between years. The selected year persists in your browser's local storage and in the URL query parameter, so bookmarking a specific year works as expected.

## Expanded Month View

Click **Open** on any mini-calendar to expand it into a detailed month view, and **Close** to return to the year. The expanded view shows a Monday through Friday grid with a weekly P&L summary column. If the month has trades dated on a Saturday or Sunday (for example forex or crypto), **Sat** and **Sun** columns are added so the visible days always add up to the month total.

### Month Statistics

Three summary cards appear at the top of the expanded month:

| Card | Description |
|------|-------------|
| Monthly Net P&L / Gross P&L | Profit and loss for the displayed month, after or before commissions and fees. Click the card to switch between net and gross. |
| Avg Initial Risk | Average dollar risk across trades with stop losses set |
| Year To Date | Cumulative net or gross P&L through the displayed month |

### Weekly Grid

The expanded grid displays the weekday columns (plus weekend columns when needed) and a weekly total column:

- Each day cell shows the date, dollar P&L (or R-value), and trade count
- The rightmost column (**Week Net P/L**, **Week Gross P/L**, or **Week R** in R-value mode) shows the aggregated weekly P&L or R-value
- Navigate between months using the left and right arrows next to the month name

### Color Coding

Days are color-coded based on the P&L type currently shown (net or gross):

- **Green** -- Profitable day (darker green indicates higher profit)
- **Red** -- Losing day (darker red indicates larger loss)
- **Neutral/Gray** -- No trades on this day

The color intensity scales with the magnitude of the day's P&L, providing an immediate visual sense of which days were significantly positive or negative.

## Net and Gross P&L

By default the calendar shows **Net P&L** (after commissions and fees). Click the **Net P&L** button in the top-right corner, or the monthly P&L card in the expanded month view, to switch to **Gross P&L** (before commissions and fees). Click again to switch back.

When gross P&L is selected:

- Day cells, the yearly heatmap colors, and weekly totals use gross P&L
- The monthly card reads "Gross P&L" with the caption "Before commissions and fees"
- The Year To Date card shows gross P&L through the displayed month
- The day detail modal shows each trade's gross P&L and a "Total Gross P&L for day"

Your choice is remembered in this browser.

!!! tip "Seeing the Cost of Trading"
    Comparing a month in gross and net mode shows how much commissions and fees are taking out of your results. A day that is green in gross mode but red in net mode was profitable before costs only.

## R-Value Toggle

Click the **Show R-Value** button in the top-right corner to switch the calendar display from dollar P&L to R-multiples. This is useful for evaluating performance in risk-adjusted terms rather than absolute dollars.

!!! tip "When to Use R-Value Mode"
    R-value mode is most useful when your position sizes vary significantly between trades. A $500 profit means different things depending on whether you risked $100 or $1,000. R-value normalizes this by expressing results as multiples of your initial risk.

When R-value mode is active:

- Day cells display R-multiples instead of dollar amounts
- Weekly totals show aggregated R-values under the **Week R** heading
- The monthly summary card switches to "Performance in R"
- The Net/Gross P&L button is hidden while R mode is on
- The toggle button text changes to "Show Net P&L ($)" or "Show Gross P&L ($)" to switch back

!!! note "R-Value Availability"
    R-values require trades with stop loss data. Days containing trades without stop losses show dollar P&L even in R-value mode, or display "No R data" for individual trades.

## Day Detail Modal

Click any day with trades to open a modal listing every trade that contributed to that day's P&L. The modal shows:

- **Symbol** -- Ticker traded
- **Side** -- Long or short badge
- **Partial Exits** -- Indicator if the trade had multiple exits, with exit count
- **P&L** -- Net or gross dollar amount, or R-value, depending on the active toggles
- **Risk Amount** -- Initial risk in dollars (if stop loss was set)

The modal footer displays:

- Total net or gross P&L (or total R) for the day
- **Avg initial risk** across trades with stop loss data

Click any trade row to navigate directly to that trade's detail page. The modal can be expanded to full-screen using the expand button for easier viewing when many trades occurred on a single day.

## Account Filter Integration

The calendar respects the global account filter. If you have multiple trading accounts, select a specific account from the global filter to view calendar data for only that account. Selecting "All Accounts" shows combined data.

When you change the account filter, the calendar automatically refreshes to reflect the filtered data.

## Using the Calendar for Pattern Recognition

The calendar makes patterns in your trading easy to spot. Here are practical ways to use it:

### Identify Your Best and Worst Days

- **Scan the yearly overview** for clusters of green or red days
- Look for patterns around specific days of the week (e.g., consistently red Mondays)
- Notice if performance degrades toward the end of the week

### Spot Overtrading Periods

- Days with unusually high trade counts may indicate overtrading
- Compare trade count against P&L -- high trade counts with poor results suggest undisciplined trading

### Track Recovery After Losses

- After a red day, observe how subsequent days perform
- Consistent red clusters may indicate revenge trading or emotional decision-making
- A quick return to green suggests good emotional discipline

### Monthly and Weekly Trends

- Use the weekly P&L column to identify winning and losing weeks at a glance
- The monthly summary card provides a quick read on whether the month is net positive
- Year-to-date tracking shows whether cumulative progress is on track

### Seasonal Patterns

- Compare the same months across different years using the year navigation
- Some traders perform better during earnings season or specific market conditions
- The yearly heatmap makes seasonal patterns visually obvious

!!! tip "Combine with the Journal"
    Use the calendar alongside the [Journal](journal.md) to correlate your best and worst days with market conditions, emotional state, and trading notes. Days that stand out on the calendar are worth reviewing in detail.

## Calendar Feed (.ics)

To see your TradeTally schedule inside Apple Calendar, Google Calendar, or Outlook, enable a private `.ics` feed under **Import** > **Integrations**. The feed can include closed trades, journal reminders, weekly reviews, recurring DCA reminders from [Investments](investments.md#dca-reminders), and (Pro) upcoming earnings for held symbols. See [Integrations](integrations.md#calendar-feed-ics).

## Navigation from Other Pages

The calendar is accessible from the main navigation bar. It also appears as part of the onboarding tour (step 5 of 5), introduced as the "Performance Calendar" where users learn to read green days, red days, and everything in between.
