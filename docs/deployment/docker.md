# Docker Deployment

Docker is the recommended way to self-host TradeTally. The official setup uses two files from the main repository:

- `docker-compose.yaml`, which runs PostgreSQL and the TradeTally app
- `.env.example`, the template for your `.env` settings file

## Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.24 or newer (`docker compose version`)
- 2 GB+ RAM available
- 10 GB+ free disk space

The image is published for `linux/amd64` and `linux/arm64`, so it runs on standard servers, Apple Silicon, and ARM boards.

## Quick Start

### Option 1: Quick Deploy Script

```bash
git clone https://github.com/GeneBO98/tradetally.git
cd tradetally
./scripts/quick-deploy.sh
```

The script:

- creates a `tradetally-deployment/` directory (override with `TRADETALLY_DEPLOY_DIR`) and works inside it
- downloads the current `docker-compose.yaml` and `.env.example` into it
- creates `.env` from `.env.example`, or keeps an existing `.env` on re-runs
- generates `DB_PASSWORD`, `JWT_SECRET`, and `BROKER_ENCRYPTION_KEY` when they are blank or still placeholders
- prompts for the public URL, the frontend URL, extra CORS origins, the browser API URL, the registration mode, the timezone, and optional Finnhub, Alpha Vantage, OpenFIGI, and Gemini keys
- creates the `backend/src/logs`, `backend/src/data`, and `backend/uploads` directories used for persistent data
- pulls the image and starts the containers

Accept the default browser API URL. The published image always calls the API at `/api` on the same origin, so that value has no effect on Docker installs. The Gemini key prompt is also optional: AI features use the provider and key you save in the app (see [AI Provider Configuration](../getting-started/api-keys.md#ai-provider-configuration)).

When the script finishes, open the URL you entered (default `http://localhost:8080`) and continue with [First Run](#first-run).

!!! note "Re-running the script"
    Each run downloads a fresh `docker-compose.yaml`, which replaces any edits you made to it (such as a pinned image tag or a different port). Your `.env` is kept.

### Option 2: Manual Setup

Download the two files into an empty directory:

```bash
mkdir tradetally && cd tradetally
curl -fsSL -o docker-compose.yaml https://raw.githubusercontent.com/GeneBO98/tradetally/refs/heads/main/docker-compose.yaml
curl -fsSL -o .env https://raw.githubusercontent.com/GeneBO98/tradetally/main/.env.example
mkdir -p backend/src/logs backend/src/data backend/uploads
```

Generate the secrets:

```bash
openssl rand -hex 16   # use for DB_PASSWORD
openssl rand -hex 32   # use for JWT_SECRET
openssl rand -hex 32   # use for BROKER_ENCRYPTION_KEY
```

Edit `.env` and set at least these values. The template ships with `https://your-domain.com` placeholders and an example `JWT_SECRET`, so replace them all:

```env
DB_PASSWORD=<first generated value>
JWT_SECRET=<second generated value>
BROKER_ENCRYPTION_KEY=<third generated value>
INSTANCE_URL=http://localhost:8080
FRONTEND_URL=http://localhost:8080
CORS_ORIGINS=http://localhost:8080
TZ=UTC
```


Start the stack:

```bash
docker compose up -d
docker compose logs -f app
```

The first start pulls the image and runs the database migrations, which can take a minute. Then open `http://localhost:8080`.

## First Run

1. Open TradeTally in your browser. On the sign-in page, select **create a new account**.
2. Register your account. **The first account registered on a new instance becomes the administrator.** It is verified automatically and never needs approval, whatever `REGISTRATION_MODE` is set to.
3. Decide who else may sign up with `REGISTRATION_MODE`: `open` (anyone), `approval` (an admin approves new accounts), or `disabled` (no new sign-ups). See [Administration](admin.md#registration-modes).

After that, a typical checklist:

- Add market data keys (at least `FINNHUB_API_KEY`) in `.env`. See [API Configuration](../getting-started/api-keys.md).
- Set a default AI provider for all users under **Settings** > **AI & Integrations** > **Admin AI Provider Settings**. See [Administration](admin.md#ai-provider-defaults).
- Configure [email](#email-smtp) if you want password resets and email verification.
- Turn on scheduled in-app backups under **Admin** > **Backups**, and plan host-level backups. See [Backup & Restore](backup.md).
- Import your trades from **Import** > **CSV Import**, or connect a broker under **Import** > **Broker Sync**.

## What the Compose File Runs

The official `docker-compose.yaml` starts two containers:

- **`postgres`** (`tradetally-db`): PostgreSQL 16
- **`app`** (`tradetally-app`): the `potentialmidas/tradetally:latest` image. Inside it, an Nginx server serves the web app on port 80 and forwards `/api` requests to the Node.js backend.

The web app is published on host port **8080** through the mapping `"8080:80"`. To use a different port, change the left side of that mapping (for example `"9000:80"`) and run `docker compose up -d`. If you change the port, update `INSTANCE_URL`, `FRONTEND_URL`, and `CORS_ORIGINS` to match.

### Data Persistence

Data is kept outside the containers with one named volume and four bind mounts:

| Data | Host location | Container path |
|------|---------------|----------------|
| PostgreSQL data | `postgres_data` (named volume) | `/var/lib/postgresql/data` |
| Trade images, diary images, avatars | `./backend/uploads` | `/app/backend/uploads` |
| In-app backup files and other runtime data | `./backend/src/data` | `/app/backend/src/data` |
| Application logs | `./backend/src/logs` | `/app/backend/src/logs` |
| APNs push key (read-only, optional) | the file named by `APNS_KEY_PATH` | `/run/secrets/tradetally-apns-key.p8` |

Bind-mount paths are relative to the directory that holds `docker-compose.yaml`. Keep those directories, and the `postgres_data` volume, when you move or rebuild a deployment.

### Health Check

```bash
curl http://localhost:8080/api/health
```

Expected response when the database is reachable:

```json
{"status":"OK","timestamp":"2026-12-02T12:00:00.000Z"}
```

If the database cannot be reached, the endpoint returns HTTP 503 with `"status":"DEGRADED"`.

## Configuration

### How Environment Variables Reach the Container

Settings in `.env` are passed to the app container. After you change `.env`, apply it with:

```bash
docker compose up -d
```

Docker Compose recreates the app container with the new values. A plain `docker compose restart` does not re-read `.env`.

If a value contains spaces, wrap it in double quotes, for example `PRICE_HISTORY_BACKFILL_CRON="30 2 * * *"`. Keep comments on their own lines: Docker Compose reads `KEY=   # note` as the value `# note`.

### Required Settings

| Setting | Purpose |
|---------|---------|
| `DB_PASSWORD` | PostgreSQL password. Compose refuses to start without it. |
| `JWT_SECRET` | Signs login tokens. Must be at least 16 characters; use a long random value. |
| `FRONTEND_URL` | The exact URL users open in the browser. See below. |
| `INSTANCE_URL` | Public URL of the instance, used for links and mobile app discovery. Usually the same as `FRONTEND_URL`. |
| `BROKER_ENCRYPTION_KEY` | Encrypts broker credentials, Plaid tokens, and saved AI API keys. Required for broker sync. Generate with `openssl rand -hex 32`. |

!!! warning "Keep BROKER_ENCRYPTION_KEY and JWT_SECRET"
    If `BROKER_ENCRYPTION_KEY` changes, existing broker connections must be reconnected and saved AI keys re-entered. If `JWT_SECRET` changes, everyone is signed out. Store both somewhere safe outside the server.

### FRONTEND_URL and CORS

The backend accepts browser requests only from `FRONTEND_URL` and the comma-separated origins in `CORS_ORIGINS`. Requests from any other origin get HTTP 403 with `Origin is not allowed`.

`FRONTEND_URL` must match the browser's address bar origin exactly:

- the same scheme (`http` or `https`)
- the same host name (`localhost`, an IP address, or your domain are all different origins)
- the port, if it is not 80 or 443 (for example `:8080`)
- no trailing slash and no path

| Browser address | `FRONTEND_URL` |
|-----------------|----------------|
| `http://localhost:8080` | `http://localhost:8080` |
| `http://192.168.1.20:8080` | `http://192.168.1.20:8080` |
| `https://trades.example.com` | `https://trades.example.com` |

If people reach the same instance by more than one address (for example a LAN IP and a domain), put the extra origins in `CORS_ORIGINS`. `FRONTEND_URL` is also used for links in emails, so set it to the address users should follow.

### Database Password

`DB_PASSWORD` sets the PostgreSQL password only when the `postgres_data` volume is created for the first time. Changing it later in `.env` does not change the password stored in the database, and the app then fails to connect.

To change the password on an existing install, change it inside PostgreSQL first, then update `.env` and recreate the app:

```bash
docker exec -it tradetally-db psql -U trader -d tradetally \
  -c "ALTER USER trader WITH PASSWORD 'new_password_here';"
docker compose up -d
```

Use your `DB_USER` and `DB_NAME` values if you changed them from the defaults (`trader` and `tradetally`).

### Database Migrations

The app applies database migrations automatically every time it starts, so updating the image is enough to upgrade the schema. Set `RUN_MIGRATIONS=false` only if you run migrations yourself.

### Email (SMTP)

Email is optional. TradeTally sends mail through any SMTP server.

```env
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USER=smtp_username
EMAIL_PASS=smtp_password
EMAIL_FROM=noreply@example.com
```

- `EMAIL_HOST`, `EMAIL_USER`, and `EMAIL_PASS` must all be set for email to be on. If only some are set, email stays off and a warning is logged at startup.
- `EMAIL_PORT` 465 uses implicit TLS. Other ports (such as 587) use STARTTLS when the server offers it.
- `EMAIL_FROM` must be a plain address such as `noreply@example.com`. A display-name form like `TradeTally <noreply@example.com>`, or an address on a non-public domain such as `.local` or `.lan`, fails validation and the app will not start. The same rule applies to `SUPPORT_EMAIL`.
- `EMAIL_FROM_TRANSACTIONAL` optionally overrides the sender for account emails.

What changes when email is configured:

| | Email off | Email on |
|---|---|---|
| New accounts | Verified automatically | Must confirm their email address (the first account is always verified) |
| Password reset | No reset emails | Reset links are emailed |
| Account lockout | Off | After `ACCOUNT_LOCKOUT_MAX_ATTEMPTS` failed logins (default 10) the account locks and an unlock link is emailed |

Lockout is only enforced when email works, so an instance without SMTP cannot lock its only admin out. Admins can also mark accounts verified from **Admin** > **Users**.

### Background Services

Background services are on by default. Turn one off by setting it to `false` in `.env`:

| Setting | What it runs |
|---------|--------------|
| `ENABLE_PRICE_MONITORING` | Live price polling for price alerts and open positions. Needs a market data key. |
| `ENABLE_TRADE_ENRICHMENT` | Background enrichment of imported trades (CUSIP resolution, classification, news). |
| `ENABLE_JOB_RECOVERY` | Resets stuck background jobs. |
| `ENABLE_GAMIFICATION` | Achievements, challenges, and leaderboards. |
| `ENABLE_WEEKLY_DIGESTS` | Weekly trade summary emails. |
| `ENABLE_PRICE_HISTORY_SCHEDULER` | Nightly price history backfill for portfolio history. The schedule is `PRICE_HISTORY_BACKFILL_CRON` (default `30 2 * * *`). |
| `ENABLE_OPTIONS_SCHEDULER` | Closes expired options positions. |
| `ENABLE_BACKUP_SCHEDULER` | Scheduled in-app backups. |
| `ENABLE_BROKER_SYNC_SCHEDULER` | Scheduled broker syncs. |
| `ENABLE_PLAID_SYNC_SCHEDULER` | Daily refresh of linked Plaid connections. |
| `ENABLE_CATEGORY_SCHEDULER` | Looks up industry and sector data for traded symbols. |
| `ENABLE_DIVIDEND_SCHEDULER` | Dividend data updates. |
| `ENABLE_EARNINGS_SCHEDULER` | Earnings calendar updates. |
| `ENABLE_NEWS_SCHEDULER` | News updates for held and watched symbols. |
| `ENABLE_DASHBOARD_CACHE_WARMER` | Keeps dashboard caches warm and refreshes mobile widgets. |
| `ENABLE_STOCK_SCANNER` | The quarterly 8 Pillars stock scan and its daily catch-up check. |
| `ENABLE_ENRICHMENT_CACHE_CLEANUP` | Removes old cached enrichment data. |
| `ENABLE_ACTIVITY_TRACKING` | Records user activity used by admin metrics. |
| `ENABLE_WEB_MENTION_SCHEDULER` | Fetches sources and evaluates Web Mentions rules. |

Set `DISABLE_BACKGROUND_JOBS=true` to turn off all of these at once, for example on a low-memory machine.

### Other Settings

These are optional. Defaults are shown where they apply. Market data and broker API keys are covered in [API Configuration](../getting-started/api-keys.md).

**Core**

| Setting | Default | Description |
|---------|---------|-------------|
| `TZ` | `UTC` in compose | Server timezone. Affects schedules and admin "today" metrics. |
| `INSTANCE_NAME` | `TradeTally` | Display name of the instance. |
| `CORS_ORIGINS` | empty | Extra allowed browser origins, comma-separated. |
| `RUN_MIGRATIONS` | `true` | Apply database migrations at startup. |
| `LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARN`, or `ERROR`. |
| `DB_POOL_SIZE` | `50` | Maximum database connections the app opens. |
| `MAX_FILE_SIZE` | `52428800` (50 MB) | Upload limit in bytes for imports. Also the default limit for backup restores. |
| `TRUST_PROXY` | unset | Which proxy hops to trust for client IPs. See [Reverse Proxy / HTTPS](#reverse-proxy-https). |
| `ENABLE_V1_WEBHOOKS` | `false` | Deliver events to webhooks registered through the v1 API (`/api/v1/webhooks`). |

**Authentication and sessions**

| Setting | Default | Description |
|---------|---------|-------------|
| `REGISTRATION_MODE` | `open` | `open`, `approval`, or `disabled`. See [Administration](admin.md#registration-modes). |
| `ACCESS_TOKEN_EXPIRE` | `15m` | Lifetime of mobile app access tokens. |
| `REFRESH_TOKEN_EXPIRE` | `30d` | Lifetime of mobile app refresh tokens. |
| `ACCOUNT_LOCKOUT_ENABLED` | `true` | Lock accounts after repeated failed logins (only when email is configured). |
| `ACCOUNT_LOCKOUT_MAX_ATTEMPTS` | `10` | Failed logins before lockout. |
| `ACCOUNT_LOCKOUT_DURATION_MINUTES` | `0` | Auto-unlock after this many minutes. `0` means unlock only through the email link or a password reset. |
| `WEBAUTHN_RP_ID` | browser host name | Passkey relying party ID. Set it to your domain (for example `trades.example.com`) if passkeys fail behind a proxy. |
| `WEBAUTHN_RP_NAME` | `TradeTally` | Name shown in passkey prompts. |
| `DETAILED_AUTH_ERRORS` | `false` | Return specific login error messages. Useful for troubleshooting a private instance. |

**Rate limiting**

| Setting | Default | Description |
|---------|---------|-------------|
| `RATE_LIMIT_ENABLED` | `true` | Set to `false` to turn off API rate limiting. |
| `RATE_LIMIT_MAX` | `1000` | Requests allowed per client IP in each window. |
| `RATE_LIMIT_WINDOW_MS` | `900000` (15 minutes) | Rate limit window. |
| `IMPORT_RATE_LIMIT_MAX` | `100` | Import requests per window. Each CSV import uses up to two. |
| `IMPORT_RATE_LIMIT_WINDOW_MS` | `900000` | Import rate limit window. |

**Push notifications and devices**

| Setting | Default | Description |
|---------|---------|-------------|
| `ENABLE_PUSH_NOTIFICATIONS` | `false` | Send iOS push notifications. |
| `APNS_KEY_ID` | empty | 10-character key ID from the Apple Developer portal. |
| `APNS_TEAM_ID` | empty | 10-character team ID. |
| `APNS_KEY_PATH` | empty | Full host path to the `.p8` key file. Compose mounts it read-only into the container. |
| `APNS_BUNDLE_ID` | `com.tradetally.ios` | Bundle ID the key is issued for. |
| `MAX_DEVICES_PER_USER` | `10` | Mobile devices allowed per user. |

**Tradovate broker sync**

Tradovate connects through partner OAuth. Apply through the Tradovate partner program for credentials, then set:

| Setting | Default | Description |
|---------|---------|-------------|
| `TRADOVATE_CLIENT_ID` | empty | OAuth client ID. |
| `TRADOVATE_CLIENT_SECRET` | empty | OAuth client secret. |
| `TRADOVATE_REDIRECT_URI` | empty | `https://your-domain.com/api/broker-sync/connections/tradovate/callback` |
| `TRADOVATE_ENV` | `live` | `live` or `demo`. |

**Stock scanner**

| Setting | Default | Description |
|---------|---------|-------------|
| `ENABLE_STOCK_SCANNER` | `true` | Run the quarterly 8 Pillars scan (3 AM on the 1st of January, April, July, and October) and the daily catch-up check. |
| `STOCK_SCANNER_CATCHUP_CRON` | `30 3 * * *` | When the daily check runs. It re-runs the scan if results are missing, more than about 100 days old, or from an older formula. |

Admins can also start a scan by hand. See [Administration](admin.md#stock-scanner).

**Journal, AI, and market data**

| Setting | Default | Description |
|---------|---------|-------------|
| `JOURNAL_TAG_SUGGESTIONS_ENABLED` | `true` | Evidence-based tag suggestions in Session Wrap-Up. Uses the configured AI provider. Set to `false` to hide them. |
| `JOURNAL_AI_MAX_TOKENS` | `0` | Cap on journal AI output length. `0` or blank uses the model's maximum. |
| `ALLOW_LOCAL_AI_ENDPOINTS` | `false` | Allow Ollama, LM Studio, and Custom AI endpoints on local or private networks. See [API Configuration](../getting-started/api-keys.md#local-and-private-network-ai-endpoints). |
| `MARKET_DATA_ACTIVE_USER_DAYS` | `0` | Background news, price monitoring, and split checks only poll symbols held or watched by users active within this many days. `0` means every user. Price alerts are always monitored. |

**Plaid (bank and brokerage linking)**

Plaid is off unless you add credentials from your Plaid dashboard.

| Setting | Default | Description |
|---------|---------|-------------|
| `PLAID_CLIENT_ID` | empty | Plaid client ID. |
| `PLAID_SECRET` | empty | Plaid secret for the chosen environment. |
| `PLAID_ENV` | `sandbox` | `sandbox`, `development`, or `production`. |
| `PLAID_ENABLE_LIABILITIES` | `false` | Request the Liabilities product (credit cards, mortgages, student loans) when linking banks. Feeds the Retirement Planner affordability check. Enable it for your client in the Plaid dashboard first. |

## Image Tags and Updates

| Tag | Contents |
|-----|----------|
| `latest` | The current stable release. Used by the official compose file. |
| `X.Y.Z` (for example `2.16.0`) | One exact release. Never changes. |
| `X.Y` (for example `2.16`) | The newest patch release of that minor version. |
| `X` (for example `2`) | The newest release of that major version. |
| `nightly` | Untested work in progress. For testers only. |

All tags are built for `linux/amd64` and `linux/arm64`.

### Pinning a Version

To control when you upgrade, replace `latest` in `docker-compose.yaml` with a version tag:

```yaml
  app:
    image: potentialmidas/tradetally:2.16.0
```

Then run `docker compose up -d`. To upgrade later, change the tag and run `docker compose pull && docker compose up -d`. Remember that re-running `quick-deploy.sh` downloads a new compose file and resets the tag to `latest`.

### Updating

Take a backup first (see [Backup & Restore](backup.md)), then:

```bash
docker compose pull
docker compose up -d
```

Migrations run automatically when the new container starts. After an update, compare your `.env` with the latest `.env.example` for new settings.

## Common Commands

```bash
docker compose up -d            # start or apply .env changes
docker compose down             # stop and remove the containers (data is kept)
docker compose logs -f app      # follow app logs
docker compose logs -f postgres # follow database logs
docker compose restart app      # restart without re-reading .env
```

## Reverse Proxy / HTTPS

To serve TradeTally over HTTPS behind Nginx, Caddy, Traefik, or Nginx Proxy Manager:

1. Point the proxy at the host port published by the app container (`8080` by default).
2. Set `INSTANCE_URL`, `FRONTEND_URL`, and `CORS_ORIGINS` to your public `https://` URL, with no trailing slash.
3. Set `TRUST_PROXY` to the number of proxies in front of the backend (see below).
4. Run `docker compose up -d`.

### TRUST_PROXY

The app container runs its own Nginx in front of the Node.js backend, and that Nginx counts as one proxy hop. `TRUST_PROXY` tells the backend how many hops to trust when it reads the client IP from `X-Forwarded-For`, which rate limiting and security logs use.

| Setup | `TRUST_PROXY` |
|-------|---------------|
| Browsers connect straight to the container port | `1` |
| One reverse proxy in front of the container | `2` |
| Two proxies in front (for example a CDN plus a local proxy) | `3` |

When unset, the backend trusts no proxies and sees every request as coming from the container's internal Nginx, so all users share one rate-limit bucket. Avoid `true`: it trusts every hop, which lets clients forge their IP address.

HTTPS detection does not depend on `TRUST_PROXY`. The container's Nginx keeps the `X-Forwarded-Proto` header your proxy sends, so make sure your proxy sets it.

### Upload Size

The container's Nginx accepts request bodies up to 150 MB. If your proxy has a lower limit (the Nginx default is 1 MB), raise it so imports and backup restores are not rejected:

```nginx
client_max_body_size 150M;
```

### Proxy Timeouts for AI Requests

AI analysis requests can take several minutes, especially with local models. The web app waits up to 10 minutes for AI recommendations, and the container's Nginx allows 900 seconds for `/api` requests. If your proxy uses a shorter read timeout (the Nginx default is 60 seconds), raise it:

```nginx
proxy_connect_timeout 900s;
proxy_send_timeout 900s;
proxy_read_timeout 900s;
```

### Nginx Response Header Buffers

If you use an external Nginx-based proxy, including Nginx Proxy Manager or OpenResty, its default response header buffers may be too small for an authentication response. Affected installations show `Login failed` for a valid email and password, or HTTP 502 during passkey login, even though the backend authenticated the user.

Check the proxy's error log for:

```text
upstream sent too big header while reading response header from upstream
```

If that error is present, add these directives to the proxy host's custom Nginx configuration and reload the proxy:

```nginx
proxy_buffer_size 32k;
proxy_buffers 8 32k;
proxy_busy_buffers_size 64k;
```

These settings belong on the external proxy, not in the TradeTally container.

### Passkeys

Passkeys are bound to a domain. If passkey registration or login fails behind a proxy, set `WEBAUTHN_RP_ID` to your public host name (for example `trades.example.com`, without scheme or port) and run `docker compose up -d`.

## Troubleshooting

### The App Container Keeps Restarting

Check the logs:

```bash
docker compose logs app
```

A line starting with `Environment validation failed` names the setting at fault. The settings that stop startup are:

- `JWT_SECRET` shorter than 16 characters
- `FRONTEND_URL` missing or not a full `http://` or `https://` URL
- `EMAIL_FROM` or `SUPPORT_EMAIL` set to something that is not a plain email address (see [Email](#email-smtp))

If `docker compose up` itself fails with `DB_PASSWORD must be set` or `JWT_SECRET must be set`, the value is missing from `.env`.

### Password Authentication Failed for User

`DB_PASSWORD` in `.env` no longer matches the password stored in the database volume. Either restore the original value or change the password inside PostgreSQL as described in [Database Password](#database-password).

### "Origin is not allowed" or Login Does Nothing

The browser origin does not match `FRONTEND_URL` or any entry in `CORS_ORIGINS`. Compare the address bar with `FRONTEND_URL` character by character (scheme, host, port, no trailing slash), fix `.env`, and run `docker compose up -d`. See [FRONTEND_URL and CORS](#frontend_url-and-cors).

### Port Already in Use

Change the host side of the app port mapping in `docker-compose.yaml` (for example `"9000:80"`), update the URL settings to the new port, and run `docker compose up -d`.

### Broker Sync Fails Immediately

Make sure `BROKER_ENCRYPTION_KEY` is set and at least 32 characters long. Broker sync does not work without it.

## Related Guides

- [Administration](admin.md)
- [Backup & Restore](backup.md)
- [API Configuration](../getting-started/api-keys.md)
- [Broker Sync](../features/broker-sync.md)
