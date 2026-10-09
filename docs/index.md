# TradeTally Documentation

Welcome to TradeTally, a trading journal and analytics platform for tracking performance, reviewing execution, and importing data across multiple brokers.

![TradeTally Dashboard](https://github.com/user-attachments/assets/4c261e64-6308-4122-b229-3ccc211228be)

## What is TradeTally?

TradeTally combines trade journaling, performance analytics, charts, broker imports, watchlists, and AI-assisted review in one self-hosted or hosted platform.

## Key Features

- **Multi-Broker Imports** - Import trades from Lightspeed, Charles Schwab, ThinkorSwim, IBKR, E*TRADE, Firstrade, Webull, TradeStation, TradingView, Tradovate, Sierra Chart, NinjaTrader, Questrade, Tastytrade, ProjectX, and more, or map any CSV with a custom importer
- **Broker Sync** - Automatic trade syncing from IBKR, Schwab, Trading 212, TradeStation, Alpaca, and Webull
- **Real-time Market Data** - Live quotes and unrealized P&L tracking with Finnhub or Financial Modeling Prep
- **AI-Powered Analytics** - Personalized trading recommendations and journal analysis through cloud, local, or OpenAI-compatible AI providers
- **Comprehensive Analytics** - Dashboard, win rate, P&L, hold time, sector, and behavioral breakdowns
- **Trade Chart Visualization** - Interactive candlestick charts with entry and exit markers, including futures and open positions
- **Trading Journal** - Multiple journal entries per day with AI-assisted review
- **Trade Allocations** - Optional splitting of trades across private accounting groups
- **Gamification & Leaderboards** - Achievements, weekly and monthly challenges, rankings, and milestones
- **Behavioral Analytics** - Revenge trading, overconfidence, and other pattern analysis

## Deployment Options

### SaaS Platform

Fully hosted solution at [tradetally.io](https://tradetally.io).

**Demo Account:**
- Username: demo@example.com
- Password: DemoUser25

### Self-Hosted

Free, open-source deployment with all Pro features unlocked by default. For nearly all self-hosted installs, Docker is the recommended path.

!!! note "API Requirements"
    For full feature access such as real-time quotes, advanced charts, and sector analysis, configure external API keys after install. See [API Configuration](getting-started/api-keys.md).

## Getting Started

<div class="grid cards" markdown>

- :material-rocket-launch: **[Quick Start (Docker)](deployment/docker.md)**

    Recommended for most self-hosted users. Includes the interactive `scripts/quick-deploy.sh` setup flow.

- :material-tools: **[Native Installation](getting-started/installation.md)**

    Source-based install for local development or custom non-Docker environments.

- :material-key-variant: **[API Configuration](getting-started/api-keys.md)**

    Configure market data providers, OpenFIGI, broker sync, and AI providers.

- :material-backup-restore: **[Backup & Restore](deployment/backup.md)**

    Learn how to back up databases, uploads, and runtime data safely.

</div>

## Community & Support

- **Forum**: [TradeTally Discourse](https://forum.tradetally.io)
- **GitHub**: [GeneBO98/tradetally](https://github.com/GeneBO98/tradetally)
- **Docker Hub**: [potentialmidas/tradetally](https://hub.docker.com/r/potentialmidas/tradetally)
- **iOS App**: [App Store](https://apps.apple.com/us/app/tradetally/id6748022992)

## Technology Stack

**Backend**: Node.js, Express, PostgreSQL  
**Frontend**: Vue.js 3, Tailwind CSS, Pinia  
**APIs**: Finnhub, Financial Modeling Prep, Databento, Yahoo Finance, Alpha Vantage, OpenFIGI, configurable AI providers  
**Infrastructure**: Docker, Nginx
