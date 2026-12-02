# API Key Configuration

TradeTally integrates with several external APIs for market data, CUSIP resolution, AI, and broker sync. This guide explains how to configure them.

## Where Settings Go

API keys and other server settings go in your environment file:

- **Docker:** the `.env` file next to `docker-compose.yaml`. Apply changes with `docker compose up -d`.
- **Native installs:** `backend/.env`. Restart the backend after changes.

Placeholder values copied from `.env.example`, such as `your_finnhub_api_key_here`, are treated as not set, so you can leave unused keys as they are.

AI providers are the exception: they are configured in the web app, not in `.env`. See [AI Provider Configuration](#ai-provider-configuration).

## Overview

| API | Purpose | Free Tier | Self-Hosted |
|-----|---------|-----------|-------------|
| Finnhub | Real-time quotes, CUSIP resolution, sector analysis (default market data provider) | Limited (60 calls/min) | Recommended; chart candles need a paid plan |
| Financial Modeling Prep (FMP) | Alternative market data provider | Varies by plan | Optional |
| Databento | CME futures data for charts, MAE/MFE, replay, and backtesting | Signup credits | Optional |
| Yahoo Finance | No-cost chart fallback for equities, futures, and forex | No key required | Enabled by default |
| Alpha Vantage | Chart visualization (fallback) | 25 calls/day | Optional |
| OpenFIGI | CUSIP resolution | 25,000/month | Recommended |
| CoinGecko | Cryptocurrency prices and charts | Works without a key | Optional |
| Alpaca Market Data | Live option quotes for open positions | Free account | Optional |
| Various AI Providers | AI recommendations and analysis (configured in the app) | Varies | Optional |
| Schwab | Automatic trade syncing | Free (requires developer account) | Optional |
| IBKR | Automatic trade syncing | Free (requires Flex Query setup) | Optional |
| Trading 212 | Automatic trade syncing | Free (requires an account API key) | Optional |
| TradeStation, Alpaca, Webull, Tradovate | Automatic trade syncing via OAuth | Requires app credentials from the broker | Optional |

## Finnhub API (Recommended)

Finnhub provides real-time market data, CUSIP resolution, and sector analysis. It is the default market data provider.

!!! note "Free and paid Finnhub plans"
    The Finnhub free tier covers real-time quotes, company profiles, and CUSIP lookups. Candle (chart) data needs a paid [Finnhub plan](https://finnhub.io/pricing). Without one, charts fall back to Yahoo Finance and Alpha Vantage (see [Chart Data](#chart-data-self-hosted)).

### Setup

1. Visit [Finnhub.io](https://finnhub.io/register)
2. Sign up for an account
3. Generate an API key from your dashboard
4. Add to your `.env` file:

```env
FINNHUB_API_KEY=your_finnhub_api_key
```

### Features Enabled

- **Real-time Stock Quotes**: Live market data for open position tracking and price alerts
- **Chart Data**: Candlestick charts (paid Finnhub plans)
- **CUSIP to Ticker Resolution**: Symbol search and identification
- **Sector Analysis**: Industry-based performance breakdown

### Rate Limits

Set these to match your Finnhub plan. If they are not set, TradeTally uses the free plan limits.

```env
# Free: 60/min, 1/sec | Basic: 150/min, 30/sec | Professional: 300/min, 60/sec
FINNHUB_RATE_LIMIT_PER_MINUTE=60
FINNHUB_RATE_LIMIT_PER_SECOND=1
```

### Priority in System

1. Real-time quotes (primary source)
2. CUSIP resolution (first lookup after the cache)
3. Sector data for analytics

## Choosing a Market Data Provider

`MARKET_DATA_PROVIDER` selects the instance-wide market data provider used for quotes and charts. Supported values are `finnhub` (default) and `fmp`.

```env
MARKET_DATA_PROVIDER=finnhub
```

### Financial Modeling Prep (Optional)

To use Financial Modeling Prep instead of Finnhub:

1. Get an API key at [Financial Modeling Prep](https://site.financialmodelingprep.com/developer/docs)
2. Add to your `.env` file:

```env
MARKET_DATA_PROVIDER=fmp
FMP_API_KEY=your_fmp_api_key
```

You can also set `FMP_RATE_LIMIT_PER_MINUTE` (default `60`) and `FMP_RATE_LIMIT_PER_SECOND` (default `5`) to match your FMP plan.

## Databento (Optional, Futures)

Databento provides CME futures data (continuous front-month). When configured, it is the first source TradeTally uses for futures charts, and it also enables futures MAE/MFE, trade replay, and backtesting.

1. Create an account at [Databento](https://databento.com/) (signup includes free credits)
2. Add to your `.env` file:

```env
DATABENTO_API_KEY=your_databento_api_key
```

## Yahoo Finance Fallback (Self-Hosted)

Self-hosted instances use Yahoo Finance as a no-cost chart fallback when the configured providers cannot serve candles. It needs no API key and covers equities, futures, and forex, including intraday bars for recent trades. Configured providers are always tried first.

To turn it off:

```env
YAHOO_FINANCE_ENABLED=false
```

## Chart Window

The daily chart window is set in days before and after the trade. Raise these if your provider serves more history than the free tiers. Values must be whole numbers from 1 to 1825; anything else falls back to the default.

```env
CHART_DAILY_LOOKBACK_DAYS=30
CHART_DAILY_LOOKAHEAD_DAYS=10
```

## Alpha Vantage API (Optional)

Alpha Vantage is the last chart fallback for equities.

### Setup

1. Visit [Alpha Vantage](https://www.alphavantage.co/support/#api-key)
2. Sign up for a free account
3. Generate an API key
4. Add to your `.env` file:

```env
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key
```

### Features Enabled

- **Interactive Candlestick Charts**: Visual trade analysis
- **Historical Market Data**: Daily stock prices
- **Trade Performance Overlay**: Entry/exit indicators with P&L
- **Free Tier**: 25 API calls/day, 5 calls/minute
- **Smart Caching**: Reduces API usage

### Intraday Data (Premium Keys Only)

Alpha Vantage intraday data (`TIME_SERIES_INTRADAY`) is a premium endpoint and is off by default. On a free key, the attempt fails and still counts against the 25-request daily allowance. Enable it only with a premium key:

```env
ALPHA_VANTAGE_INTRADAY_ENABLED=true
```

## OpenFIGI API (Recommended)

OpenFIGI provides reliable CUSIP-to-ticker mapping using Bloomberg's database.

### Setup

1. Visit [OpenFIGI](https://www.openfigi.com/)
2. Sign up for a free account (optional but recommended)
3. Generate an API key from your account dashboard
4. Add to your `.env` file:

```env
OPENFIGI_API_KEY=your_openfigi_api_key
```

### Features Enabled

- **Reliable CUSIP Resolution**: Bloomberg's official mapping service
- **High Accuracy**: Industry-standard financial data
- **Free Tier**: 25,000 requests/month without key, unlimited with free account
- **Real Financial Data**: Actual securities database
- **Multiple Asset Types**: Stocks, bonds, options, and other securities

### Why OpenFIGI?

OpenFIGI is the **recommended CUSIP resolution method** because:

- No AI hallucinations or guessing
- Real-time access to Bloomberg's securities database
- High accuracy for all security types
- Free and reliable

## AI Provider Configuration

AI features are configured in the web interface under **Settings** > **AI & Integrations**, not through environment variables. The `GEMINI_API_KEY` setting (and the Gemini prompt in `quick-deploy.sh`) does not power the AI features; save a key in the app instead.

- **AI Provider Settings**: each user can choose a provider, model, and API key. Users who leave these empty use the admin defaults.
- **Admin AI Provider Settings**: admins set the default provider for all users (see [Administration](../deployment/admin.md#ai-provider-defaults)).
- **CUSIP AI Provider Settings**: a separate provider can be set for AI CUSIP lookups. **Admin CUSIP AI Provider Settings** sets the default for all users.
- **Analysis instructions**: optional instructions that personalize trade reviews and performance analysis.

### Supported Providers

- **Google Gemini**
- **Anthropic Claude**
- **OpenAI**
- **DeepSeek**
- **Kimi**
- **Perplexity AI**
- **Ollama** - Self-hosted local models
- **LM Studio** - Self-hosted local models
- **Custom (OpenAI-compatible)** - Any endpoint that implements the OpenAI chat completions API
- **OpenAI Codex CLI** and **Claude CLI** - Native installs only (see below)
- **Local (Legacy)** - Older local endpoint option

### Setup

1. Navigate to **Settings** > **AI & Integrations**
2. In **AI Provider Settings**, select your provider
3. Optionally enter a model name (required for **Custom**)
4. Enter your API key, or the API URL for Ollama, LM Studio, and Custom
5. Click **Save AI Settings**

!!! note "Gemini model names"
    If the saved Gemini model is a display name or a retired model ID, TradeTally resolves it against the models your API key can use and otherwise uses the newest stable Flash model.

### Local and Private-Network AI Endpoints

Ollama, LM Studio, and Local (Legacy) must use a `localhost` or loopback URL. A Custom provider can point at a public endpoint, or at a loopback or private-network address (RFC1918, Docker networks, IPv6 unique-local).

Local and private endpoints are controlled by `ALLOW_LOCAL_AI_ENDPOINTS`:

```env
ALLOW_LOCAL_AI_ENDPOINTS=true
```

- The shipped `.env.example` and `docker-compose.yaml` set it to `false`, so set it to `true` to use Ollama, LM Studio, or a Custom endpoint on your network.
- Keep it `false` on shared or multi-user deployments where you do not want users to send requests into the server's private network.

For Ollama, enter the server URL such as `http://localhost:11434`. TradeTally sends requests to Ollama's OpenAI-compatible `/v1/chat/completions` endpoint, and a base URL or an old `/api/generate` URL is normalized automatically. LM Studio base URLs are normalized the same way.

!!! tip "Ollama with Docker"
    Inside the TradeTally container, `localhost` refers to the container itself. To reach an Ollama server running on the Docker host or another machine on your network, select **Custom (OpenAI-compatible)**, set the API URL to the server's private address (for example `http://192.168.1.50:11434/v1`), enter the exact model name, and set `ALLOW_LOCAL_AI_ENDPOINTS=true`.

### Codex CLI and Claude CLI (Native Installs)

On native (non-Docker) installs, admins and owners can select **OpenAI Codex CLI** or **Claude CLI**. TradeTally runs `codex exec` or `claude -p` on the backend host using that CLI's saved authentication, so no API key is entered in TradeTally. The executable must be installed and authenticated for the operating system account that runs the backend. These providers are not included in the standard Docker image.

```env
# Optional: full paths if the executables are not on the backend's PATH
CODEX_CLI_PATH=/usr/local/bin/codex
CLAUDE_CLI_PATH=/usr/local/bin/claude
# Per-request timeout in milliseconds (default 300000 = 5 minutes)
AI_CLI_TIMEOUT_MS=300000
```

### Response Times and Limits

- AI recommendations wait up to 10 minutes for a response, so slow local models on older hardware can finish. If you run TradeTally behind your own reverse proxy, raise its read timeout as described in [Docker Deployment](../deployment/docker.md#proxy-timeouts-for-ai-requests).
- Journal AI analysis uses the selected model's maximum output length by default. Set `JOURNAL_AI_MAX_TOKENS` to a positive number to cap it; `0` or blank means no cap.

### Features Enabled

- **AI-Powered Trading Recommendations**: Personalized analysis
- **Journal Analysis**: AI review of journal entries
- **Sector Performance Analysis**: Industry-specific insights
- **Trading Pattern Analysis**: Identify strengths and weaknesses
- **Multiple Provider Support**: Choose the best AI for your needs

!!! warning "AI CUSIP Resolution"
    AI CUSIP resolution is **disabled by default** due to reliability concerns. See the warning section below.

## AI CUSIP Resolution (Advanced Users Only)

!!! danger "Reliability Warning"
    AI CUSIP resolution is **disabled by default** and should only be enabled by advanced users who understand the limitations.

### Limitations

- **Unreliable Results**: AI models frequently return incorrect ticker mappings
- **Self-Hosted Issues**: Local models cannot access real financial databases
- **Static LLM Limitations**: Training data cutoffs cause issues with recent changes
- **Hallucination Risk**: AI may guess popular symbols for unknown CUSIPs
- **Data Integrity**: Incorrect mappings can corrupt your trade data

### When AI CUSIP Might Work

- **Perplexity AI Recommended**: Actively searches web for current mappings
- **Cloud-based AI only**: OpenAI, Anthropic Claude, Google Gemini, Perplexity
- **Manual Verification**: You verify every AI-resolved CUSIP
- **Test Environment**: You can afford incorrect data

### To Enable AI CUSIP Resolution

```env
# Only enable if you understand the risks
ENABLE_AI_CUSIP_RESOLUTION=true
```

### Recommended Alternative

Instead of AI CUSIP resolution, use:

1. **OpenFIGI API** (reliable, free, industry standard)
2. **Manual mapping** through the import interface
3. **Broker-specific formats** that include ticker symbols

## Broker Sync Configuration

TradeTally supports automatic trade syncing from supported brokers. All broker sync connections require the `BROKER_ENCRYPTION_KEY` to encrypt stored credentials.

### Encryption Key (Required for All Broker Sync)

Generate an encryption key and add it to your `.env`:

```bash
# Generate encryption key
openssl rand -hex 32
```

```env
BROKER_ENCRYPTION_KEY=your_generated_32_byte_hex_key
```

!!! warning "Security"
    The `BROKER_ENCRYPTION_KEY` is used to encrypt broker credentials and OAuth tokens stored in your database. Keep it secure and never share it. If you change this key, existing broker connections will need to be re-authenticated.

!!! danger "Missing Encryption Key"
    If `BROKER_ENCRYPTION_KEY` is not set, broker sync connections will fail with the error: `BROKER_ENCRYPTION_KEY environment variable is not set`. This applies to all brokers (IBKR, Schwab, etc.).

### Interactive Brokers (IBKR)

IBKR sync uses Flex Queries to retrieve trade data.

**Prerequisites:**

1. **IBKR Account** with Client Portal access
2. **Flex Query** configured (see [Importing Trades - IBKR](../usage/importing-trades.md) for Flex Query setup)
3. **Flex Query Token** generated in IBKR Account Management
4. **`BROKER_ENCRYPTION_KEY`** set in your `.env` file

**Setup:**

1. Log into [IBKR Client Portal](https://www.interactivebrokers.com)
2. Navigate to **Settings** > **Reporting** > **Flex Queries**
3. Create or use an existing Activity Flex Query
4. Generate a **Flex Web Service Token** under **Settings** > **Reporting** > **FlexWeb Service**
5. In TradeTally, go to **Import** > **Broker Sync** and add an IBKR connection
6. Enter your Flex Query Token and Query ID

**Features Enabled:**

- **Automatic Trade Import**: Sync trades from your IBKR account via Flex Queries
- **Scheduled Syncing**: Configure daily, hourly, or manual sync
- **Secure Credential Storage**: Flex Query tokens encrypted at rest

### Schwab

Schwab sync uses OAuth for authenticated access to trade data.

**Prerequisites:**

1. **HTTPS Domain**: Schwab requires HTTPS callback URLs
2. **Schwab Developer Account**: Register at [developer.schwab.com](https://developer.schwab.com)
3. **`BROKER_ENCRYPTION_KEY`** set in your `.env` file

**Setup:**

1. Register an app at [Schwab Developer Portal](https://developer.schwab.com)
2. Set the callback URL to: `https://your-domain.com/api/broker-sync/connections/schwab/callback`
3. Add Schwab credentials to your `.env`:

```env
SCHWAB_CLIENT_ID=your_schwab_app_client_id
SCHWAB_CLIENT_SECRET=your_schwab_app_client_secret
SCHWAB_REDIRECT_URI=https://your-domain.com/api/broker-sync/connections/schwab/callback
```

**Features Enabled:**

- **Automatic Trade Import**: Sync trades from your Schwab account
- **Scheduled Syncing**: Configure daily, hourly, or manual sync
- **Secure Token Storage**: OAuth tokens encrypted at rest

### Trading 212

Trading 212 sync uses an API key and secret created by the user in Trading 212. There are no server-wide Trading 212 credentials to add to `.env`.

**Prerequisites:**

1. A Trading 212 Invest or Stocks ISA account; CFD accounts are not supported by the public API
2. A Trading 212 API key pair with account and historical-order read access
3. `BROKER_ENCRYPTION_KEY` set in your `.env` file

**Setup:**

1. Generate an API key pair in Trading 212 account settings.
2. In TradeTally, go to **Import** > **Broker Sync**.
3. Select **Trading 212** and choose the matching live or demo environment.
4. Enter the API key and secret, then configure the initial sync range and schedule.

**Features Enabled:**

- Filled-order and fractional-share import
- Live and demo account connections
- Manual or scheduled syncing
- Encrypted credential storage

### TradeStation, Alpaca, Webull, and Tradovate (OAuth)

These brokers connect through OAuth, so the server needs app credentials from each broker. Register an app with the broker, set the callback URL shown below, and add the credentials to your `.env`:

```env
# TradeStation - register at https://api.tradestation.com
TRADESTATION_CLIENT_ID=
TRADESTATION_CLIENT_SECRET=
TRADESTATION_REDIRECT_URI=https://your-domain.com/api/broker-sync/connections/tradestation/callback

# Alpaca - register at https://alpaca.markets
ALPACA_CLIENT_ID=
ALPACA_CLIENT_SECRET=
ALPACA_REDIRECT_URI=https://your-domain.com/api/broker-sync/connections/alpaca/callback

# Webull - request Webull Connect API credentials from connect.api@webull-us.com
WEBULL_CLIENT_ID=
WEBULL_CLIENT_SECRET=
# App key and secret issued with your Connect application (used to sign requests)
WEBULL_APP_KEY=
WEBULL_APP_SECRET=
WEBULL_REDIRECT_URI=https://your-domain.com/api/broker-sync/connections/webull/callback
# Optional: scope issued with your credentials (default user:trade:wr)
# WEBULL_SCOPE=user:trade:wr
# Optional: use Webull's UAT environment during app approval
# WEBULL_ENVIRONMENT=uat

# Tradovate - apply through the Tradovate partner program
TRADOVATE_CLIENT_ID=
TRADOVATE_CLIENT_SECRET=
TRADOVATE_REDIRECT_URI=https://your-domain.com/api/broker-sync/connections/tradovate/callback
# live (default) or demo
TRADOVATE_ENV=live
```

`BROKER_ENCRYPTION_KEY` is also required. Alpaca offers separate **Alpaca Live** and **Alpaca Paper** connections in **Import** > **Broker Sync**.

## Other Market Data Keys (Optional)

```env
# CoinGecko - crypto prices. Works without a key at lower rate limits;
# a free Demo API key gives a stable 30 calls/min.
COINGECKO_API_KEY=

# Alpaca Market Data - live option quotes for open positions (free account)
ALPACA_API_KEY_ID=
ALPACA_API_SECRET_KEY=
```

## CUSIP Resolution Priority

TradeTally tries these sources in order and stops at the first match:

1. **Cache**: previously resolved mappings
2. **Finnhub**: symbol search, accepted only on an exact CUSIP match
3. **AI**: only when `ENABLE_AI_CUSIP_RESOLUTION=true`
4. **OpenFIGI**: Bloomberg's CUSIP-to-ticker mapping
5. **Manual entry**: map the CUSIP yourself in the import interface

Unresolved CUSIPs are cached as not found so they are not looked up repeatedly.

## Market Data Priority

### Real-time Quotes

1. **Finnhub API**: Primary source for live market data
2. **Cache**: Previously fetched quotes (1-minute cache)
3. **Fallback**: Display without real-time data if unavailable

### Chart Data (Self-Hosted)

**Stocks:**

1. Configured market data provider (Finnhub or FMP). Finnhub candle data requires a paid Finnhub plan.
2. Yahoo Finance fallback (if `YAHOO_FINANCE_ENABLED` is not `false`)
3. Alpha Vantage (daily candles unless intraday is enabled)

**Futures:**

1. Databento (if configured)
2. Configured market data provider
3. Yahoo Finance fallback

**Forex:** configured market data provider, then Yahoo Finance.

**Crypto:** CoinGecko.

Charts show which provider supplied the data, and explain why when a fallback was used. Previously fetched chart data is cached.

## Testing Your Configuration

### Test Finnhub Connection

```bash
curl "https://finnhub.io/api/v1/quote?symbol=AAPL&token=YOUR_API_KEY"
```

### Test Alpha Vantage Connection

```bash
curl "https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=AAPL&apikey=YOUR_API_KEY"
```

### Test OpenFIGI Connection

```bash
curl -X POST "https://api.openfigi.com/v3/mapping" \
  -H "Content-Type: application/json" \
  -d '[{"idType":"ID_CUSIP","idValue":"037833100"}]'
```

## Rate Limiting

All APIs implement rate limiting to prevent quota exhaustion:

- **Finnhub**: Configurable with `FINNHUB_RATE_LIMIT_PER_MINUTE` / `FINNHUB_RATE_LIMIT_PER_SECOND` (defaults to free plan limits)
- **FMP**: Configurable with `FMP_RATE_LIMIT_PER_MINUTE` / `FMP_RATE_LIMIT_PER_SECOND`
- **Alpha Vantage**: 5 calls/minute (enforced)
- **OpenFIGI**: Reasonable limits (enforced)
- **AI Providers**: Varies by provider

## Troubleshooting

### API Key Not Working

1. Verify key is correctly copied (no extra spaces)
2. Check API key is in the right `.env` file: the root `.env` for Docker, `backend/.env` for native installs
3. Run `docker compose up -d` (Docker) or restart the backend (native) after adding keys
4. Check API provider dashboard for usage limits

### CUSIP Resolution Failing

1. Ensure `FINNHUB_API_KEY` and `OPENFIGI_API_KEY` are set
2. Check internet connectivity
3. Try manual mapping as fallback
4. Review console logs for error messages

### Real-time Quotes Not Updating

1. Verify `FINNHUB_API_KEY` (or `FMP_API_KEY` with `MARKET_DATA_PROVIDER=fmp`) is set
2. Check that `ENABLE_PRICE_MONITORING` is not `false`
3. Check the backend logs for API errors or rate-limit messages
4. Confirm ticker symbols are valid (not CUSIPs)

## Cost Considerations

### Free Tier Limits

- **Finnhub**: 60 calls/minute (sufficient for most users)
- **Alpha Vantage**: 25 calls/day (limited but free)
- **OpenFIGI**: 25,000/month (very generous)
- **AI Providers**: Varies (check provider pricing)

Self-hosted instances include every feature. You provide your own API keys, so your costs depend only on the plans you choose with each provider.

## Next Steps

- [Docker Deployment](../deployment/docker.md#first-run): first run and post-install checklist
- [Administration](../deployment/admin.md): users, registration, and AI defaults
- [Features Guide](../features/dashboard.md): explore features
