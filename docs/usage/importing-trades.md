# Importing Trades

Learn how to import your trades from various brokers into TradeTally.

## Supported Brokers

TradeTally supports importing trades from the following brokers. Brokers marked "Auto-Detect only" do not appear in the **Broker Format** dropdown; leave the dropdown on **Auto-Detect** and TradeTally recognizes the file from its headers.

| Broker | Format | FIFO Matching | Commission Tracking |
|--------|--------|---------------|---------------------|
| Lightspeed | CSV | Yes | Yes |
| Charles Schwab | CSV | No (uses broker P&L) | Yes |
| ThinkorSwim | CSV | Yes | Yes |
| Interactive Brokers | CSV | Yes | Yes |
| CapTrader | CSV | Yes | Yes |
| E*TRADE | CSV | Yes | Yes |
| Firstrade (Alpha) | CSV | Yes | Yes |
| Fidelity (Auto-Detect only) | CSV | Yes | Yes |
| ProjectX (Futures, Auto-Detect only) | CSV | Yes | Trades export only |
| Questrade | CSV | Yes | Yes |
| Tastytrade | CSV | Yes | Yes |
| PaperMoney (ThinkorSwim) | CSV | Yes | No |
| TradingView | CSV | Yes | Yes |
| TradingView Performance | CSV | No (uses broker P&L) | No |
| TradeStation | CSV | Yes | Yes |
| TraderVue | CSV | No (uses exported P&L) | No |
| Webull | CSV | Yes | No |
| Tradovate (Futures) | CSV | Yes | No |
| NinjaTrader (Futures) | CSV | Yes | Yes |
| Sierra Chart (Futures) | TXT export or `.data` log | Yes | No (use a fee profile) |
| AvaTrade | CSV | Yes | Yes |
| Generic | CSV | Yes (execution rows) | Optional |

TradeTally also auto-detects several other exports and imports them through the Generic CSV parser. See [Other Auto-Detected Formats](#other-auto-detected-formats).

## Import Process

!!! info "Supported File Types"
    The import page accepts **CSV** and **TXT** files, plus raw Sierra Chart **`.data`** Trade Activity Log files, up to 50MB. Comma, semicolon, and tab separators are detected automatically. If your broker offers multiple export formats (like XML, Excel, or PDF), choose **CSV**. One file is imported at a time.

### Step 1: Export from Your Broker

=== "Lightspeed"

    ### Web Portal Export

    1. Log into **Lightspeed.com** website
    2. Navigate to **My Account** → **Reports**
    3. From the Reports dropdown, select **Account List**
    4. From the STATEMENTS dropdown, select your **account number**
    5. From the reports menu, select **Blotter**
    6. Select your desired **date range**
    7. Click **Apply** to display trades
    8. Click the **CSV button** to download
    9. **Extract the ZIP file** (downloads as ZIP format)

    !!! tip "Alternative Navigation"
        **My View** → **Reports** from top menu → Click **Confirm** (top right) → Select your account → Choose **Blotter** from submenu

    !!! note "Important"
        - Export is from **Lightspeed website**, not desktop application
        - File downloads as ZIP - must extract before importing
        - Depending on browser, you may need to right-click and "Save As"

    **Required Columns**:
    - Symbol
    - Trade Date
    - Execution Time
    - Price
    - Qty (Quantity)
    - Side (Buy/Sell)
    - Commission Amount

=== "Charles Schwab"

    ### Method 1: Export Realized Gains/Losses (For Closed Positions)

    1. Log into **Schwab.com**
    2. Click **Accounts** tab (upper left)
    3. Select **History** from dropdown
    4. Click the **Realized Gain/Loss** tab
    5. Select specific account from dropdown (if multiple accounts)
    6. Choose appropriate **date range/tax year**
    7. Click **Export** button (upper right)
    8. Save the CSV file to your computer

    ### Method 2: Export Transaction History

    1. Log into **Schwab.com**
    2. Click **Accounts** → **Transaction History**
    3. Select desired account from dropdown (if multiple)
    4. Select date range or choose **Custom** for specific dates
    5. Click **Search**
    6. Click **Export** (top right)
    7. Select **CSV** as export type
    8. Click **Export** again to download

    !!! warning "Critical Limitations"
        - **Maximum 10,000 records per download** - for larger datasets, export smaller time periods separately
        - **Schwab does not include trade times** - options data may be incomplete
        - Consider using ThinkorSwim instead for complete options information

    **Required Columns**:
    - Symbol
    - Opened Date
    - Closed Date
    - Quantity
    - Cost Per Share
    - Proceeds Per Share
    - Gain/Loss ($)

=== "ThinkorSwim"

    ### Desktop Platform Export

    1. Open **ThinkorSwim desktop platform**
    2. Go to **Monitor** tab
    3. Open **Account Statement** page
    4. Adjust time frame selector at top of page (default shows past day)
    5. Verify correct account is selected
    6. Click the **menu icon** (three lines) in upper right corner
    7. Select **"Export to file"** from dropdown
    8. CSV file saves to your computer as **AccountStatement.csv**

    !!! warning "Export Limitation"
        **Maximum 365 days (1 year) per export** - for multi-year data, export separate files for each year

    !!! tip "Alternative Method"
        Via TD Ameritrade website: **My Account** → **History & Statements** → **Transactions** → Set Type to "All transaction types" → Select date range → Click **Download**

    **Required Columns** (Account Statement export includes these):
    - **DESCRIPTION** or **Description** - Contains trade details (e.g., "BOT +1,000 AAPL @150.00")
    - **TYPE** or **Type** - Must be "TRD" for trade rows
    - **DATE** or **Date** - Trade date
    - **TIME** or **Time** - Trade time
    - **Misc Fees** - Optional fees
    - **Commissions & Fees** - Optional commission

    !!! note "How ThinkorSwim Format Works"
        ThinkorSwim Account Statement exports include trade details in the DESCRIPTION field. The parser extracts:

        - Action (BOT/SOLD) from description
        - Quantity from description
        - Symbol from description
        - Price from description

        Example: `"BOT +1,000 AAPL @150.00"` is parsed as Buy 1000 shares of AAPL at $150.00

=== "Interactive Brokers"

    ### Creating an Activity Flex Query

    **Step 1: Access Flex Queries**

    1. Log into [IBKR Client Portal](https://www.interactivebrokers.co.uk/sso/Login?RL=1)
    2. Navigate to **Performance & Reports** → **Flex Queries**
       - *Alternative*: Menu (top-left) → Reporting → Flex Queries

    **Step 2: Create New Query**

    1. Click the **"+" icon** in top-right corner of Activity Flex Query panel
    2. Enter descriptive **Query Name** (e.g., "Export" or "Trade History")

    **Step 3: Select Sections** (Click each section, Select All, then Save)

    - Cash Transactions
    - Corporate Actions
    - Financial Instrument Information
    - Grant Activity
    - Incoming/Outgoing Trade Transfers
    - Option Exercises, Assignments and Expirations
    - **Trades** (most important)
    - Transaction Fees
    - Transfers

    **Step 4: Configure Delivery Settings**

    - **Accounts**: Click Add/Edit Accounts (important if multiple/migrated accounts)
    - **Format**: Select **CSV** (TradeTally does not support XML)
    - **Period**: Choose from Last 365 Calendar Days, Custom Date Range, etc.

    **Step 5: Configure General Settings** (OPTIONAL - default works fine)

    TradeTally supports multiple IBKR date formats automatically. The default settings work for most users.

    For Trade Confirmation format, you can optionally set:
    - **Date Format**: **yyyyMMdd** (e.g., 20241225)
    - **Time Format**: **HHmmss** (e.g., 093000)
    - **Date/Time Separator**: **semicolon (;)**

    For Activity Statement format (most common), dates are in **MM-DD-YY** format (e.g., 12-25-24) and work automatically.

    **Step 6: Finalize and Run**

    1. Click **Continue** to review
    2. Click **Create**, then **OK**
    3. Select all relevant accounts
    4. Click the **arrow icon** next to your query name
    5. Choose your **time period** (max 1 year)
    6. Select **CSV** format
    7. Click **Run** and download the file

    !!! warning "Export Limitation"
        **Maximum 365 days (1 year) per export** - for older portfolios, create separate exports for each year using custom date ranges

    !!! tip "Simpler Method"
        For quick exports: **Account Management** → **Statements** → **Activity Statements** → Choose CSV format → Select frequency (daily, monthly, annual, or custom)

    **Required Columns (Activity Statement)**:
    - **Symbol** - Ticker symbol
    - **DateTime** OR **Date/Time** - Both column names supported
    - **Quantity** - Signed value (positive = buy, negative = sell)
    - **Price** - Execution price
    - **Commission** - Optional (negative values in IBKR CSVs)
    - **Conid** - Contract ID (CRITICAL for options - see below)

    !!! warning "Options Trading: Include the Conid Column"
        **For options trades, the `Conid` column is essential.** The Conid (Contract ID) is IBKR's unique identifier for each options contract and ensures trades are grouped correctly.

        **Why Conid matters:**

        - Options symbols can be complex and parsing may vary
        - Multiple partial fills on the same contract need to be grouped together
        - Different strikes/expirations of the same underlying must be tracked separately
        - Conid guarantees accurate trade matching regardless of symbol format

        **How to include Conid in your export:**

        1. When creating your Flex Query, expand the **Trades** section
        2. Find and enable the **Conid** checkbox
        3. Save and run your query

        Without the Conid column, options trades may be incorrectly grouped or split into separate trades.

    **Expected Date Formats**:
    - Activity Statement: `DD-MM-YY` (e.g., `16-02-24`) or `DD-MM-YY HH:MM` - also supports `MM-DD-YY` automatically
    - Trade Confirmation: `YYYYMMDD;HHMMSS` (e.g., `20241225;093000`)

    !!! note "IBKR Uses Signed Quantities"
        Unlike other brokers, IBKR uses signed quantities instead of a separate Buy/Sell column:

        - **Positive quantity** = Buy transaction
        - **Negative quantity** = Sell transaction

    !!! tip "Other IBKR Layouts"
        - **Full multi-section Activity Statements** are recognized even when the Trades section starts hundreds of lines into the file. Subtotal, total, and notes rows are skipped automatically.
        - **Compact Flex Query trade exports** (columns such as `ClientAccountID`, `Buy/Sell`, `TradeDate`, `CurrencyPrimary`, and `AssetClass`) are detected automatically.
        - If your export includes an **Execution fee** column, those amounts are included in net P&L.
        - Option rows that cannot be identified as a specific contract are rejected rather than imported as stock.

=== "CapTrader"

    CapTrader is an introducing broker that uses the Interactive Brokers platform. Its Activity Statement and Transaction History CSV exports use the same layout as IBKR, including German-language metadata rows.

    1. Export an **Activity Statement** or **Transaction History** from CapTrader as **CSV**
    2. Upload the raw file and leave the broker on **Auto-Detect**, or select **CapTrader**

    TradeTally identifies CapTrader files from the `CapTrader` name or German metadata columns in the statement and then parses them the same way as IBKR Activity Statements.

=== "E*TRADE"

    ### Method 1: Power E*TRADE Platform

    1. Open **Power E*TRADE** platform
    2. Navigate to **Account** tab → **Orders** page
    3. Locate time frame selector at top:
       - Predefined: "Today," "This Week," "This Month," "Year-to-Date"
       - Custom: Use calendar icons for specific start/end dates
    4. Click **download icon** (upper right corner)
    5. CSV file automatically downloads as **"DownloadTxnHistory.csv"**

    ### Method 2: E*TRADE Website

    1. Log into **E*TRADE.com**
    2. Click **Accounts** tab
    3. Select **Transactions** from dropdown
    4. Choose **"Custom Time Period"** from dropdown
    5. Enter **From** and **To** dates
    6. Click **Search**
    7. After report loads, click **Download icon** (upper right)
    8. Verify account and time frame are correct
    9. Select **"Spreadsheet Format including Microsoft Excel Details"**
    10. Click **Download** button (lower right)

    !!! note "Supported Formats"
        Save or convert the download to **CSV** before importing. The import page accepts CSV and TXT files only. Both the compact export (`Transaction Date`, `Transaction Type`) and the detailed account-history export (`Activity/Trade Date`, `Activity Type`, `Quantity #`, `Price $`) are recognized.

    **Required Columns**:
    - Symbol
    - Transaction Date
    - Price
    - Quantity
    - Transaction Type
    - Commission

=== "Firstrade"

    ### Export Account History

    1. Log into **Firstrade**
    2. Go to **Accounts** → **History**
    3. Select the account you want to export
    4. Choose the date range for the trades you want to import
    5. Click **Download Account History**
    6. Save the file as CSV
    7. Upload the raw CSV to TradeTally and choose **Auto-Detect** or **Firstrade**

    !!! tip "Use Account History"
        Firstrade account history exports include both trade rows and cash activity rows. TradeTally automatically imports only `RecordType=Trade` rows and skips wires, interest, dividends, insured deposit sweeps, and other `RecordType=Financial` rows.

    !!! note "Options and Assignments"
        Firstrade may leave the `Symbol` column blank for options trades and include the contract details in `Description` instead. TradeTally parses descriptions like `PUT IAG 02/21/25 6` or `CALL IAG 03/21/25 6` to identify the underlying, expiration, option type, and strike.

        Assignment and exercise activity can appear partly as financial rows. Review assigned or exercised options after import to confirm the resulting stock and option positions match your broker history.

    **Required Columns** (included in Firstrade account history export):
    - **Symbol** - Ticker symbol when Firstrade provides one; may be blank for options or fixed income
    - **Quantity** - Shares/contracts; negative quantities are treated as sells
    - **Price** - Execution price
    - **Action** - `BUY` or `SELL` for imported trade rows
    - **Description** - Security description; used to parse option contract details when Symbol is blank
    - **TradeDate** - Trade date in `YYYY-MM-DD` format
    - **SettledDate** - Settlement date
    - **Commission** - Commission amount
    - **Fee** - Regulatory or broker fee amount
    - **CUSIP** - Used as a fallback when Symbol is blank and for background symbol resolution
    - **RecordType** - Must be `Trade` for rows that should be imported

    **Auto-Detection Headers**:
    TradeTally recognizes Firstrade files by these headers:

    ```text
    Symbol,Quantity,Price,Action,Description,TradeDate,SettledDate,Interest,Amount,Commission,Fee,CUSIP,RecordType
    ```

=== "Fidelity"

    ### Export Account History

    1. Log into **Fidelity.com**
    2. Open the account's activity/transaction history
    3. Choose the date range you want to import
    4. Download the history as **CSV**
    5. Upload the raw file with the broker left on **Auto-Detect** (Fidelity is not listed in the dropdown)

    !!! tip "Only Buys and Sells Are Imported"
        Fidelity account history mixes trades with dividends, transfers, and other cash activity. TradeTally imports only rows whose **Action** contains "YOU BOUGHT" or "YOU SOLD" (or "BOUGHT"/"SOLD") and skips everything else. Compact option symbols are converted to standard option contracts automatically.

    **Columns Used** (included in the account history export):

    - **Run Date** - Trade date
    - **Account Number** - Used to assign trades to an account
    - **Action** - Text such as `YOU BOUGHT` or `YOU SOLD`
    - **Symbol** - Ticker symbol
    - **Quantity** - Shares or contracts
    - **Price ($)** - Execution price
    - **Commission ($)** - Optional
    - **Fees ($)** - Optional

=== "ProjectX (Futures)"

    ### Export from Trades Tab

    1. Log into your **ProjectX prop firm account**
    2. Navigate to the **"Trades" tab**
    3. Locate **"EXPORT"** button in **bottom right corner**
    4. Click the **EXPORT** button
    5. Select desired **date range** for trades
    6. Click **Export** to confirm
    7. CSV file saves to your desktop

    !!! tip "Troubleshooting Blank Files"
        If exported file appears blank, widen your date range:

        - Start one day **before** first trade
        - End a few days **after** last trade

    !!! warning "Select Auto-Detect"
        ProjectX is not listed in the **Broker Format** dropdown. Leave the dropdown on **Auto-Detect** and TradeTally recognizes ProjectX files from their headers.

    ### Order History Export

    TradeTally also imports the ProjectX **order history** export. Only orders with a status of **Filled** are imported; rejected, cancelled, and unfilled orders are skipped and listed with a reason in the import results. `Bid` rows are treated as buys and `Ask` rows as sells, and the filled orders are matched into round-trip trades. The order history export does not include fees, so commissions are recorded as $0 unless you have a fee profile set up.

    Order history files are recognized by these columns: `ContractName`, `Status`, `Size`, `Side`, `FilledAt`, `ExecutePrice`, `PositionDisposition`, plus an order ID column (`Id`, `PlatformOrderId`, or `ExchangeOrderId`).

    If you accidentally select **TradingView** for a ProjectX order history file, TradeTally uses the ProjectX parser anyway and notes this in the import warnings.

    **Required Columns for the Trades export** (ProjectX CSV export includes):
    - **Id** - Trade ID (may have BOM character prefix)
    - **ContractName** - Futures contract name
    - **EnteredAt** - Entry timestamp (format: "10/01/2025 21:13:23 +02:00")
    - **ExitedAt** - Exit timestamp
    - **EntryPrice** - Entry price
    - **ExitPrice** - Exit price
    - **Fees** - Trading fees
    - **PnL** - Profit/Loss
    - **Size** - Position size
    - **Type** - Long/Short
    - **TradeDay** - Optional
    - **TradeDuration** - Optional
    - **Commissions** - Optional

    **Supported Prop Firms:**

    This works for all ProjectX-backed prop firms including:

    - Topstep
    - Alpha Futures
    - TickTickTrader
    - Bulenox
    - TradeDay
    - Blusky
    - Goat Futures
    - The Futures Desk
    - DayTraders
    - E8 Futures
    - Blue Guardian Futures
    - FuturesElite
    - FXIFY
    - Hola Prime
    - Top One Futures
    - Funding Futures
    - TX3 Funding

=== "Tastytrade"

    ### Export Transaction History

    1. Log into your **Tastytrade** account at [tastytrade.com](https://tastytrade.com)
    2. Navigate to **History** tab
    3. Select **Transactions** sub-tab
    4. Set your desired **date range** using the date filters
    5. Click the **CSV** export/download button
    6. Save the file to your computer

    !!! tip "Transaction Types"
        The Tastytrade CSV export includes multiple row types (Trade, Receive Deliver, Money Movement). TradeTally automatically filters for **Trade** rows only and ignores non-trade entries.

    !!! note "Options Support"
        Tastytrade exports include full options data with OCC-format symbols. The parser automatically detects options contracts and applies the correct 100x multiplier for equity options.

    **Required Columns** (included in standard Tastytrade export):

    - **Date** - Execution timestamp (ISO 8601 format)
    - **Type** - Row type (only "Trade" rows are processed)
    - **Action** - BUY_TO_OPEN, SELL_TO_CLOSE, etc.
    - **Symbol** - Ticker or OCC option symbol
    - **Instrument Type** - Equity, Equity Option, Future, etc.
    - **Quantity** - Number of shares/contracts
    - **Average Price** - Execution price
    - **Commissions** - Trading commissions
    - **Fees** - Exchange and regulatory fees
    - **Multiplier** - Contract multiplier (100 for equity options)
    - **Root Symbol** - Underlying ticker for options
    - **Underlying Symbol** - Underlying symbol
    - **Expiration Date** - Options expiration date
    - **Strike Price** - Options strike price
    - **Call or Put** - Option type

=== "Questrade"

    ### Export from Questrade Edge Application

    !!! tip "Recommended Export Method"
        Use the **Questrade Edge desktop application** for the most complete trade data. The web interface exports Excel files with less information.

    **Step 1: Open Account Window**

    1. Launch **Questrade Edge** desktop application
    2. Click **Tools** in the top menu bar
    3. Select **Account** from the dropdown

    **Step 2: Configure Columns**

    1. Click the **Executions** tab in the Account window
    2. Right-click on the column headers
    3. Select **"Edit columns"**
    4. Click **"Restore Defaults"** in the bottom left
    5. Scroll through the list and check the following columns:
       - Currency
       - Exec time
       - Option
       - Strategy
       - Commission
    6. Click **OK** to save your column configuration

    **Step 3: Export Trades**

    1. Right-click on the column headers again
    2. Click **"Export..."**
    3. Choose a location (e.g., Desktop)
    4. Save the file with a descriptive name
    5. File will be saved as CSV format

    !!! note "Options Trading Support"
        Questrade exports support both stocks and options. Options use the following action codes:

        - **BTO** - Buy to Open (opening a long options position)
        - **STC** - Sell to Close (closing a long options position)
        - **STO** - Sell to Open (opening a short options position)
        - **BTC** - Buy to Close (closing a short options position)

    !!! info "Multi-Currency Support"
        Questrade supports both CAD and USD trading. The currency column is automatically detected and preserved during import.

    **Required Columns** (automatically included in Questrade Edge export):

    - **Symbol** - Stock ticker or options symbol (e.g., `ECHI.TO` or `SLV20Feb26C55.00`)
    - **Action** - Trade action (Buy, Sell, BTO, STC, BTC, STO)
    - **Fill qty** - Number of shares or contracts filled
    - **Fill price** - Execution price per share/contract
    - **Currency** - Trading currency (CAD or USD)
    - **Exec time** - Execution timestamp
    - **Option** - Option type (Call/Put) or empty for stocks
    - **Commission** - Trading commission

    **Sample CSV Format**:

    ```csv
    "Symbol","Action","Fill qty","Fill price","Currency","Exec time","Total value","Time placed","Option","Strategy","Commission","Account"
    "ECHI.TO","Buy","700","11.26","CAD","16 Dec 2025 11:15:58 AM","7,882.00","16 Dec 2025 11:15:58 AM","","","0.00","12345678 - Margin +"
    "SLV20Feb26C55.00","BTO","4","6.95","USD","17 Dec 2025 09:38:14 AM","2,780.00","17 Dec 2025 09:38:14 AM","Call","","3.96","23456789 - TFSA (+)"
    "SLV20Feb26C55.00","STC","4","10.30","USD","24 Dec 2025 10:47:11 AM","4,120.00","24 Dec 2025 10:47:11 AM","Call","","3.96","23456789 - TFSA (+)"
    ```

=== "PaperMoney (ThinkorSwim)"

    ### Export from PaperMoney Platform

    PaperMoney is ThinkorSwim's paper trading simulator. The export contains multiple sections, and TradeTally automatically extracts the "Filled Orders" section.

    1. Open **ThinkorSwim** desktop platform
    2. Switch to the **PaperMoney** account (paper trading mode)
    3. Go to **Monitor** tab
    4. Open **Activity and Positions** page
    5. Click on the **Filled Orders** section to expand it
    6. Click the **menu icon** (three lines) in the upper right corner
    7. Select **"Export to file"** from the dropdown
    8. Save the CSV file to your computer

    !!! note "Multi-Section CSV"
        PaperMoney exports contain multiple sections (Filled Orders, Canceled Orders, Rolling Strategies, etc.). TradeTally automatically finds and processes only the **Filled Orders** section -- no manual editing required.

    !!! info "No Commission Data"
        PaperMoney is a simulated trading environment, so commission data is not included in the export. All commissions will be recorded as $0.

    **Required Columns** (included in PaperMoney export):

    - **Exec Time** - Execution timestamp (format: `9/19/25 13:24:32`)
    - **Spread** - Spread type
    - **Side** - Buy or Sell
    - **Qty** - Quantity of shares/contracts
    - **Pos Effect** - Position effect (TO OPEN, TO CLOSE)
    - **Symbol** - Ticker symbol
    - **Price** or **Net Price** - Execution price
    - **Type** - Instrument type (STOCK, etc.)

=== "TradingView"

    ### Export from TradingView Paper Trading / Broker

    TradingView's order export provides individual filled orders that TradeTally groups into round-trip trades automatically.

    1. Open **TradingView** in your browser
    2. Open the **Trading Panel** at the bottom of the chart
    3. Click on the **History** tab to see past orders
    4. Click the **Export** or **Download** icon (usually a downward arrow)
    5. Select **CSV** format
    6. Save the file to your computer

    !!! tip "Only Filled Orders Are Processed"
        The export may include cancelled, pending, and rejected orders. TradeTally automatically filters for **Filled** orders only and ignores all other statuses.

    !!! info "Leverage Information"
        If your TradingView broker supports leveraged trading, the leverage amount is recorded in the trade notes for reference.

    !!! note "Forex Pairs"
        Currency pairs such as `EURUSD` or `OANDA:GBPJPY` are imported as **forex** trades. When the quote currency is not USD, P&L is converted to USD using the exchange rate for the exit date. Large forex unit quantities are supported.

    !!! note "Other TradingView Layouts"
        - Order exports that use **Status time** and **Fill quantity** are supported. The filled quantity is used instead of the requested quantity, and orders with zero filled quantity are skipped.
        - Executions that were already imported are skipped and counted in the import results.
        - **Trade history** exports (columns `Symbol`, `Trade number`, `Type`, `Date and time`, `Price`, `Size (qty)`, and a currency-labeled column such as `Net PnL USD`) are supported. Each trade's entry and exit rows are paired by account, symbol, and trade number, and the reported net P&L is kept. Trades missing an entry or exit row are rejected with a reason.
        - Index CFD symbols such as `BLACKBULL:NAS100` are no longer mistaken for futures, so no futures multiplier is applied. TradingView futures symbols from futures exchanges (for example `CME_MINI:MNQZ6`) and AvaTrade-style `F.US.MNQZ26` symbols keep their futures point values.
        - Balance history and activity/journal logs do not contain complete entry and exit executions and cannot be imported as trades. Export order or trade history instead.

    **Required Columns** (included in TradingView export):

    - **Symbol** - Ticker symbol
    - **Side** - Buy or Sell
    - **Status** - Order status (only "Filled" orders are processed)
    - **Qty** - Quantity
    - **Fill Price** - Execution fill price
    - **Commission** - Trading commission
    - **Placing Time** - When the order was placed
    - **Closing Time** - When the order was filled
    - **Order ID** - Unique order identifier
    - **Type** - Order type (Market, Limit, etc.)
    - **Leverage** - Leverage ratio (if applicable)

=== "TradingView Performance"

    ### Export from TradingView Strategy Performance

    This format is for TradingView's **Strategy Tester** performance export, which provides completed round-trip trades with entry and exit data already paired.

    1. Open **TradingView** in your browser
    2. Apply a **Pine Script strategy** to your chart
    3. Click the **Strategy Tester** tab at the bottom
    4. Go to the **List of Trades** section
    5. Click the **Export** or **Download** icon
    6. Save the CSV file to your computer

    !!! note "Pre-Paired Trades"
        Unlike the standard TradingView order export, this format already contains completed trades with both entry and exit data. Each row represents one round-trip trade.

    !!! warning "No Commission Data"
        The TradingView Performance export does not include commission information. All commissions will be recorded as $0.

    **Required Columns** (included in TradingView Performance export):

    - **symbol** - Ticker or futures symbol
    - **qty** - Number of contracts/shares
    - **buyPrice** - Buy execution price
    - **sellPrice** - Sell execution price
    - **pnl** - Profit/Loss for the trade
    - **boughtTimestamp** - Entry timestamp (Unix milliseconds)
    - **soldTimestamp** - Exit timestamp (Unix milliseconds)
    - **buyFillId** - Buy fill identifier
    - **sellFillId** - Sell fill identifier
    - **duration** - Trade duration

    **Sample CSV Format**:

    ```csv
    symbol,_priceFormat,_priceFormatType,_tickSize,buyFillId,sellFillId,qty,buyPrice,sellPrice,pnl,boughtTimestamp,soldTimestamp,duration
    MNQZ5,0.00,price,0.25,fill_001,fill_002,2,25024.75,25027.25,10.00,1696000000000,1696003600000,1h
    ```

=== "TradeStation"

    ### Export from TradeStation / TradeNote

    TradeStation exports individual transactions with detailed fee breakdowns. TradeTally groups these into round-trip trades using position tracking.

    1. Open **TradeStation** desktop platform
    2. Navigate to **Accounts** or **Trade Manager**
    3. Select the **Orders** or **Order History** tab
    4. Set your desired **date range**
    5. Click **Export** or the download icon
    6. Select **CSV** format and save the file

    !!! tip "Detailed Fee Tracking"
        TradeStation exports include granular fee columns (SEC, TAF, NSCC, Nasdaq, ECN fees) that are all combined into a single commission total during import.

    !!! note "Transaction-Based Export"
        TradeStation exports individual buy/sell transactions, not completed round-trip trades. TradeTally automatically matches entries with exits using position tracking logic.

    **Required Columns** (included in TradeStation export):

    - **Symbol** - Ticker symbol
    - **T/D** - Trade date
    - **S/D** - Settlement date
    - **Side** - Buy or Sell
    - **Qty** - Quantity of shares/contracts
    - **Price** - Execution price
    - **Exec Time** - Execution time
    - **Account** - Account identifier
    - **Currency** - Trading currency (defaults to USD)
    - **Type** - Instrument type (E = Equity, O = Option)
    - **Comm** - Commission
    - **SEC** - SEC fee
    - **TAF** - TAF fee
    - **NSCC** - NSCC fee
    - **Nasdaq** - Nasdaq fee
    - **ECN Remove** / **ECN Add** - ECN fees
    - **Gross Proceeds** / **Net Proceeds** - Trade proceeds
    - **Note** - Order notes

    **Sample CSV Format**:

    ```csv
    Account,T/D,S/D,Currency,Type,Side,Symbol,Qty,Price,Exec Time,Comm,SEC,TAF,NSCC,Nasdaq,ECN Remove,ECN Add,Gross Proceeds,Net Proceeds,Clr Broker,Liq,Note
    12345,01/15/2025,01/17/2025,USD,E,Buy,AAPL,100,150.00,09:35:12,1.00,0.02,0.01,0.01,0.00,0.00,0.00,-15000.00,-15001.04,APEX,A,
    ```

=== "TraderVue"

    ### Export Completed Trades from TraderVue

    Use this to move your history from TraderVue. Each row in the TraderVue trades export is already a completed round-trip trade.

    1. Export your completed trades from **TraderVue** as **CSV**
    2. Upload the file with **Auto-Detect** or select **TraderVue**

    !!! note "P&L and Fees"
        TradeTally uses the exported **Gross P&L** for each trade and records commissions as $0. TraderVue notes are imported only when **Import notes and descriptions** is turned on.

    **Required Columns** (included in the TraderVue export):

    - **Open Datetime** - Entry timestamp
    - **Close Datetime** - Exit timestamp
    - **Symbol** - Ticker symbol
    - **Side** - Long or Short
    - **Volume** - Quantity
    - **Entry Price** / **Exit Price** - Average prices
    - **Gross P&L** - Trade P&L
    - **Notes** - Optional

=== "Webull"

    ### Export from Webull App or Website

    Webull exports include both stock and options orders with full OCC-format option symbols.

    1. Open **Webull** desktop app or log into **webull.com**
    2. Go to **Account** or **My Account**
    3. Navigate to **Orders** → **Order History** (or **Filled Orders**)
    4. Set your desired **date range**
    5. Click **Export** or the download/CSV icon
    6. Save the CSV file to your computer

    !!! tip "Options Support"
        Webull exports include OCC-format option symbols (e.g., `SPY251114C00672000`). TradeTally automatically detects options contracts, extracts the underlying symbol, strike price, expiration, and applies the correct 100x multiplier for equity options.

    !!! info "No Separate Fee Data"
        Webull's order export does not include a separate fees/commission column. Fees are typically $0 for US equities on Webull. All commissions will be recorded as $0.

    !!! note "Other Webull Layouts"
        Webull exports vary by region and app version. TradeTally also recognizes:

        - Exports with **B/S** or **Side** plus **Side Type**, **Filled Qty**, and **Filled Avg Price**
        - International trade records with a combined **Symbol & Name** column, **Traded Price**, **Trade Date**, and **Buy/Sell**
        - Monthly statements that have a title above the real header row
        - Prices with a `USD$` prefix and year-first timestamps such as `2026/07/20 08:03:06,GMT-04`

    **Required Columns** (included in Webull export):

    - **Name** - Security name
    - **Symbol** - Ticker symbol (or OCC option symbol)
    - **Side** - Buy or Sell
    - **Status** - Order status (only "Filled" orders are processed)
    - **Filled** - Number of shares/contracts filled
    - **Avg Price** - Average fill price
    - **Filled Time** - Fill timestamp (format: `11/14/2025 11:31:56 EST`)
    - **Time-in-Force** - Order duration type
    - **Placed Time** - When the order was placed

    **Sample CSV Format**:

    ```csv
    Name,Symbol,Side,Status,Filled,Avg Price,Time-in-Force,Placed Time,Filled Time
    "SPDR S&P 500 ETF",SPY251114C00672000,Buy,Filled,5,3.25,Day,11/14/2025 11:30:00 EST,11/14/2025 11:31:56 EST
    ```

=== "Tradovate (Futures)"

    ### Export from Tradovate Platform

    Tradovate is a futures trading platform. The export provides individual filled orders that TradeTally groups into round-trip trades with proper futures point value calculations.

    1. Open **Tradovate** desktop or web platform
    2. Navigate to the **Orders** or **Order History** section
    3. Set your desired **date range**
    4. Click **Export** or the download icon
    5. Select **CSV** format
    6. Save the file to your computer

    !!! tip "Futures Point Values"
        TradeTally automatically detects the futures product (e.g., MES, NQ, ES) from the contract symbol and applies the correct point value for accurate P&L calculations.

    !!! note "Contract Symbol Format"
        Tradovate uses standard futures contract symbols like `MESZ5` where `MES` is the product, `Z` is the month code (December), and `5` is the year (2025). TradeTally parses this automatically.

    !!! info "No Fee Data"
        Tradovate's order export does not include a separate fees column. Commissions will be recorded as $0. You can manually edit trades after import to add fee data if needed.

    **Required Columns** (included in Tradovate export):

    - **Contract** - Full contract symbol (e.g., `MESZ5`)
    - **Product** - Base product name (e.g., `MES`)
    - **Product Description** - Full product name
    - **B/S** - Buy or Sell
    - **Filled Qty** or **filledQty** - Number of contracts filled
    - **Avg Fill Price** or **avgPrice** - Average fill price
    - **Fill Time** - Fill timestamp (format: `11/25/2025 04:38:24`)
    - **Status** - Order status (only "Filled" orders are processed)
    - **Order ID** or **orderId** - Unique order identifier
    - **Text** - Order text (used to detect entry vs exit orders)

    **Sample CSV Format**:

    ```csv
    orderId,Account,Contract,Product,Product Description,Status,B/S,Filled Qty,Avg Fill Price,Fill Time,Text
    12345,DEMO,MESZ5,MES,Micro E-mini S&P 500,Filled,Buy,2,5025.50,11/25/2025 04:38:24,
    12346,DEMO,MESZ5,MES,Micro E-mini S&P 500,Filled,Sell,2,5030.25,11/25/2025 05:12:10,Exit
    ```

    **Futures Month Codes**:

    | Code | Month | Code | Month |
    |------|-------|------|-------|
    | F | January | N | July |
    | G | February | Q | August |
    | H | March | U | September |
    | J | April | V | October |
    | K | May | X | November |
    | M | June | Z | December |

=== "NinjaTrader"

    ### Export a NinjaTrader Grid

    TradeTally imports either of NinjaTrader's grid exports: the **Executions** grid (one row per fill) or the **Trade Performance** trades grid (one row per completed trade).

    1. Open the **Executions** grid or the **Trade Performance** trades grid in NinjaTrader
    2. Right-click the grid and choose **Export**
    3. Save the file as **CSV**
    4. Upload the original file with **Auto-Detect** or select **NinjaTrader**

    !!! tip "What Gets Imported"
        Futures contracts (for example `MES 09-26`), account identifiers, commissions, and exchange fees are imported automatically. Execution exports are reconstructed into round-trip trades.

    !!! warning "Export the Grid, Not a Summary"
        Account summaries do not contain trade rows. Keep the original Entry/Exit or Action/Price headers intact.

    **Required Columns**:

    - **Trade Performance**: Trade number, Instrument, Market pos., Qty, Entry price, Exit price, Entry time, Exit time, Profit
    - **Executions**: Instrument, Action, Quantity, Price, Time, and either E/X or Order ID

    **Sample CSV Format (Trade Performance)**:

    ```csv
    Trade number,Instrument,Account,Market pos.,Qty,Entry price,Exit price,Entry time,Exit time,Profit,Commission,Clearing Fee,Exchange Fee,IP Fee,NFA Fee
    1,MES 09-26,SIM101,Short,1,7427.50,7423.50,7/28/2026 9:45:17 AM,7/28/2026 9:46:05 AM,$20.00,$0.00,$0.00,$0.00,$0.00,$0.00
    ```

=== "Sierra Chart"

    ### Export the Trade Activity Log

    Sierra Chart fills are reconstructed into flat-to-flat futures trades: a trade starts when a position opens and ends when it returns to flat. Positions still open at the end of the file are not imported, so include the full session. You can upload either an exported text file or the raw daily log file.

    **Option 1: File > Export**

    1. Open the **Trade Activity Log** in Sierra Chart
    2. Choose **File > Export** to save a tab-delimited text file
    3. Upload the file with **Auto-Detect** or select **Sierra Chart**

    **Option 2: Raw `.data` log**

    Upload the daily log file directly from Sierra Chart's `TradeActivityLogs` folder. These files are named like `TradeActivityLog_20260908_UTC.Sim1.data` and are recognized automatically.

    !!! warning "Do Not Use Save Log As"
        **Save Log As** writes display prices in your display timezone and cannot be imported reliably; TradeTally rejects these files with an error. Use **File > Export** or the raw `.data` file, both of which use UTC timestamps.

    !!! info "Commissions"
        The activity log does not include commissions. Assign a fee profile to the account in **Settings** so fees are applied during import.

    !!! note "Account Detection"
        Unless you pick a specific account on the import page, the account comes from the **TradeAccount** field. If no account is found there, TradeTally uses the account name in the filename (for example `Sim1` in `TradeActivityLog_20260908_UTC.Sim1.data`).

    **Required Columns** (File > Export):

    - **ActivityType** - Only `Fills` rows are imported
    - **DateTime** / **TransDateTime** - UTC timestamps
    - **Symbol** - Contract symbol (for example `MESU6.CME`)
    - **BuySell** - Buy or Sell
    - **Quantity** / **FilledQuantity**
    - **FillPrice**
    - **TradeAccount** - Account name
    - **FillExecutionServiceID**, **PositionQuantity** - Used for detection

=== "AvaTrade"

    ### Export from AvaTrade

    AvaTrade provides German-language order exports for stocks and futures. TradeTally auto-detects the AvaTrade format and handles symbol normalization automatically.

    1. Log in to your **AvaTrade** platform
    2. Navigate to your **Order History** or **Trade History**
    3. Export as **CSV**

    !!! note "Symbol Format"
        AvaTrade uses a prefixed symbol format (e.g., `F.US.MESM26` for futures, `S.US.AAPL` for stocks). TradeTally automatically normalizes these to standard symbols (`MESM26`, `AAPL`).

    !!! info "German Language Support"
        AvaTrade exports may use German-language headers and values. TradeTally auto-translates common German terms (e.g., "Kauf" for Buy, "Verkauf" for Sell).

### Other Auto-Detected Formats

These exports are not listed in the **Broker Format** dropdown. Leave the dropdown on **Auto-Detect** (or **Generic CSV**) and TradeTally recognizes them from their headers:

| Export | How It Is Recognized | Notes |
|--------|----------------------|-------|
| Robinhood account history | `Activity Date`, `Process Date`, `Settle Date`, `Instrument`, `Trans Code` | Imported with the Generic CSV parser |
| Trading 212 | `Action`, `Ticker`, `ISIN`, `No. of shares`, `Price / share` | Imported with the Generic CSV parser |
| MetaTrader 4/5 history | `ticket`, `opening_time_utc`, `closing_time_utc`, `symbol`, and `lots` or `original_position_size` | Each row is a completed trade |
| MetaTrader 5 trade-history report (Italian) | Semicolon-delimited report with `Simbolo`, `Tipo`, `Volume`, `Prezzo`, `Profitto` | European decimal prices are supported |
| Delta Exchange order history | `Time`, `Contract`, `Qty`, `Side`, `Filled/Remaining`, `Exec.Price`, `Order Value`, `Trading Fees`, `Realised P&L`, `Status` | See note below |

!!! note "Delta Exchange"
    Delta order sizes are contract counts. TradeTally converts `BTCUSD` and `ETHUSD` contracts to underlying units (0.001 BTC and 0.01 ETH per contract) and includes trading fees. Unfilled orders are skipped. Partially filled orders and contracts with an unknown size are rejected with a reason.

### Step 2: Import into TradeTally

1. Navigate to the **Import** page in TradeTally
2. Click **Browse files** (or drag and drop) and select your export file
3. Choose a **Broker Format**:
   - Leave it on **Auto-Detect (Recommended)** in most cases
   - Select your broker only if auto-detection does not work. The **Quick pick** buttons under the dropdown select common brokers.
   - Select **Generic CSV** for unsupported brokers or your own spreadsheet
   - Saved custom importers appear at the bottom of the dropdown under **Custom Importers**
4. **Trading Account** (shown only if you have accounts defined):
   - **Automatically detect from file** (default) uses the account identifier embedded in each row of the export
   - Pick a specific account to attach every imported trade to that account, overriding anything in the file
   - **None (different broker/account)** imports the trades without linking them to any account
5. **Strategy handling**: choose **Automatically classify**, **Leave blank**, or one of your strategies to apply to every imported trade
6. **Import notes and descriptions**: turn this on to copy notes or descriptions from the file into each trade's journal notes. It is off by default. Existing notes are never erased when an import updates a trade.
7. Review the **Pre-import check**, then click **Import Trades**

!!! tip "Remembered Choices"
    Your **Strategy handling** and **Import notes and descriptions** choices are remembered for your next import and sync across your devices.

!!! info "Pre-import Check"
    After you choose a file, TradeTally analyzes it before anything is imported and shows:

    - **Estimated rows** in the file
    - **Format check**: whether the format was recognized and which broker it matches
    - **Import mode**: the broker format that will be used
    - **Account**: the account(s) detected in the file, or the account you selected
    - **Detected columns** from the file header

    If the file contains account identifiers that do not match any of your accounts, a warning lists them and explains that new accounts will be created for them.

!!! warning "Broker Format Mismatch"
    If you select a specific broker but the file looks like a different broker's export, TradeTally shows a **Broker Format Mismatch** dialog. You can use the detected format (recommended), keep your selection anyway, or cancel.

!!! tip "Unrecognized Files and Custom Importers"
    If you use **Auto-Detect** or **Generic CSV** and the headers are not recognized, TradeTally opens a column mapping dialog where you match your columns (at minimum symbol, quantity, and price). The mapping is saved as a custom importer so future files with the same layout import in one step. You can view and delete saved importers in the **Custom Importers** section of the Import page.

!!! tip "Account Association"
    TradeTally automatically detects account columns in CSV files with flexible matching (Account, Account ID, AcctId, etc.). Account identifiers are privacy-redacted to show only the last 4 characters (e.g., `****5678`). When the account mode is **Automatically detect from file**, new accounts are auto-created for unrecognized identifiers. No accounts are created when you choose **None**.

### Step 3: Review Imported Trades

When the import finishes, a results summary shows how many trades were imported, how many duplicates were skipped, and any rows that failed with their reasons.

!!! note "Sell-Only Executions"
    If the file contains sells with no matching opening buy or existing position, they are listed as **sell-only executions that need review**. Click **Review** to confirm whether each row was a short entry, the close of an existing long, or should be ignored.

Then:

1. Go to **Trade List** to view all imported trades
2. Verify trade details are correct:
   - Entry/exit dates and times
   - Prices and quantities
   - P&L calculations
   - Commissions and fees
3. Edit any trades that need corrections
4. Add tags, notes, or attachments as needed

## CSV Format Requirements

### Generic CSV Format

If your broker is not listed, you can use the generic CSV format. Generic files can be laid out in either of two ways.

**Completed trades** (one row per round trip, with entry and exit columns):

```csv
Symbol,Entry Date,Exit Date,Quantity,Entry Price,Exit Price,P&L,Commission
AAPL,2025-01-15,2025-01-16,100,150.00,155.00,500.00,2.00
MSFT,2025-01-15,2025-01-16,50,380.00,385.00,250.00,1.00
```

Open/close layouts also work, for example `Open Date`, `Close Date`, `Open Price`, and `Close Price`.

**Executions** (one row per fill, with a side and a single price):

```csv
Symbol,Date,Side,Quantity,Price,Commission
AAPL,2025-01-15 09:31:00,Buy,100,150.00,1.00
AAPL,2025-01-15 10:05:00,Sell,100,155.00,1.00
```

Execution rows are matched into round-trip trades using position tracking.

**Common Column Names** (for symbol, date, quantity, and price columns, matching ignores case, spaces, and punctuation):

- **Symbol**: `Symbol`, `Ticker`, `Stock`, `Underlying Symbol`, `Instrument`
- **Date/time**: `Date`, `Trade Date`, `Entry Date`, `Open Date`, `Transaction Date`, `Activity Date`, `Execution Date`, `Date/Time`, `Timestamp`, `Time`, `Exec Time`, `Fill Time`, `Closing Time`
- **Exit date/time**: `Exit Date`, `Exit Time`, `Close Date`, `Close Time`, `Closed Date`, `Sell Time`
- **Quantity**: `Quantity`, `Qty`, `Shares`, `Size`, `Volume`, `Lots`, `Filled Qty`, `Fill Qty`
- **Entry price**: `Entry Price`, `Price`, `Buy Price`, `Open Price`, `Fill Price`, `Avg Price`, `Average Price`, `Trade Price`
- **Exit price**: `Exit Price`, `Sell Price`, `Close Price`, `Closing Price`
- **Side**: `Side`, `Direction`, `B/S`, `Buy/Sell`, `Type`, `Action`, `Trans Code`

**Optional Columns**:
- `P&L`, `PnL`, `Profit`, or `Net`
- `Commission` / `Comm` and `Fees` / `Fee`
- `Currency` (for multi-currency trades)
- `Stop Loss` and `Take Profit`
- `Notes`, `Description`, or `Comment`
- `Order ID`
- An account column (see Account Association above)

!!! tip "Execution Times"
    - If the time is in a separate time-only column (for example `Execution Time`), it is combined with the row's date. If the file has times but no date column, TradeTally uses a date in the filename (for example `trades-2025-01-15.csv` or `20250115.csv`) when one is present. Otherwise, add a date column.
    - Column names ending in `UTC` (for example `Entry Date UTC`) are treated as UTC timestamps.
    - Custom importers also combine a separate execution-time column with your mapped date column, so fills keep their correct order.

### Date Formats Supported

TradeTally automatically detects and parses a wide range of date formats, including:

- `YYYY-MM-DD`, `YYYY/MM/DD`, and `YYYY.MM.DD` (year first)
- `MM/DD/YYYY` (US format)
- `DD.MM.YYYY` and `DD-MM-YYYY` (European formats)
- Month names: `July 20, 2026`, `20 July 2026`, `20-Jul-2026`, `16 Dec 2025`
- Any of the above with a time, including `HH:MM`, `HH:MM:SS`, and `AM/PM`
- Timezone suffixes such as `EDT`, `EST`, `UTC+02`, `GMT-04`, and numeric offsets like `+05:30`
- Unix timestamps (seconds or milliseconds) and Excel serial dates

!!! note "Ambiguous Slash Dates"
    A slash date such as `05/06/2026` is read as month/day (US). Day-first slash dates are recognized when the first number cannot be a month (for example `20/07/2026`). For Generic CSV files with `Open Date` and `Close Date` columns, TradeTally checks all rows to decide whether the file is day-first or month-first.

### Options and Futures

TradeTally supports options and futures trading:

**Options Format**:
```csv
Symbol,Entry Date,Exit Date,Quantity,Entry Price,Exit Price,P&L
QQQ 251001P00599000,2025-10-01,2025-10-01,10,0.59,0.47,-120.00
```

**Futures Format**:
```csv
Symbol,Entry Date,Exit Date,Quantity,Entry Price,Exit Price,P&L
MNQZ5,2025-10-01,2025-10-01,8,25024.75,25027.25,-40.00
```

The system automatically detects instrument types and applies correct multipliers.

## Multi-Currency Support

TradeTally supports importing trades in multiple currencies:

### Adding Currency Column

Add a `Currency` column to your CSV:

```csv
Symbol,Entry Date,Exit Date,Quantity,Entry Price,Exit Price,P&L,Currency
AAPL,2025-01-15,2025-01-16,100,150.00,155.00,500.00,USD
HKD:2828,2025-01-15,2025-01-16,1000,50.00,52.00,2000.00,HKD
```

### Supported Currencies

TradeTally uses Finnhub forex API for currency conversion:

- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- HKD (Hong Kong Dollar)
- JPY (Japanese Yen)
- CAD (Canadian Dollar)
- AUD (Australian Dollar)
- And many more...

### Conversion Process

1. System detects `Currency` column in CSV
2. Fetches historical exchange rate for trade date
3. Converts all values to USD
4. Stores both original and converted values
5. All analytics use USD for consistency

!!! note "Pro Feature"
    Currency conversion requires a Pro subscription on SaaS platform or `FINNHUB_API_KEY` for self-hosted.

## CUSIP Resolution

Some brokers use CUSIP codes instead of ticker symbols. TradeTally automatically resolves these.

### Automatic Resolution

During import, TradeTally attempts to resolve CUSIPs using:

1. **Cache**: Previously resolved mappings
2. **Finnhub**: Symbol search API
3. **OpenFIGI**: Bloomberg's CUSIP database
4. **AI Fallback**: Optional (disabled by default)

### Manual Resolution

If CUSIPs remain unresolved, an administrator can map them from the **CUSIP Symbol Mappings** section of the Import page (shown only to administrators):

1. Go to **Import** → **CUSIP Symbol Mappings**
2. View list of unresolved CUSIPs
3. Click **Add Mapping** for each CUSIP
4. Enter the correct ticker symbol
5. Click **Save**

### Managing CUSIP Mappings

**Add Custom Mapping**:
```
CUSIP: 037833100
Ticker: AAPL
```

**Delete Incorrect Mapping**:
Click the trash icon next to the mapping

**Export Mappings**:
Mappings are stored in `backend/src/data/cusip_cache.json`

## Duplicate Detection

TradeTally prevents duplicate imports:

- Compares each imported trade with your existing trades for the same symbol and instrument type (or the same IBKR contract ID)
- Matches on individual execution timestamps when execution data is available; otherwise compares entry time, prices, quantity, side, and P&L
- If an existing trade matches but the file contains **more** executions for it (for example, a position that was still open at your last import and has since been closed), the existing trade is **updated** instead of skipped
- Duplicate checks are scoped by account: identical executions in two different accounts are not treated as duplicates. Trades without an account identifier are checked across all accounts.
- Skips duplicates automatically and shows the count of skipped trades in the import results

## Import Validation

TradeTally validates imported data:

### Errors Caught

- Missing required columns
- Invalid date formats
- Invalid price or quantity values
- Unsupported symbols
- Malformed CSV structure

### Warnings

- CUSIP codes detected (will attempt resolution)
- Missing optional columns
- Unusual trade patterns
- Large position sizes

## Advanced Import Options

### Importing Several Files

The import page accepts one file at a time. To import several exports (for example, one per year), import each file separately. Duplicate detection prevents overlapping date ranges from creating duplicate trades.

### Re-import

To re-import corrected data:

1. Delete existing trades (if needed). You can delete an entire import, or several at once, from **Import History** on the Import page.
2. Import corrected CSV file
3. Duplicate detection prevents re-importing unchanged trades

## Troubleshooting

### No Trades Imported

**Common Causes**:
- All trades are duplicates
- CSV format not recognized
- Required columns missing
- Invalid date formats

**Solutions**:
- Check broker format selection
- Verify CSV column names
- Try **Auto-detect** broker format
- Use generic CSV format with correct columns
- Export trade, order, fill, or execution history rather than account summaries, balance reports, or open-position snapshots. These reports do not contain the entry and exit executions needed to build trades.
- Check the failed-row reasons in the import results summary

!!! note "Import Logs"
    The **View Logs** button in Import History, which shows the server's detailed import logs, is shown only to admin and owner accounts. On a self-hosted instance, sign in with an admin account to use it.

### Wrong P&L Calculations

**Causes**:
- Options multiplier not applied
- Commission not included
- Wash sales not accounted for
- Currency conversion issues

**Solutions**:
- Verify instrument type is detected correctly
- Check commission values in CSV
- Edit trades manually to correct P&L
- Ensure currency column is present

### CUSIP Resolution Failing

**Causes**:
- API keys not configured
- Rate limits exceeded
- Invalid CUSIP codes
- Network connectivity issues

**Solutions**:
- Configure `FINNHUB_API_KEY` and `OPENFIGI_API_KEY`
- Wait a few minutes for rate limits to reset
- Use manual CUSIP mapping
- Check console logs for errors

### Date Parsing Issues

**Causes**:
- Unicode quotes in CSV (e.g., '' instead of '')
- Unsupported date format
- Timezone inconsistencies

**Solutions**:
- Remove quotes from date fields
- Use standard date formats (YYYY-MM-DD)
- Check for Unicode characters in CSV

## Best Practices

### Before Importing

1. Review your broker's CSV export format
2. Verify all required columns are present
3. Check for CUSIP codes vs. ticker symbols
4. Note any special characters or formatting

### During Import

1. Use **Auto-detect** for broker format
2. Review the import preview carefully
3. Check for validation warnings
4. Verify trade counts match expectations

### After Import

1. Review imported trades in Trade List
2. Verify P&L calculations
3. Add tags and notes for organization
4. Check for unresolved CUSIPs
5. Backup your data

### Regular Imports

1. Export trades regularly from broker
2. Keep CSV files organized by date
3. Import frequently to track real-time performance
4. Use duplicate detection to avoid re-imports

## Next Steps

- [Dashboard Guide](../features/dashboard.md) - View your performance
- [Analytics](../features/analytics.md) - Analyze your trades
- [Broker Sync](../features/broker-sync.md) - Auto-sync trades via API
- [Trading Accounts](../features/accounts.md) - Manage brokerage accounts
