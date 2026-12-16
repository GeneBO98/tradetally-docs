# API Keys and Webhooks

Personal API keys and webhooks for programmatic access to your TradeTally data.

## Overview

TradeTally provides a REST API (v1) for reading and writing trade data programmatically. Access is controlled through personal API keys **(Pro)**. Webhooks **(Pro)** push event notifications to your own endpoints when trades are created, updated, or deleted (in the web app or through the API), when imports, broker syncs, and background enrichment finish, and when price alerts trigger.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

This page covers the user-facing API key and webhook features. For configuring external service API keys (Finnhub, Alpha Vantage, etc.), see the [API Configuration](../getting-started/api-keys.md) documentation. For ready-made connectors—including the Remote MCP Server, Trade Intake Webhook (TradingView), Telegram/Discord bots, Google Sheets/Notion sync, and Zapier—see [Integrations](integrations.md).

## API Keys

### Creating an API Key

1. Open **Profile** from the user menu and select the **Security** tab.
2. In the **API Keys** section, click **Create API Key**.
3. Provide a descriptive name for the key (e.g., "Trading Bot" or "Spreadsheet Sync").
4. Select one or more permissions:
    - **Read**: view trades and analytics
    - **Write**: create and modify trades (includes read access)
    - **Admin**: full administrative access (only shown to administrators)
5. Optionally choose an expiration: **Never**, 30 days, 90 days, 180 days, or 1 year.
6. Click **Create API Key**. The full key is displayed once, so copy it immediately.

!!! warning "Store your key securely"
    The full API key is only shown at creation time. If you lose it, you must revoke the key and create a new one.

### Key Format

All API keys follow the prefix format:

```
tt_live_<random_string>
```

The `tt_live_` prefix makes keys easy to identify in logs and configuration files.

### Available Scopes

Scopes control what an API key can access. When you select a permission level, the corresponding scopes are automatically included. Keys created through the API (`POST /api/api-keys`) can also list extra `scopes`; these are added to the scopes granted by the permissions, so they cannot be used to narrow a key below its permission level.

| Scope | Permission Level | Description |
|-------|-----------------|-------------|
| `trades:read` | Read | List and retrieve trades and trade images |
| `analytics:read` | Read | Access analytics endpoints |
| `watchlists:read` | Read | List watchlists and symbols |
| `accounts:read` | Read | View account information |
| `investments:read` | Read | View investment data |
| `alerts:read` | Read | View price alerts |
| `trades:write` | Write | Create, update, and delete trades, images, and chart links |
| `watchlists:write` | Write | Manage watchlists |
| `alerts:write` | Write | Create and manage alerts |
| `admin:*` | Admin | Full administrative access |

!!! note
    Write permission automatically includes all read scopes. Admin permission includes all scopes. The current API-key endpoints check `trades:read`, `trades:write`, and `analytics:read`; the watchlist, account, investment, and alert scopes are defined but no API-key endpoints use them yet.

### Revoking an API Key

1. Open **Profile** > **Security**.
2. Find the key you want to revoke.
3. Click **Delete** and confirm, or click **Deactivate** to disable the key temporarily.

Revoked and deactivated keys stop working immediately. Any requests using them receive a `401 Unauthorized` response. Keys also stop working if they expire or if the account that owns them is deactivated.

If the account that owns a key no longer has Pro, requests with that key return `403` with the error code `PRO_TIER_REQUIRED`. The key starts working again when the account has Pro again.

### Managing API Keys

From the API Keys section, you can:

- View your keys with their name, key prefix, permissions, last used date, and expiration
- Activate or deactivate a key
- Delete keys that are no longer needed

The `PUT /api/api-keys/:keyId` endpoint can also update a key's name, permissions, scopes, expiration, or active state. Administrators can list all API keys across all users through the API.

## REST API v1

The v1 API is available at the base path `/api/v1/` and supports both JWT authentication and API key authentication.

### Authentication Methods

**JWT Bearer Token**: used by the web and mobile apps:

```
Authorization: Bearer <access_token>
```

**API Key**: used for external integrations. Send it either as a bearer token or in the `X-API-Key` header:

```
Authorization: Bearer tt_live_<your_key>
X-API-Key: tt_live_<your_key>
```

Both methods work interchangeably on the trade, trade image, chart, analytics, and webhook management endpoints listed below. Other v1 endpoints, including import, export, journal entries, users, settings, and devices, require JWT authentication. Webhook management with an API key requires both `trades:read` and `trades:write` scopes, and scope errors name the missing scope.

### Available Endpoints

| Method | Endpoint | Scope Required | Description |
|--------|----------|---------------|-------------|
| `GET` | `/api/v1/trades` | `trades:read` | List trades with pagination and filtering |
| `POST` | `/api/v1/trades` | `trades:write` | Create a single trade |
| `GET` | `/api/v1/trades/:id` | `trades:read` | Get trade by ID |
| `PUT` | `/api/v1/trades/:id` | `trades:write` | Update a trade |
| `DELETE` | `/api/v1/trades/:id` | `trades:write` | Delete a trade |
| `POST` | `/api/v1/trades/bulk` | `trades:write` | Bulk create trades |
| `PUT` | `/api/v1/trades/bulk` | `trades:write` | Bulk update trades |
| `DELETE` | `/api/v1/trades/bulk` | `trades:write` | Bulk delete trades |
| `GET` | `/api/v1/trades/summary/quick` | `trades:read` | Quick trading summary |
| `GET` | `/api/v1/trades/recent` | `trades:read` | Recent trades list |
| `POST` | `/api/v1/trades/:id/images` | `trades:write` | Upload images to a trade |
| `GET` | `/api/v1/trades/:id/images/:image_id` | `trades:read` | Download a trade image |
| `DELETE` | `/api/v1/trades/:id/images/:image_id` | `trades:write` | Delete a trade image |
| `POST` | `/api/v1/trades/:id/charts` | `trades:write` | Add a chart link to a trade |
| `GET` | `/api/v1/analytics/drawdown` | `analytics:read` | Drawdown analysis |
| `GET` | `/api/v1/health` | None | API health check |

The list, recent, and quick summary endpoints accept the same filters, including `symbol`, `side`, `status`, `startDate`, `endDate`, and `accounts` (comma-separated account identifiers).

### Trade Images and Charts

**Uploading images.** Send `POST /api/v1/trades/:id/images` as `multipart/form-data` with one or more files in the `images` field:

- Up to 10 files per request, each up to 50 MB
- JPEG, PNG, or WebP
- Images are compressed before they are stored

```bash
curl -X POST https://your-instance/api/v1/trades/TRADE_ID/images \
  -H "X-API-Key: tt_live_<your_key>" \
  -F "images=@entry.png" \
  -F "images=@exit.png"
```

The response lists each processed image with its attachment `id`, `file_url`, and size details, plus `total_images` and `successful_uploads`. If one file fails, the others are still saved and the failed file is listed with an `error`. If no file could be processed, the request returns `422 IMAGE_UPLOAD_FAILED`.

**Downloading an image.** For `GET /api/v1/trades/:id/images/:image_id`, use the file name at the end of the image's `file_url`.

**Deleting an image.** For `DELETE /api/v1/trades/:id/images/:image_id`, use the attachment `id` returned when the image was uploaded.

**Adding a chart link.** Send `POST /api/v1/trades/:id/charts` with a JSON body:

```json
{
  "chart_url": "https://www.tradingview.com/x/abc123/",
  "chart_title": "Entry on the 5-minute chart"
}
```

`chart_url` is required and must be an `http` or `https` link of at most 1,000 characters. `chart_title` is optional (up to 255 characters). The new chart is returned with status `201`.

### Importing Files

`POST /api/v1/trades/import` imports a broker CSV the same way **Import > CSV Import** does. Send it as `multipart/form-data` with the file in the `file` field, plus optional form fields such as `broker` (default `generic`) and `accountId`. This endpoint requires JWT authentication. The file size limit is set by `MAX_FILE_SIZE` (default 50 MB).

### Bulk Operations

- Bulk create, update, and delete accept up to **500** items per request. Larger batches are rejected with a `BULK_LIMIT_EXCEEDED` error.
- Bulk create (`{"trades": [...]}`) validates each item like a single create and returns per-item results with a status of `created`, `duplicate`, or `failed`, along with `created`, `duplicates`, and `failed` totals.
- Bulk update (`{"trades": [...]}`) requires an `id` on each item and validates it like a single update.
- Bulk delete takes `{"tradeIds": [...]}` (`ids` is also accepted).

### Pagination

List endpoints use limit/offset pagination. The default limit is 50 (10 for recent trades) and the maximum is 200. You can also pass a 1-based `page` instead of `offset`.

```
GET /api/v1/trades?limit=50&offset=0
```

Responses include a `pagination` object:

```json
{
  "data": [...],
  "pagination": {
    "limit": 50,
    "offset": 0,
    "total": 234,
    "hasMore": true
  }
}
```

### Errors

v1 errors use a consistent envelope with a machine-readable code and the request ID:

```json
{
  "error": {
    "code": "INSUFFICIENT_SCOPE",
    "message": "Missing required scope: trades:write"
  },
  "requestId": "0c1893d7-b322-4e44-9d3e-3c33dc4a5b36"
}
```

Malformed JSON, oversized request bodies, and invalid trade IDs return `4xx` errors rather than server errors.

### Duplicate Prevention and Idempotency

Creating trades through the API is safe to retry:

- **Automatic duplicate detection**: if `POST /api/v1/trades` receives a trade that exactly matches an existing trade (same symbol, account, broker, entry and exit times and prices, quantity, side, commission, fees, and contract details), the existing trade is returned with `"duplicate": true` and HTTP `200` instead of creating a second copy. This works even when no idempotency key is sent. In bulk creates, such items are reported with status `duplicate`. Notes, tags, and other non-economic fields are not compared. To change an existing trade, use `PUT`.
- **Idempotency keys**: `POST /api/v1/trades` and `POST /api/v1/trades/bulk` also accept an `Idempotency-Key` header (up to 255 characters):

```
Idempotency-Key: unique-request-id-12345
```

When a request is retried with the same key and the same body, the original response is replayed and the `X-Idempotency-Replayed: true` header is set. Reusing a key with a different body returns `409 IDEMPOTENCY_KEY_REUSED`, and a retry that arrives while the first request is still running returns `409 IDEMPOTENCY_IN_PROGRESS`. Server errors (`5xx`) are not stored, so you can retry them with the same key. Keys expire after 24 hours by default (`IDEMPOTENCY_TTL_HOURS`).

### Rate Limits

API requests share the instance's general rate limit, which defaults to 1,000 requests per 15 minutes per client IP address (`RATE_LIMIT_MAX` and `RATE_LIMIT_WINDOW_MS`). Responses include `RateLimit-Limit`, `RateLimit-Remaining`, and `RateLimit-Reset` headers, and a `429` response includes `Retry-After`.

### API Documentation

- The v1 OpenAPI specification is published at `/.well-known/openapi.json`.
- Interactive Swagger documentation is available at `/api-docs`. In production it is only served when `ENABLE_SWAGGER=true` is set, and only to administrators.

## Webhooks

Webhooks let TradeTally push event notifications to your own HTTP endpoints. Webhooks are **(Pro)**, and on self-hosted instances the webhook API needs the `ENABLE_V1_WEBHOOKS=true` environment variable.

If the account that owns a webhook no longer has Pro, the webhook is kept but deliveries are skipped until the account has Pro again.

To send triggered price alerts to Slack, Discord, or a custom endpoint without using the API, use the webhook destinations panel on the Price Alerts page (see [Alerts and Notifications](alerts-notifications.md#webhook-destinations-slack-discord-custom)).

### Enabling Webhooks

Add the following to your `.env` file:

```bash
ENABLE_V1_WEBHOOKS=true
```

!!! info "Self-hosted users"
    The webhook API is disabled by default. Set the environment variable and restart the application to enable it.

### Creating a Webhook

Webhook management endpoints accept a logged-in session (JWT) or a personal API key with both `trades:read` and `trades:write` scopes. (To push trades *into* TradeTally from TradingView or external scripts without managing API keys, use the [Trade Intake Webhook](integrations.md#trade-intake-webhook-pro) instead.)

1. Send a `POST` request to `/api/v1/webhooks` with the following body:

```json
{
  "url": "https://your-server.com/webhook-receiver",
  "description": "My trade notification webhook",
  "eventTypes": ["trade.created", "trade.updated", "trade.deleted"],
  "isActive": true
}
```

A webhook secret is automatically generated (prefixed with `whsec_`) and returned in the response, unless you supply your own `secret`. Use this secret to verify incoming webhook signatures.

Optional fields:

- `providerType`: `custom` (default), `slack`, or `discord`. Slack and Discord URLs are detected automatically. Those destinations receive a chat message formatted for the event type instead of the JSON payload below.
- `customHeaders`: an object of extra HTTP headers to send with every delivery.

Webhook URLs must be public `http` or `https` addresses.

### Supported Event Types

| Event Type | Sent when |
|-----------|-----------|
| `trade.created` | A trade is created in the web app or through the API, including trades produced by splitting a trade |
| `trade.updated` | A trade is edited, a fill is added, tags, metadata, or stops are changed in bulk, an image is uploaded or deleted, or a chart link is added |
| `trade.deleted` | A trade is deleted, individually or in bulk |
| `import.completed` | A file import finishes or fails |
| `broker_sync.completed` | A broker sync finishes or fails, whether started manually or by the scheduler |
| `price_alert.triggered` | A price alert triggers |
| `enrichment.completed` | Background enrichment (CUSIP resolution, strategy classification) finishes for one or more trades |

If no event types are specified, the webhook defaults to `trade.created`, `trade.updated`, and `trade.deleted`.

Events are only delivered to webhooks owned by the user the event belongs to.

!!! note "Imports and broker syncs"
    Trades added by a file import or a broker sync do not send a `trade.created` event for each trade. Subscribe to `import.completed` or `broker_sync.completed` to be told when a batch lands, then fetch the trades through the API. A create request that matches an existing trade (and returns `duplicate: true`) does not send `trade.created`.

### Webhook Payload

Each delivery sends a `POST` request to your endpoint with the following structure:

```json
{
  "id": "event-uuid",
  "type": "trade.created",
  "createdAt": "2026-03-28T12:00:00.000Z",
  "data": { ... },
  "metadata": {
    "source": "app.trades",
    "userId": "your-user-id"
  }
}
```

`metadata.source` identifies what raised the event, for example `api.v1.trades`, `app.trades`, `app.import`, or `brokerSync`.

The `data` object depends on the event type:

| Event Type | `data` fields |
|-----------|---------------|
| `trade.created`, `trade.updated` | `tradeId`, plus `trade` (the full trade) for single-trade edits. Image and chart changes send only `tradeId`. Bulk changes set `bulk: true` and list `changedFields` instead of sending the full trade; fetch it through the API if you need it. Split trades include `splitFromTradeId`. |
| `trade.deleted` | `tradeId`, and `bulk: true` for bulk deletes. When a split removes the original trade, `splitIntoTradeIds` lists the new trades. |
| `import.completed` | `importId`, `status` (`completed` or `failed`), `broker`, `fileName`, and either `imported`, `failed`, `duplicates` counts or an `error` message |
| `broker_sync.completed` | `connectionId`, `brokerType`, `syncLogId`, `syncType` (`manual` or `scheduled`), `status` (`completed` or `failed`), and `report_type` (`activity`, or `trade_confirmation` for an IBKR trade confirmation report). Completed syncs add `imported`, `updated_count`, `skipped`, `failed`, `duplicates`, and `warnings` (IBKR trade confirmation syncs send only `imported`, `updated_count`, and `warnings`). Failed syncs add an `error` message and may omit `report_type`. |
| `price_alert.triggered` | `alertId`, `userId`, `symbol`, `alertType`, `currentPrice`, `targetPrice`, `changePercent`, `observedPercentChange`, `message`, `repeatEnabled`, `triggeredAt` |
| `enrichment.completed` | `tradeIds`, `count`, and `trigger` (`jobs_finished`, `cusip_resolved`, `recovered`, or `force_completed`) |

Example `import.completed` delivery:

```json
{
  "id": "4d6f0c1e-...",
  "type": "import.completed",
  "createdAt": "2026-10-09T14:02:11.000Z",
  "data": {
    "importId": "b1c2...",
    "status": "completed",
    "broker": "ibkr",
    "fileName": "trades.csv",
    "imported": 42,
    "failed": 0,
    "duplicates": 3
  },
  "metadata": { "source": "app.import", "userId": "your-user-id" }
}
```

### Signature Verification

Every webhook delivery includes signature headers for verification:

| Header | Description |
|--------|-------------|
| `X-TradeTally-Event` | The event type (e.g., `trade.created`) |
| `X-TradeTally-Timestamp` | Unix timestamp of the delivery |
| `X-TradeTally-Signature` | HMAC-SHA256 signature (`sha256=<hex>`) |
| `User-Agent` | `TradeTally-Webhooks/1.0` |

To verify the signature, compute `HMAC-SHA256(secret, "<timestamp>.<json_body>")` and compare with the provided signature.

### Managing Webhooks

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/webhooks` | List all webhooks |
| `POST` | `/api/v1/webhooks` | Create a webhook |
| `PUT` | `/api/v1/webhooks/:id` | Update a webhook |
| `DELETE` | `/api/v1/webhooks/:id` | Delete a webhook |
| `POST` | `/api/v1/webhooks/:id/test` | Send a test delivery |
| `GET` | `/api/v1/webhooks/:id/deliveries` | View delivery history |

### Failure Handling

- Webhooks that return non-2xx responses are marked as failed.
- After 5 consecutive failures (configurable via `WEBHOOK_FAILURE_THRESHOLD`), the webhook is automatically disabled.
- Successful deliveries reset the failure counter.
- Delivery timeout defaults to 10 seconds (configurable via `WEBHOOK_TIMEOUT_MS`).

### Test Deliveries

`POST /api/v1/webhooks/:id/test` sends a test delivery so you can check your receiver before relying on live events:

- If the webhook subscribes to `price_alert.triggered`, the test sends a sample `price_alert.triggered` event for AAPL.
- Otherwise it sends a `webhook.test` event whose `data` contains a `message` and the `webhookId`.

In both cases `metadata.source` is `api.webhooks.test` and `metadata.isTest` is `true`, so your receiver can ignore test events. A failed test delivery is recorded, but a test never disables the webhook on its own.

### Secret Rotation

To rotate a webhook secret, send an update request with `rotateSecret: true`:

```json
PUT /api/v1/webhooks/:id
{
  "rotateSecret": true
}
```

The new secret is returned in the response. Update your verification logic to use the new secret.
