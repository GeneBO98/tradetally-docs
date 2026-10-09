# Docker Deployment

Docker is the recommended way to self-host TradeTally.

This deployment path now matches the actual files in the main repository:

- `docker-compose.yaml`
- `.env.example`
- `scripts/quick-deploy.sh`

## Quick Start

### Fastest Path

```bash
git clone https://github.com/GeneBO98/tradetally.git
cd tradetally
./scripts/quick-deploy.sh
```

The script:

- creates a `tradetally-deployment/` directory (override with `TRADETALLY_DEPLOY_DIR`)
- downloads the current `docker-compose.yaml` and `.env.example` into it
- creates `.env` from `.env.example` if needed, and keeps an existing `.env` on re-runs
- generates `DB_PASSWORD`, `JWT_SECRET`, and `BROKER_ENCRYPTION_KEY` when they are blank or still placeholders
- prompts for the public URL, CORS origins, registration mode, timezone, and optional API keys (Finnhub, Alpha Vantage, OpenFIGI, Gemini)
- creates the `backend/src/logs`, `backend/src/data`, and `backend/uploads` directories used for persistent data
- pulls the image and starts the containers with Docker Compose

By default, TradeTally starts at `http://localhost:8080`.

## Manual Setup

If you want to configure things yourself instead of using the script:

```bash
git clone https://github.com/GeneBO98/tradetally.git
cd tradetally
cp .env.example .env
```

Update the important values in `.env`:

```env
DB_PASSWORD=change_this_database_password
JWT_SECRET=change_this_to_a_long_random_string
BROKER_ENCRYPTION_KEY=generate_with_openssl_rand_hex_32
INSTANCE_NAME=TradeTally
INSTANCE_URL=http://localhost:8080
FRONTEND_URL=http://localhost:8080
CORS_ORIGINS=http://localhost:8080
REGISTRATION_MODE=open
TZ=UTC
```

!!! note "CORS_ORIGINS appears twice in .env.example"
    `.env.example` ends with a second `CORS_ORIGINS=http://localhost:8080` line. The last value in the file wins, so update or remove that final line as well.

Then start the stack:

```bash
docker compose up -d
```

## Prerequisites

- Docker Engine 20.10+
- Docker Compose v2
- 2 GB+ RAM available
- 10 GB+ free disk space

## What the Official Compose File Includes

The shipped `docker-compose.yaml` starts:

- **`postgres`** (`tradetally-db`) on PostgreSQL 16
- **`app`** (`tradetally-app`) using `potentialmidas/tradetally:latest`, which serves the web UI through Nginx and runs the Node.js backend

The web UI is exposed on:

- `http://localhost:8080`

The port mapping is set directly in `docker-compose.yaml` as `"8080:80"`. To use a different host port, edit the left side of that mapping (for example `"9000:80"`).

The backend API is reached through the same web port under `/api`.

### How Environment Variables Reach the Container

The official compose file lists each environment variable explicitly in the `app` service and does not use `env_file`. Only variables named in that list are passed from `.env` into the container. Anything else you add to `.env` is ignored by the container.

The compose file passes through every setting documented in `.env.example`, including the broker OAuth credentials (Schwab, TradeStation, Alpaca, Webull), the `PLAID_*` settings, `JOURNAL_AI_MAX_TOKENS`, `DISABLE_BACKGROUND_JOBS`, and the account lockout settings. If you deployed with an older copy of `docker-compose.yaml`, download the current one so these settings reach the container.

To pass a setting that is not in the list, add it to the `app` service `environment:` block, for example:

```yaml
    environment:
      # ...existing entries...
      MY_SETTING: ${MY_SETTING:-}
```

Then apply the change with `docker compose up -d`.

## Required Settings

### Always Set

- `DB_PASSWORD`
- `JWT_SECRET`
- `INSTANCE_URL`
- `FRONTEND_URL`
- `CORS_ORIGINS`

### Required for Broker Sync

- `BROKER_ENCRYPTION_KEY`

### Required for Schwab Sync

- `SCHWAB_CLIENT_ID`
- `SCHWAB_CLIENT_SECRET`
- `SCHWAB_REDIRECT_URI`

The quick deploy script generates `BROKER_ENCRYPTION_KEY` automatically unless you provide one.

### Optional Market Data and AI Settings

These are passed through by the official compose file. See [API Configuration](../getting-started/api-keys.md) for details.

- `MARKET_DATA_PROVIDER` (`finnhub` or `fmp`), `FINNHUB_API_KEY`, `FMP_API_KEY`
- `DATABENTO_API_KEY` for CME futures data
- `YAHOO_FINANCE_ENABLED` (default `true`) for the no-cost chart fallback
- `CHART_DAILY_LOOKBACK_DAYS` and `CHART_DAILY_LOOKAHEAD_DAYS` (defaults `30` and `10`)
- `ALPHA_VANTAGE_API_KEY` and `ALPHA_VANTAGE_INTRADAY_ENABLED` (default `false`)
- `ALLOW_LOCAL_AI_ENDPOINTS` (default `false`), required for AI endpoints on your local network

### Background Services

Background services can be turned off individually by setting them to `false` in `.env`. The official compose file passes these toggles through, all defaulting to `true`:

- `ENABLE_PRICE_MONITORING`
- `ENABLE_TRADE_ENRICHMENT`
- `ENABLE_JOB_RECOVERY`
- `ENABLE_GAMIFICATION`
- `ENABLE_OPTIONS_SCHEDULER`
- `ENABLE_BACKUP_SCHEDULER`
- `ENABLE_BROKER_SYNC_SCHEDULER`
- `ENABLE_NEWS_SCHEDULER`, `ENABLE_EARNINGS_SCHEDULER`, `ENABLE_DIVIDEND_SCHEDULER`
- `ENABLE_DASHBOARD_CACHE_WARMER`
- `ENABLE_STOCK_SCANNER`
- `ENABLE_ENRICHMENT_CACHE_CLEANUP`

Set `DISABLE_BACKGROUND_JOBS=true` to turn off every background job at once.

## Common Commands

### Start

```bash
docker compose up -d
```

### Stop

```bash
docker compose down
```

### View Logs

```bash
docker compose logs -f
docker compose logs -f app
docker compose logs -f postgres
```

### Restart

```bash
docker compose restart app
```

### Update to the Latest Image

```bash
docker compose pull
docker compose up -d
```

If you deployed with `scripts/quick-deploy.sh`, re-running it downloads the latest `docker-compose.yaml` and `.env.example`, keeps your existing `.env`, and pulls the new image. Review `.env.example` after an update for new settings.

## Data Persistence

The official compose file persists data with one named volume and three bind mounts:

| Data | Host location | Container path |
|------|---------------|----------------|
| PostgreSQL data | `postgres_data` (named volume) | `/var/lib/postgresql/data` |
| Trade images, diary images, avatars | `./backend/uploads` | `/app/backend/uploads` |
| In-app backup JSON files and other runtime data | `./backend/src/data` | `/app/backend/src/data` |
| Application logs | `./backend/src/logs` | `/app/backend/src/logs` |

The bind-mount paths are relative to the directory that contains `docker-compose.yaml`. Keep those directories when you move or rebuild a deployment.

## Health Check

```bash
curl http://localhost:8080/api/health
```

Expected response when the database is reachable:

```json
{"status":"OK","timestamp":"2026-10-09T12:00:00.000Z"}
```

If the database cannot be reached, the endpoint returns HTTP 503 with `"status":"DEGRADED"`.

## Reverse Proxy / HTTPS

If you are putting TradeTally behind Nginx, Caddy, or Traefik:

1. Set `INSTANCE_URL` and `FRONTEND_URL` to your public `https://` URL.
2. Set `CORS_ORIGINS` to that same public URL (including the final `CORS_ORIGINS` line in `.env`).
3. Set `TRUST_PROXY` so the backend trusts forwarded client IPs. It accepts `true`, `false`, or a hop count such as `1`. It is disabled when unset.
4. Point the proxy at the host port published by the `app` container (`8080` by default).

The quick deploy script fills in `INSTANCE_URL`, `FRONTEND_URL`, and `CORS_ORIGINS` from the public URL you enter. It does not set `TRUST_PROXY`.

### Proxy Timeouts for AI Requests

AI analysis requests can take several minutes, especially with local models. The web app waits up to 10 minutes for AI recommendations, and the Nginx inside the TradeTally container allows 900 seconds for `/api` requests. If your external proxy uses a shorter read timeout (the Nginx default is 60 seconds), raise it so long AI requests are not cut off:

```nginx
proxy_connect_timeout 900s;
proxy_send_timeout 900s;
proxy_read_timeout 900s;
```

### Nginx Response Header Buffers

If you use an external Nginx-based reverse proxy, including Nginx Proxy Manager
or OpenResty, its default response header buffers may be too small for an
authentication response. Affected installations can show `Login failed` for a
valid email and password or return HTTP 502 during passkey login, even though
the TradeTally backend successfully authenticated the user.

Check the external proxy's error log for:

```text
upstream sent too big header while reading response header from upstream
```

If that error is present, add the following directives to the proxy host's
advanced/custom Nginx configuration, then reload the proxy:

```nginx
proxy_buffer_size 32k;
proxy_buffers 8 32k;
proxy_busy_buffers_size 64k;
```

These settings belong on the external proxy host that forwards requests to
TradeTally. They do not need to be added to the TradeTally container.

## Troubleshooting

### Port Already in Use

Change the host side of the `app` port mapping in `docker-compose.yaml` (for example `"9000:80"`), then restart:

```bash
docker compose up -d
```

### Database Container Is Healthy but App Fails

Check application logs:

```bash
docker compose logs -f app
```

The most common causes are:

- `JWT_SECRET` was left at an unsafe placeholder
- `DB_PASSWORD` does not match the database container
- `FRONTEND_URL` / `CORS_ORIGINS` do not match the actual public URL

### Broker Sync Fails Immediately

Make sure `BROKER_ENCRYPTION_KEY` is set. Broker sync will not work without it.

## Related Guides

- [Backup & Restore](backup.md)
- [API Configuration](../getting-started/api-keys.md)
- [Broker Sync](../features/broker-sync.md)
