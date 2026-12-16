# Mobile App & PWA

Access TradeTally on the go with the native iOS mobile app or by installing the web app as a Progressive Web App (PWA) on mobile or desktop.

## Overview

TradeTally includes a companion iOS mobile app that connects to your TradeTally instance through the REST API v1, as well as **Progressive Web App (PWA)** support for Android, iOS, and desktop browsers.

## Progressive Web App (PWA)

You can install TradeTally directly from your browser for a full-screen, app-like experience with quick launch from your home screen or desktop:

- Supported browsers display an **install prompt** (or use your browser's **Install app** / **Add to Home Screen** menu option).
- Works on desktop (Chrome, Edge, Safari) and mobile (Android Chrome, iOS Safari) for both hosted and self-hosted HTTPS instances.

## Native iOS App

The iOS app provides access to your trades, analytics, and alerts on the go, with native push notifications, home screen widgets, and device management.

The mobile API is available at `/api/v1/` and includes dedicated endpoints for device registration, authentication with refresh tokens, push notification management, and data synchronization.

## Getting Started

### Installing the App

Download TradeTally for iOS from the [App Store](https://apps.apple.com/us/app/tradetally/id6748022992). Beta builds are available through Apple TestFlight; see the [TradeTally mobile app repository](https://github.com/tradetally/mobile-app) for access links.

### Connecting to Your Instance

1. Open the TradeTally app on your iOS device.
2. Enter your TradeTally server URL (e.g., `https://tradetally.example.com`).
3. Sign in with your email and password.
4. The app automatically registers your device and establishes a secure session.

!!! info "Self-hosted users"
    Your server must be accessible from your mobile device. Ensure your instance is reachable over HTTPS and that CORS is configured to allow requests from the mobile app.

## Authentication

### Login with Device Registration

The mobile app uses an enhanced login flow that registers the device during authentication:

1. The app sends credentials along with device information (device name, model, OS version, fingerprint).
2. The server authenticates the user and registers or updates the device record.
3. Both an access token and a refresh token are returned.

### JWT Refresh Token Flow

Mobile sessions use refresh tokens so you stay signed in:

1. **Access token**: a short-lived JWT used for API requests, sent as `Authorization: Bearer <token>`.
2. **Refresh token**: a long-lived token used to get new access tokens without re-entering credentials.
3. When the access token expires, the app sends the refresh token to `POST /api/v1/auth/refresh`.
4. A new access token and rotated refresh token are returned.

```
POST /api/v1/auth/refresh
{
  "refreshToken": "<refresh_token>"
}
```

!!! tip "Token rotation"
    Each refresh request issues a new refresh token, invalidating the previous one. This limits the window of exposure if a token is compromised.

### Session Management

The v1 API provides several session management endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/auth/login` | POST | Login with email and password |
| `/api/v1/auth/verify-2fa` | POST | Complete login with a two-factor code |
| `/api/v1/auth/login/device` | POST | Login with device registration |
| `/api/v1/auth/refresh` | POST | Refresh access token |
| `/api/v1/auth/logout` | POST | Logout current session |
| `/api/v1/auth/logout/device` | POST | Logout from a specific device |
| `/api/v1/auth/logout/all-devices` | POST | Logout from all devices |
| `/api/v1/auth/session/status` | GET | View active sessions |
| `/api/v1/auth/session/extend` | POST | Extend current session |

### Biometric Login

The iOS app can offer Face ID or Touch ID sign-in so you do not have to type your password every time:

1. Sign in with your email and password (and two-factor code, if enabled) and choose to enable biometric login in the app.
2. The server returns a separate biometric login grant, which the app stores on the device.
3. On later launches, the app unlocks the grant with Face ID or Touch ID and exchanges it for a new session at `POST /api/auth/biometric-login`. Each biometric login issues a fresh grant.

A biometric login grant expires after 90 days by default (configurable with `BIOMETRIC_LOGIN_EXPIRE`). It stops working early if you change or reset your password, log out of the web app or log out from all devices (both end every session for your account), enable or disable two-factor authentication, or if your account is deactivated. When that happens, sign in with your password again to re-enable biometric login.

### Universal Links

Links to `/open-app` (for example, in emails) open the TradeTally iOS app when it is installed. In a browser without the app, the link redirects to the login page. Universal links only work for domains the iOS app is associated with.

## Device Management

### Registering a Device

Devices are registered automatically during the login flow or can be registered manually:

```
POST /api/v1/devices
{
  "name": "iPhone 15 Pro",
  "type": "ios",
  "model": "iPhone15,3",
  "platformVersion": "18.0",
  "appVersion": "1.0.0",
  "fingerprint": "unique-device-fingerprint"
}
```

`type` must be one of `ios`, `android`, `web`, or `desktop`.

### Device Limits

Each user can register up to a configurable number of devices (default: 10). This limit is controlled by the `MAX_DEVICES_PER_USER` environment variable.

When the device limit is reached, you must remove an existing device before registering a new one.

### Trusted Devices

Devices can be marked as trusted or untrusted:

- **Trust a device**: `POST /api/v1/devices/:id/trust`
- **Untrust a device**: `POST /api/v1/devices/:id/untrust`

The trusted flag is stored on the device record and returned in device details for the app to display. It does not change session length or sign-in requirements.

### Device Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/devices` | GET | List all registered devices |
| `/api/v1/devices` | POST | Register a new device |
| `/api/v1/devices/:id` | GET | Get device details |
| `/api/v1/devices/:id` | PUT | Update device information |
| `/api/v1/devices/:id` | DELETE | Remove a device |
| `/api/v1/devices/:id/trust` | POST | Mark device as trusted |
| `/api/v1/devices/:id/untrust` | POST | Remove trusted status |
| `/api/v1/devices/:id/sessions` | GET | View active sessions for a device |
| `/api/v1/devices/:id/sessions` | DELETE | Revoke all sessions for a device |
| `/api/v1/devices/current/info` | GET | Get current device info |
| `/api/v1/devices/current/info` | PUT | Update current device info |
| `/api/v1/devices/current/fingerprint` | POST | Update the current device fingerprint |
| `/api/v1/devices/current/push-token` | POST | Store a push token on the device record |
| `/api/v1/devices/current/push-token` | DELETE | Remove the push token from the device record |
| `/api/v1/devices/current/activity` | GET | Get current device activity |
| `/api/v1/devices/current/heartbeat` | POST | Record device heartbeat |

!!! note "Device identification"
    The current device is identified via the `X-Device-ID` header. The mobile app should include this header with every request.

## Push Notifications

### Enabling Push Notifications

Push notifications require server-side configuration with Apple Push Notification Service (APNS) credentials.

**Required environment variables:**

```bash
ENABLE_PUSH_NOTIFICATIONS=true
APNS_KEY_PATH=/path/to/AuthKey_XXXXXXXXXX.p8
APNS_KEY_ID=XXXXXXXXXX
APNS_TEAM_ID=YYYYYYYYYY
APNS_BUNDLE_ID=com.tradetally.ios
```

| Variable | Description |
|----------|-------------|
| `ENABLE_PUSH_NOTIFICATIONS` | Set to `true` to enable push notification support |
| `APNS_KEY_PATH` | Path to the Apple Push Notification Authentication Key (.p8 file) |
| `APNS_KEY_ID` | The Key ID from your Apple Developer account |
| `APNS_TEAM_ID` | Your Apple Developer Team ID |
| `APNS_BUNDLE_ID` | The iOS app bundle ID that device tokens must match (default `com.tradetally.ios`) |

The server sends to both the APNS development and production environments, based on the environment each device registered with.

!!! warning "APNS key file required"
    The `.p8` key file must be present on the server at the configured path. Without it, push notifications are silently disabled.

### Registering a Push Token

After the mobile app obtains a device token from iOS, it registers the token with the server. Push notifications are delivered to tokens registered through this endpoint:

```
POST /api/notifications/device-token
{
  "device_token": "<apns_device_token>",
  "platform": "ios",
  "environment": "production",
  "bundle_id": "com.tradetally.ios"
}
```

`environment` is `development` or `production` (default `production`). If `bundle_id` is sent, it must match `APNS_BUNDLE_ID`.

A device token is active on one account at a time. If you sign the same phone into a different TradeTally account, the token moves to that account and the previous account stops sending pushes to the phone.

Users can turn all push notifications off with the `push_notifications` setting at `GET`/`PUT /api/notifications/preferences`, and send themselves a test push with `POST /api/notifications/test-push`.

### Supported Push Notification Types

The following events trigger push notifications to registered devices:

| Event | Description |
|-------|-------------|
| **Price Alert** | A price alert target was reached (unless push is turned off for that alert) |
| **Achievements and Levels** | An achievement was earned or you reached a new level |
| **Challenges** | You joined or completed a challenge |
| **Leaderboard Update** | Your leaderboard ranking changed |
| **News Alert** | Breaking news for stocks in open positions |
| **Earnings Alert** | Upcoming earnings announcement |
| **Trading Pattern Alert / Trade Reminder** | Behavioral alerts such as revenge trading warnings |
| **Portfolio Alert** | A holding crossed one of your thresholds |
| **Broker Reconnection** | A broker connection needs to be re-authorized, or will soon |
| **Web Mention Alert** | A match for one of your web mention rules |
| **Test** | Manual test notification |

Except for price alerts, these pushes are sent when the matching notification is added to your inbox, and they follow the same per-category preferences (news, earnings, and trade reminders) as the in-app notification center. The push payload includes the notification ID, and where relevant the achievement or trade ID, so the app can open the related screen. Push failures never block the inbox notification.

The server also sends silent background pushes to wake the iOS widgets:

- When the hourly news refresh finds new articles for symbols in your open positions or watchlists.
- When the dashboard cache warmer refreshes your widget data. These wake-ups are limited to two per hour per user by default (`WIDGET_REFRESH_PUSH_INTERVAL_MS=1800000`) and stop if the warmer is disabled with `ENABLE_DASHBOARD_CACHE_WARMER=false`.

### Token Lifecycle

- Tokens are marked **active** when registered, and only for the account that registered them most recently.
- If Apple reports a token as invalid (`BadDeviceToken` or `410` status), the token is automatically marked inactive.
- To stop pushes to a device, for example on sign-out, call `DELETE /api/notifications/device-token` with `{"device_token": "<apns_device_token>"}`. This deactivates the token for the signed-in account.
- `DELETE /api/v1/devices/current/push-token` clears the token from the current device record (identified by `X-Device-ID`) and deactivates the same token if it was registered through `/api/notifications/device-token`. To reliably stop pushes, call `DELETE /api/notifications/device-token`.

## Home Screen Widgets

The iOS app includes home screen widgets that show a snapshot of your trading:

- **This week**: P&L, win rate, and trade count for the current trading week (Monday through today, in your timezone)
- **Open positions**: unrealized P&L, number of open positions, how many are winning, and today's P&L on those positions (the daily move)
- **News**: the top headline and up to five recent articles for symbols in your open positions
- **Insight**: your top trading insight

Outside regular US market hours (9:30 AM to 4:00 PM ET on weekdays), the daily move is frozen at the completed session total instead of changing as delayed quotes arrive. Widget news is refreshed in the background when it is more than about 75 minutes old, so a widget refresh never waits on the news provider.

Widgets cannot use the app's login, so the app requests a separate, read-only widget token (`POST /api/widgets/token`, valid for 30 days). The widget uses it to call `GET /api/widgets/snapshot`, which returns only the summary above. Both endpoints are rate limited per user.

## File Uploads

Trade file imports from the app (`POST /api/v1/trades/import`, multipart field `file`) accept files up to **50 MB** by default (52,428,800 bytes). Change the limit with `MAX_FILE_SIZE` (in bytes) on the server. Trade images uploaded through `POST /api/v1/trades/:id/images` are limited to 50 MB each, up to 10 per request.

## Available API Endpoints

The mobile app has access to the full v1 API, including:

- **Trades**: List, create, update, delete, and bulk operations
- **Analytics**: Trading performance metrics and summaries
- **Users**: Profile, avatar, password, and preferences
- **Settings**: User preferences and configuration
- **Devices**: Device management and push tokens
- **Server**: Server information and health checks

For complete API endpoint documentation, see the [API Keys and Webhooks](api-webhooks.md) page, the OpenAPI specification at `/.well-known/openapi.json`, or the interactive API docs at `/api-docs` when Swagger is enabled on your instance.
