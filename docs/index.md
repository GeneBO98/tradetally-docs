# TradeTally Documentation

Welcome to TradeTally, a trading journal and analytics platform for tracking performance, reviewing execution, and importing data across multiple brokers.

![TradeTally dashboard with open positions, the journal card, news, and daily P&L charts](assets/images/screenshots/dashboard.png)

## What is TradeTally?

TradeTally combines trade journaling, performance analytics, charts, broker imports, investing tools, and AI-assisted review in one platform. You can use the hosted version at [tradetally.io](https://tradetally.io) or run it yourself.

## Key Features

**Trades and journaling**

- **Trades**: a filterable trade list, detailed trade pages with charts, images, and chart links, manual entry, and real-time trade replay. See [Trades](features/trades.md).
- **Trading Journal**: multiple journal entries per day, a session wrap-up, and AI-assisted review. See [Trading Journal](features/journal.md).
- **Calendar**: daily and weekly P&L at a glance. See [Calendar](features/calendar.md).

**Imports and broker sync**

- **CSV Import**: import trades from Lightspeed, Charles Schwab, thinkorswim, Interactive Brokers, E*TRADE, Firstrade, Webull, TradeStation, TradingView, Tradovate, Sierra Chart, NinjaTrader, Questrade, Tastytrade, ProjectX-powered platforms, and more, or map any CSV with a custom importer. See [Importing Trades](usage/importing-trades.md).
- **Broker Sync**: automatic trade syncing from Interactive Brokers, Charles Schwab, TradeStation, Alpaca, Webull, OANDA, Trading 212, Tradovate, ProjectX, TradeLocker, Coinbase, Kraken, Hyperliquid, and tastytrade. See [Broker Sync](features/broker-sync.md).

**Reports and analytics**

- **Dashboard**: a 0-100 Performance Score, today's results, and your key metrics. See [Dashboard](features/dashboard.md).
- **Performance analytics**: win rate, P&L, hold time, sector, R-multiple, and MAE/MFE breakdowns, plus Monte Carlo equity and risk-of-ruin simulation. See [Analytics](features/analytics.md).
- **Behavioral analytics**: plain-language habit checks (revenge trading, trade size after winning streaks, holding losers too long, and early exits), plus the unified What-If Discipline Simulator, AI pattern summaries, and Strategy Builder. See [Behavioral Analytics](features/behavioral-analytics.md).
- **Edge Report**: a weekly coaching digest of your best edge and biggest leak. See [Edge Report](features/edge-report.md).
- **Tax Report**: Form 8949 and Schedule D figures with FIFO lots, wash sales, and section 1256 contracts. See [Tax Report](features/tax-report.md).

**AI**

- **AI Chat**: ask questions about your trading, filtered to the trades you choose. See [AI Chat](features/ai-chat.md).
- **AI analysis and insights**: personalized recommendations and journal analysis through cloud, local, or OpenAI-compatible AI providers. Each user can pick their own provider in [Settings](features/settings.md).

**Strategy**

- **Playbooks & Grading**: define setups and grade how well you followed them. See [Playbooks](features/playbooks.md).
- **Backtest Sandbox**: replay a past session minute by minute and practice with simulated orders. See [Backtest Sandbox](features/backtest.md).
- **Prop Firm**: track a funded or evaluation account against its daily loss limit, drawdown, and profit target, and simulate hypothetical challenges against your own trading history. See [Prop Firm](features/prop-firm.md).

**Investing and accounts**

- **Investments, Watchlists, and Retirement Planner**: holdings, screener and scanner, watchlists with price alerts, and retirement planning. See [Investments](features/investments.md), [Watchlists](features/watchlists.md), and [Retirement Planner](features/retirement.md).
- **Accounts and cashflow**: trading accounts, deposits and withdrawals, and equity history. See [Trading Accounts](features/accounts.md) and [Cashflow & Equity](features/cashflow.md).
- **Trade Allocations**: optional splitting of trades across private accounting groups.

**Community and integrations**

- **Leaderboards and achievements**: XP, levels, challenges, and anonymous rankings. See [Leaderboards](features/leaderboards.md).
- **Alerts and notifications**: price alerts by browser, email, push, and webhook. See [Alerts & Notifications](features/alerts-notifications.md).
- **Integrations, API, webhooks, and mobile app**: an Integrations Hub (Remote MCP server, `.ics` calendar feed, trade intake webhook, Telegram/Discord bots, Google Sheets/Notion sync, Oura/WHOOP wearables, Zapier), a REST API with personal API keys, webhooks, an iOS app, and PWA install support. See [Integrations](features/integrations.md), [API & Webhooks](features/api-webhooks.md), and [Mobile App & PWA](features/mobile.md).

### What's New Tours

When a release adds user-facing features, TradeTally shows a small **What's new** prompt in the corner of the app. Click **Show me** to step through the new features page by page, or **Dismiss** to hide it. Each tour shows once per account, and your choice is remembered across devices.

## Deployment Options

### Hosted

Fully hosted at [tradetally.io](https://tradetally.io).

**Demo account:**

- Username: demo@example.com
- Password: DemoUser25

### Self-Hosted

Free, open-source deployment with every feature included. For nearly all self-hosted installs, Docker is the recommended path.

!!! note "API requirements"
    For full feature access such as real-time quotes, advanced charts, and sector analysis, configure external API keys after install. See [API Configuration](getting-started/api-keys.md).

## Getting Started

<div class="grid cards" markdown>

- :material-rocket-launch: **[Quick Start (Docker)](deployment/docker.md)**

    Recommended for most self-hosted users. Includes the interactive `scripts/quick-deploy.sh` setup flow.

- :material-tools: **[Native Installation](getting-started/installation.md)**

    Source-based install for local development or custom non-Docker environments.

- :material-key-variant: **[API Configuration](getting-started/api-keys.md)**

    Configure market data providers, OpenFIGI, broker sync, and AI providers.

- :material-cog: **[Settings](features/settings.md)**

    Analytics preferences, default stops, AI provider, privacy, and data export.

- :material-shield-account: **[Administration](deployment/admin.md)**

    Manage users and server-wide settings on a self-hosted instance.

- :material-backup-restore: **[Backup & Restore](deployment/backup.md)**

    Back up databases, uploads, and runtime data safely.

</div>

## Community & Support

- **Forum**: [TradeTally Forum](https://tradetally.io/forum)
- **GitHub**: [GeneBO98/tradetally](https://github.com/GeneBO98/tradetally)
- **Docker Hub**: [potentialmidas/tradetally](https://hub.docker.com/r/potentialmidas/tradetally)
- **iOS App**: [App Store](https://apps.apple.com/us/app/tradetally/id6748022992)

## Technology Stack

**Backend**: Node.js, Express, PostgreSQL  
**Frontend**: Vue.js 3, Tailwind CSS, Pinia  
**APIs**: Finnhub, Financial Modeling Prep, Databento, Yahoo Finance, Alpha Vantage, OpenFIGI, configurable AI providers  
**Infrastructure**: Docker, Nginx
