# Trades

The **Trades** page lists every trade in your journal. From here you can filter and sort your history, edit trades in bulk, add a trade by hand, and open any trade to review its details, chart, and replay.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

![Trades list with the P&L summary and default columns](../assets/images/screenshots/trades-list.png)

## Trade List

Open **Trades** in the sidebar. The page respects the global account filter in the navigation bar, so only trades from the selected account are shown.

If you have no trades yet, the page offers **Import trades**, **Connect broker**, and **Add manually**. See [Importing Trades](../usage/importing-trades.md) and [Broker Sync](broker-sync.md).

### P&L Summary

A summary card at the top covers every trade that matches your current filters, not just the page you are viewing:

| Metric | Description |
|--------|-------------|
| **Gross** | Total P&L before commissions and fees |
| **Net** | Total P&L after commissions and fees |
| **Unrealized** | Open-position P&L (shown only when the Unrealized column is visible). On multi-page lists this is labeled **Unrealized (this page)** because live quotes are fetched for the trades currently on screen |
| **Win Rate** | Win rate including breakeven trades, with the rate excluding breakeven trades underneath |

On phones the summary is a two-column grid so the first trades stay near the top of the screen.

The expand button at the right of the summary switches the page to full width, which is useful when many columns are visible.

### Columns

On desktop, trades are shown in a table. By default it shows 12 columns:

| Default column | Notes |
|----------------|-------|
| Select | Checkbox for bulk actions (required) |
| Symbol | Ticker, with badges for options, futures, multi-leg strategies, news, market session, and **Import** / **Check** review warnings (hover to see the details) (required) |
| Entry Date | |
| Exit Date | |
| Side | Long or short |
| Entry | Entry price |
| Exit | Exit price |
| Net P&L | P&L after costs, with percent return |
| Confidence | Your 1-10 confidence rating |
| Quality | Setup quality grade (A to F) |
| Status | Open or Closed |
| Strategy | |

**Customize columns**

Click the adjustments icon in the table header (next to the select-all checkbox) to open **Customize Columns**:

- Check or uncheck columns to show or hide them. Select and Symbol are required.
- Drag rows to change the column order.
- **Select all**, **Deselect all**, and **Reset to default** change the selection in one click.
- **Reset widths** clears any widths you set by dragging.
- Click **Apply** to save, or **Cancel** to discard.

Optional columns include Entry Time, Gross P&L, Unrealized, Sector, Comments, Quantity, Commission, Fees, Setup, Broker, Account, Tags, Notes, Hold Time, ROI %, Stop Loss, Take Profit, R-Multiple, MAE, MFE, **Playbook Review** (Pro — shows the playbook name with adherence score or 0–5 letter grade, a warning tint when the plan was broken, "Not reviewed" otherwise, and a tooltip with the review date), Instrument Type, Underlying Symbol, Option Type, Strike Price, Expiration Date, Contract Size, Heart Rate, Sleep Hours, Sleep Score, Chart Links, and Images.

**Resize columns**

Drag the right edge of a column header to resize it. Double-click the edge to auto-fit, or focus the edge and use the left and right arrow keys.

**MAE/MFE units**

The **MAE/MFE units** selector above the table controls how MAE and MFE are displayed on the list and on trade details:

| Option | Display |
|--------|---------|
| **Default** | Points (with the currency amount) for futures, currency for everything else |
| **Currency** | Amount in the trade's currency |
| **Points** | Price movement per share or contract |
| **R multiples** | Excursion divided by the risk to the trade's stop. Requires a stop loss that defines positive risk |

The choice is remembered in your browser.

**Phones**

On small screens each trade is a card showing symbol, side, status, entry and exit dates and prices, net and gross P&L, unrealized P&L, confidence, quality grade, sector, and a comment count. The column chooser sits above the cards.

### Filters

Click **Filters** in the page header to open the filter panel. A dot on the button means filters are active. When you scroll past the filter panel, a thin **sticky filter bar** stays pinned to the top of the page displaying active filters as chips, with a **Filters** button to open or adjust them without losing your scroll position.

| Filter | Options |
|--------|---------|
| **Symbol** | Symbol search, with an **Exact match** checkbox |
| **Time Period** | Today, month presets, Last 7 Days, Last 30 Days, Last 90 Days, Year to Date, Last Year, All Time, or Custom Range with **Start Date** and **End Date** |
| **Strategy** | One or more strategies |
| **Setup** | One or more setups |
| **Trade Status** | All Trades, Open Only, Closed Only |
| **Position Type** | All, Long, Short |
| **Instrument Type** | Stocks, Options, Futures, Crypto, Forex, CFD / Metal |
| **Tags** | One or more tags |

**Advanced Filters (Pro)** add:

- **Range Filters**: Entry Price, Share Quantity, and P&L ($) ranges
- **Timing & Options**: Hold Time, Market Session (Pre-market, Market, Post-market), Day of Week, and Option Type (Calls, Puts)
- **Trade Characteristics**: Sector, News (With News, No News), Broker, P&L Type, Quality Grade, and **Playbook Review** (Reviewed / Not reviewed)

Click **Apply Filters** to apply, or **Reset** to clear them. When you arrive from an import, the panel shows "Showing trades from this import only" with a **Show all trades** link. When you arrive from a **Trades to check** notification, it shows "Showing trades to check only" (`needs_review=true`) with a **Show all trades** link.

The same filters drive the [Analytics](analytics.md) page, so statistics stay consistent with the trades you see. When you open the Trades page from a dashboard or report link that carries filters, a **Back** button returns you to where you came from.

Trades are paginated. Use **Previous** and **Next** below the list to move between pages.

### Bulk Actions

Select trades with the checkboxes (the header checkbox selects every trade on the page). A bar appears with the number of selected trades and these actions:

| Action | What it does |
|--------|--------------|
| **Clear selection** | Deselects all trades |
| **Add tags** | Adds one or more tags to every selected trade |
| **Edit selected** | Opens **Edit selected trades**. For Account, Setup, and Strategy choose **Keep unchanged**, **Set value**, or **Clear value** (**No account** for Account), then click **Apply to N trades** |
| **Set stops / R** | Opens **Set stops and review R**. Enter a new stop per trade (blank keeps the current stop) and see the proposed R-Multiple before saving. Check **Fill remaining missing stops from my default risk setting** to fill trades that have no stop |
| **Add chart link** | Adds the same chart link (and optional title) to every selected trade. Existing charts stay attached, and trades that already have the link are skipped. YouTube recording links are supported |
| **Allocate** | Applies the same proportional split to every selected trade. Shown only when trade allocations are turned on and you have at least two allocation groups |
| **Delete selected** | Deletes the selected trades after confirmation |

## Adding and Editing a Trade

Click **Add trade** on the Trades page to open **Add New Trade**. To change an existing trade, click **Edit** on its detail page to open **Edit Trade**. Save with **Create Trade** or **Update Trade**.

### Trade Information

| Field | Notes |
|-------|-------|
| **Symbol** | Required. Start typing to search symbols (includes US equities, the **NSE equity directory**, futures, and crypto including **Nano (XNO)** / Kraken's `NANO` code) |
| **Side** | Required. Long or Short |
| **Instrument Type** | Required. Stock, Option, Future, Crypto, Forex, or CFD / Metal |
| **Currency** | The currency the instrument is priced in |
| **Stop Loss** | Your planned stop price. Used for R-Multiple calculations |
| **Take Profit (TP1)** | First target, with an optional **Qty** |
| **Add TP Target** | Adds TP2, TP3, and so on, each with a price and share quantity |
| **Target Hit First** | Shown once a stop loss is set. Choose whether the take profit or the stop was hit first, or leave it on auto-detect (requires a market data provider) |

### Executions

Executions are the fills that make up the trade. The form shows an **Estimated P&L** preview as you enter them.

- **+ Add Fill** adds a single fill: **Date/Time**, **Action** (buy or sell), **Quantity**, **Price**, **Commission**, and **Fees**.
- **+ Add Complete Trade** adds a grouped round trip: **Side**, **Quantity**, **Entry Price**, **Exit Price**, **Entry Time**, **Exit Time**, **Commission**, **Fees**, and its own **Stop Loss** and take profit targets.

When a trade contains complete-trade groups, side, stop loss, and take profit are set per execution instead of at the top of the form.

Times are entered with themed date and time pickers in your configured timezone and 12/24-hour format (from [Profile](profile.md)), which is shown next to each time field.

### Additional Fields

| Field | Notes |
|-------|-------|
| **MAE/MFE units** | Enter excursions in the trade's currency, in points, or in R multiples. R requires an entry price, a positive quantity, and a stop on the losing side of entry. Values are saved in the trade's currency |
| **MAE** / **MFE** | Maximum adverse and favorable excursion during the trade |
| **After-Trade MAE** / **After-Trade MFE** | Excursion after the exit, measured from entry |
| **After-Trade Window Override (minutes)** | How far past the exit to measure after-trade excursion for this trade |
| **Broker** | Select or type a broker |
| **Account** | The trading account. A trade saved without an account appears under All Accounts and Unsorted, but not in an individual account's trades or P&L |
| **Confidence Level (1-10)** | Slider rating your confidence in the setup |

MAE and MFE are calculated automatically for most trades when market data is available, so you usually only fill these in to override them.

### More Options

- **Option Details**: Underlying Symbol, Option Type, Strike Price, Expiration Date, and Contract Size. Shown for options. You can save and load option templates.
- **Futures Details**: Underlying Asset, Contract Month, Contract Year, Tick Size, and Point Value. Shown for futures, with saved futures templates.
- **Strategy** and **Setup**: pick from your list, choose **Add New Strategy** or **Add New Setup**, or use **Manage strategies** / **Manage setups** to hide and reorder entries.
- **Tags**: add existing tags or create new ones.
- **Notes**: free-form notes about the trade.
- **Charts & Images**: chart links and uploaded images (see below).
- **Make this trade public**: shares the trade on your public profile. If your profile is private, you are asked whether to make it public.

### Chart Links and Images

Under **Charts & Images**:

**Chart Links**

1. Paste a link in **Chart URL**. You can use TradingView snapshot links, links to your own chart images, or YouTube recordings.
2. Optionally add a **Chart Title (Optional)** such as "Entry setup".
3. Click **Add Chart**. You can add several links.

To get a TradingView snapshot link, open the chart on TradingView, click the camera icon, and copy the snapshot URL.

**Trade Images**

Drag images onto the upload area, click to browse, or paste from the clipboard. JPEG, PNG, and WebP files up to 50MB each are accepted and compressed automatically.

!!! note "Behavioral alerts"
    If behavioral analytics detects a revenge-trading pattern, the form can show a **Revenge Trading Alert** or a **Trading Temporarily Blocked** notice. See [Behavioral Analytics](behavioral-analytics.md).

## Trade Detail

Click any trade in the list to open its detail page.

![Trade detail page with performance, trade details, and chart](../assets/images/screenshots/trade-detail.png)

### Header Actions

| Action | What it does |
|--------|--------------|
| **Analyze Trade** (Pro) | Opens an AI review of the trade using its executions, notes, enrichment, news, charts, and images. Requires an AI provider |
| **Share** | Creates a shareable trade card |
| **Replay** | Opens [Trade Replay](#trade-replay) |
| **Manage** | Opens the trade in the Trade Management report |
| **Allocate** | Splits the trade between allocation groups (when trade allocations are turned on) |
| **Edit** | Opens **Edit Trade** |
| **Delete** | Deletes the trade after confirmation |

On phones, the header shows **Analyze Trade**, **Edit**, and a **More actions** menu that holds Share, Replay, Manage, Allocate, and Delete, so the trade itself stays above the fold. The **Performance** card also moves to the top on phones.

### Trade Review & Import Warnings

When a trade needs your attention—either because the importer flagged an issue (**Flagged during import**) or because a background check found something only you can settle (**Check this trade**)—a yellow notice appears near the top of the detail page:

- Each item explains what was found and carries a verdict badge (**Worth checking** or **Safe to ignore**).
- Common review notes include an option that finished in the money but was closed at $0, a position held through a stock split whose entry price or date could not be matched automatically, or a misread historical import that should be deleted and re-uploaded.
- Editing the trade's side, quantity, entry/exit price, or entry/exit time clears a review note automatically. You can also click **Dismiss** to clear the warning; dismissed review notes do not come back on future checks.

### Performance and Timeline

- **Performance**: Net P&L (unrealized for open trades), P&L %, Price Change, and Entry Value.
- **Timeline**: entry and exit times in your timezone, and the trade's duration.

### Trade Details

The **Trade Details** card lists the symbol, side, currency, instrument and option fields, broker, account, strategy, setup, stop loss, take profit targets, R-Multiple, quantity, fees, confidence level, sector, and setup quality.

**MAE**, **MFE**, **After-Trade MAE**, and **After-Trade MFE** appear when they have been calculated. Use the **MAE/MFE units** selector in the card header to show them as currency, points, or R multiples (see [MAE/MFE units](#columns)).

If some setup-quality metrics could not be retrieved, a notice reads "Quality grade is based on partial data." Click **Details** for the reason.

The **Setup Quality Breakdown** card shows the individual metrics behind the quality grade.

### Playbook & Manual Grading (Pro)

This section reviews the trade against your playbooks. See [Playbooks & Grading](playbooks.md) for how to set them up.

- **Playbook Assessment**: choose a **Playbook**, tick off its **Checklist**, answer **Followed plan?**, and add **Review notes**. Click **Save Playbook Review**. **Hard Rule Results** then show whether stop loss, target R, side, timeframe, and strategy, setup, or tag rules were met.
- **Manual Grading Profile**: choose a **Grading Profile** and score each criterion from 0 to 5, then click **Save Manual Grade**. A profile can be pre-selected and marked **Suggested from trade rules**.

### Executions

The **Executions** card lists every fill with its time, side, quantity, price, and costs, plus a summary row. For a closed trade with at least two executions, **Split Trade** lets you select entries and split them into a separate trade.

### Chart Visualization (Pro)

The collapsible **Chart Visualization** card plots the trade on an interactive candlestick chart with buy/sell execution markers. Click **Load Chart** to open it, then use trend lines, price levels, Fibonacci tools, moving averages, and the **full-screen** button.

- **Buy and sell markers** stay visible even when a stop-and-target box is displayed.
- **Price level lines and labels**: thin dotted level lines extend across the chart colored to match their markers, with dollar amounts shown on level labels, a fill-only stop/target box, and the **original stop** drawn from your stop history when you moved a stop.
- **P&L measurement box**: drag freely anywhere on the chart with readable drawing labels.

Charts need a configured market data provider (otherwise the card shows "Chart service not configured"). Open trades are charted up to the present. The card remembers whether you collapsed it.

### Chart Links

Chart links added to the trade appear under **Chart Links** with their titles. Image links, including links without a file extension, show an inline preview. YouTube recordings show as a video card with **Watch Video**, which opens YouTube in a new tab. Links that cannot be previewed show **Open Chart**. Each link also has a copy button.

### Images

Uploaded images appear as thumbnails. Click one to open the image viewer:

- **Actual size** shows the image at full resolution (scroll to pan); **Fit to screen** returns to the fitted view.
- **Close**, the Escape key, or a click outside the image closes the viewer.

### Tags, Notes, Comments, and News

- **Tags** and **Notes** from the trade.
- **Comments** (collapsible): add comments with **Post Comment**, and edit or delete your own.
- **Breaking News** (Pro): news articles around the trade, with their sentiment.

## Trade Replay

Trade Replay plays back the trading session around a trade, candle by candle, with your fills marked as they happen. Open it with **Replay** on a trade's detail page, or go to `/replay/<trade id>`.

![Trade Replay with indicators, playback controls, and running stats](../assets/images/screenshots/trade-replay.png)

!!! note "Free replays"
    Free accounts on tradetally.io get a few replays, and the remaining count is shown in the header. Rewatching a trade you have already replayed does not use another replay. Self-hosted instances have no limit.

### Playback

- **Play** / **Pause** (Space) starts and stops playback. At the end the button reads **Replay**.
- **Step back** and **Step forward** (Left and Right arrow keys) move one candle at a time.
- The slider seeks to any point in the session.
- **Entry** and **Exit** jump straight to your fills.
- Speed buttons change the playback rate.

At **1x**, playback runs in real time: one second of market time per second. The current candle forms gradually from open to close, and each fill appears on the forming candle at the moment it executed. Higher speeds (2x, 5x, 10x, 30x, 60x, and 300x) compress the session.

### Chart and Indicators

Toggle **VWAP**, **EMA 9**, **EMA 20**, and **Volume** with the **Indicators** buttons above the chart.

### Running Stats

Below the chart, stats update as playback moves: **Time**, **Position** (or Flat) with average cost, **Realized**, **Unrealized**, **Total P&L**, and **R Multiple** (or "No stop set").

### What-If Analysis

The **What-If Analysis** card compares your actual exit with alternatives such as **Honored your stop**, **Held to your target**, **Perfect exit**, and **Held to session close**, showing how much better or worse each would have been and how much was **Left on the table**.

### Data Notes

- **Daily mode**: when minute-level data is not available for the trade, the replay steps through daily candles instead. At 1x it advances one day per second.
- **Options**: the chart shows the underlying stock. Markers show when your option fills executed, with contract prices in the labels. Realized P&L uses your option fill prices.
- **Futures**: the chart uses continuous front-month data, so prices can differ slightly from your contract. Fills and P&L use your real prices and the contract's point value.
- **Split-adjusted data**: if the provider's data for the day is split-adjusted, prices are rescaled to match your fills and a notice explains the factor.

## Related Pages

- [Trading Journal](journal.md): link journal entries to trades
- [Calendar](calendar.md): daily results with links to each day's trades
- [Analytics](analytics.md): performance statistics using the same filters
- [Playbooks & Grading](playbooks.md): checklists and grading profiles used on trade detail
- [Importing Trades](../usage/importing-trades.md): bring in trades from your broker
