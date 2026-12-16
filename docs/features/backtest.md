# Backtest Sandbox

Practice a strategy on a past trading day: pick a symbol and date, play the session back one minute at a time, and place simulated buy and sell orders as the bars unfold.

## Overview

The Backtest Sandbox replays a completed session bar by bar on an interactive chart with switchable timeframes, indicator studies, and drawing tools. You control playback and send orders from an order ticket, and TradeTally tracks your position and P&L as you go. When you're done you can save the run, with notes and chart state, and review it later.

Sandbox sessions are kept separate from your journal. Saved runs never create trades, so they don't affect your P&L, analytics, or reports.

Navigate to **Strategy** > **Backtest Sandbox** (Pro) in the sidebar, or go to `/analysis/backtest`.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

!!! note "Free sessions on tradetally.io"
    Free accounts on tradetally.io can load 3 symbol and day combinations. A chip in the page header shows how many free sessions are left. Each distinct symbol and date counts once: loading the same symbol and day again, or reviewing a saved session, doesn't use another.

![Backtest Sandbox playing back a session with the order ticket and running stats](../assets/images/screenshots/backtest.png)

## Starting a Session

The **New Session** card is shown when you open the page.

1. Choose the **Instrument**: **Stocks** or **Futures**.
2. Enter a **Symbol**, for example `AAPL` for a stock or `MNQ` for a futures contract.
3. Pick a **Session date**. It must be a past weekday; today's session can't be loaded.
4. Click **Load Session**.

The chart opens a few bars before the 9:30 AM ET regular-session open, so you don't have to scroll through the overnight or pre-market bars.

| Instrument | Session window | Data |
|---|---|---|
| **Stocks** | 4:00 AM to 8:00 PM ET, including extended hours | The market data provider configured on the server |
| **Futures** | 6:00 PM ET the prior evening through 5:00 PM ET | CME Globex continuous front-month contract |

For futures you can enter a root (`MNQ`, `ES`) or a contract symbol (`MNQM6`). Both resolve to the same root. Sunday evening trading belongs to Monday's session, so pick Monday's date for it.

!!! info "Futures need Databento"
    The **Futures** option is disabled unless the server has a Databento API key. Self-hosted instances enable it by setting `DATABENTO_API_KEY` in the backend environment.

If no minute data exists for the symbol and date (a market holiday, or a symbol the data provider doesn't cover), the page shows an error and nothing is counted against free sessions.

## Playing Back the Session

The controls under the chart work the same way as [Trade Replay](trades.md):

- **Play** / **Pause** (Space)
- Step back and step forward one bar (Left and Right arrow keys)
- Speed buttons from **1x** (real time) up to **300x**
- A scrubber to jump to any point in the session
- **Entry** jumps to just before your first fill, and **Exit** jumps to your last fill

### Timeframes, Indicators, and Drawing Tools

Customize the replay chart to match how you trade live:

- **Display timeframes**: switch chart aggregation timeframes during playback while orders continue to fill accurately against the session's underlying bars.
- **Indicator studies**: add and toggle indicator studies (including **VWAP**, **EMA 9**, **EMA 20**, **Volume**, and additional studies). TradeTally loads the prior session's bars as warmup history so indicators have valid values right at the open.
- **Drawing tools**: draw **trend lines** and **Fibonacci retracements** directly on the replay chart.
- **Synced preferences**: your preferred chart settings sync across devices, and each saved session stores its own chart state so **Review** reopens the exact chart you traded on.

## Placing Orders

The order ticket sits below the chart.

1. Set the quantity in **Shares** (stocks) or **Contracts** (futures). For futures, a badge shows the contract's dollar value per point.
2. Click **Buy**, **Sell**, or **Flatten**.

| Button | Keyboard | What it does |
|---|---|---|
| **Buy** | B | Buys the quantity. Adds to a long position or reduces a short one. |
| **Sell** | S | Sells the quantity. Reduces a long position or opens or adds to a short one. |
| **Flatten** | F | Closes the whole open position, whatever its size. |

Every order fills at the close of the current 1-minute bar. **Current price** on the right of the ticket shows that price.

You can scrub backward to look at earlier bars, but the order buttons lock until you move forward past your last fill. This keeps each run in time order.

## Running Stats

The stats bar updates with every bar and fill:

- **Time** of the current bar (Eastern time)
- **Position**, or **Flat** when you have none
- **Realized**, **Unrealized**, and **Total P&L**

P&L uses average-cost accounting. For futures it is scaled by the contract's point value.

## Saving a Session

1. Optionally add notes in the **Save Session** card, for example the setup you tested and whether you followed your rules (up to 5,000 characters).
2. Click **Save Session**.

You need at least one fill to save. If you still have an open position, the button reads **Flatten & Save** and closes the position at the current bar before saving. A session can hold up to 500 fills.

After saving, use the back arrow next to the page title to return to the setup screen and start another run.

## Saved Sessions

The **Saved Sessions** table on the setup screen lists your runs, newest first:

| Column | Description |
|---|---|
| **Symbol** | The ticker, with a **FUT** badge for futures sessions |
| **Session** | The trading day you backtested |
| **P&L** | Realized P&L for the run |
| **Trades** | Round trips, with wins and losses |
| **Win Rate** | Wins divided by wins plus losses |
| **Saved** | When you saved the run |

A round trip closes each time your position returns to flat (or flips from long to short or back).

- Click **Review** to replay a saved session with your fills and the saved chart state (timeframe, indicators, and drawings) restored. The header shows **Reviewing saved session**, the order ticket is hidden, and a **Session Result** card shows **Total P&L**, **Round Trips**, **Wins / Losses**, **Fills**, and your notes.
- Click **Delete**, then **Confirm delete**, to remove a run.

## Tips

- Backtest the same symbol and day more than once with different rules, and compare the saved results.
- Write down the setup and the rules you followed in the notes so the review means something later.
- Pair the sandbox with [Playbooks](playbooks.md): practice a playbook setup here before you trade it live.

## Related

- [Trades](trades.md): Trade Replay for trades you have already taken
- [Playbooks](playbooks.md)
