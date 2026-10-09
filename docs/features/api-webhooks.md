# API Keys and Webhooks

User-facing API keys and webhook subscriptions for programmatic access to your TradeTally data.

## Overview

TradeTally provides a REST API (v1) that allows you to read and write trade data programmatically. Access is controlled through personal API keys, which are a **Pro tier** feature. Webhooks extend the API by pushing real-time event notifications to your own endpoints when trades are created, updated, or deleted through the API, or when price alerts trigger.

This page covers the user-facing API key and webhook features. For configuring external service API keys (Finnhub, Alpha Vantage, etc.), see the [API Configuration](../getting-started/api-keys.md) documentation.

## API Keys

### Creating an API Key

1. Navigate to **Profile** and open the **Security** tab.
2. In the **API Keys** section, click **Create API Key**.
3. Provide a descriptive name for the key (e.g., "Trading Bot" or "Spreadsheet Sync").
4. Select one or more permissions:
    - **Read** -- view trades and analytics
    - **Write** -- create and modify trades (includes read access)
    - **Admin** -- full administrative access (only shown to administrators)
5. Optionally choose an expiration: **Never**, 30 days, 90 days, 180 days, or 1 year.
6. Click **Create API Key**. The full key is displayed once -- copy it immediately.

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
| `trades:read` | Read | List and retrieve trades |
| `analytics:read` | Read | Access analytics endpoints |
| `watchlists:read` | Read | List watchlists and symbols |
| `accounts:read` | Read | View account information |
| `investments:read` | Read | View investment data |
| `alerts:read` | Read | View price alerts |
| `trades:write` | Write | Create, update, and delete trades |
| `watchlists:write` | Write | Manage watchlists |
| `alerts:write` | Write | Create and manage alerts |
| `admin:*` | Admin | Full administrative access |

!!! note
    Write permission automatically includes all read scopes. Admin permission includes all scopes. The current API-key endpoints check `trades:read`, `trades:write`, and `analytics:read`; the watchlist, account, investment, and alert scopes are defined but no API-key endpoints use them yet.

### Revoking an API Key

1. Navigate to **Profile** > **Security**.
2. Find the key you want to revoke.
3. Click **Delete** and confirm, or click **Deactivate** to disable the key temporarily.

Revoked and deactivated keys stop working immediately. Any requests using them receive a `401 Unauthorized` response. Keys also stop working if they expire or if the account that owns them is deactivated.

### Managing API Keys

From the API Keys section, you can:

- View your keys with their name, key prefix, permissions, last used date, and expiration
- Activate or deactivate a key
- Delete keys that are no longer needed

The `PUT /api/api-keys/:keyId` endpoint can also update a key's name, permissions, scopes, expiration, or active state. Administrators can list all API keys across all users through the API.

## REST API v1

The v1 API is available at the base path `/api/v1/` and supports both JWT authentication and API key authentication.

### Authentication Methods

**JWT Bearer Token** -- Used by the web and mobile apps:

```
Authorization: Bearer <access_token>
```

**API Key** -- Used for external integrations. Send it either as a bearer token or in the `X-API-Key` header:

```
Authorization: Bearer tt_live_<your_key>
X-API-Key: tt_live_<your_key>
```

Both methods work interchangeably on the trade and analytics endpoints listed below. Other v1 endpoints, including import, export, journal entries, users, settings, devices, and webhook management, require JWT authentication.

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
| `GET` | `/api/v1/analytics/drawdown` | `analytics:read` | Drawdown analysis |
| `GET` | `/api/v1/health` | None | API health check |

The list, recent, and quick summary endpoints accept the same filters, including `symbol`, `side`, `status`, `startDate`, `endDate`, and `accounts` (comma-separated account identifiers).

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

- **Automatic duplicate detection** -- If `POST /api/v1/trades` receives a trade that exactly matches an existing trade (same symbol, account, broker, entry and exit times and prices, quantity, side, commission, fees, and contract details), the existing trade is returned with `"duplicate": true` and HTTP `200` instead of creating a second copy. This works even when no idempotency key is sent. In bulk creates, such items are reported with status `duplicate`. Notes, tags, and other non-economic fields are not compared. To change an existing trade, use `PUT`.
- **Idempotency keys** -- `POST /api/v1/trades` and `POST /api/v1/trades/bulk` also accept an `Idempotency-Key` header (up to 255 characters):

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

Webhooks allow TradeTally to push real-time event notifications to your own HTTP endpoints. This is a **Pro tier** feature and requires the `ENABLE_V1_WEBHOOKS=true` environment variable.

To send triggered price alerts to Slack, Discord, or a custom endpoint without using the API, use the webhook destinations panel on the Price Alerts tab (see [Alerts and Notifications](alerts-notifications.md#webhook-destinations-slack-discord-custom)).

### Enabling Webhooks

Add the following to your `.env` file:

```bash
ENABLE_V1_WEBHOOKS=true
```

!!! info "Self-hosted users"
    Webhooks are disabled by default. Set the environment variable and restart the application to enable them.

### Creating a Webhook

Webhook management endpoints require a logged-in session (JWT); API keys are not accepted for them.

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

- `providerType` -- `custom` (default), `slack`, or `discord`. Slack and Discord URLs are detected automatically, and those destinations receive a formatted chat message instead of the JSON payload below.
- `customHeaders` -- an object of extra HTTP headers to send with every delivery.

Webhook URLs must be public `http` or `https` addresses.

### Supported Event Types

| Event Type | Sent when |
|-----------|-----------|
| `trade.created` | A trade is created in the web app or through the API, including trades produced by splitting a trade |
| `trade.updated` | A trade is edited, a fill is added, or tags, metadata, or stops are changed in bulk |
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
| `trade.created`, `trade.updated` | `tradeId`, plus `trade` (the full trade) for single-trade changes. Bulk changes set `bulk: true` and list `changedFields` instead of sending the full trade; fetch it through the API if you need it. Split trades include `splitFromTradeId`. |
| `trade.deleted` | `tradeId`, and `bulk: true` for bulk deletes. When a split removes the original trade, `splitIntoTradeIds` lists the new trades. |
| `import.completed` | `importId`, `status` (`completed` or `failed`), `broker`, `fileName`, and either `imported`, `failed`, `duplicates` counts or an `error` message |
| `broker_sync.completed` | `connectionId`, `brokerType`, `syncLogId`, `syncType` (`manual` or `scheduled`), `status` (`completed` or `failed`), and either `imported`, `skipped`, `failed`, `duplicates`, `warnings` or an `error` message |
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

!!! tip "Testing webhooks"
    Use the `POST /api/v1/webhooks/:id/test` endpoint to send a test delivery and verify your receiver is working correctly before relying on live events.

### Secret Rotation

To rotate a webhook secret, send an update request with `rotateSecret: true`:

```json
PUT /api/v1/webhooks/:id
{
  "rotateSecret": true
}
```

The new secret is returned in the response. Update your verification logic to use the new secret.
