# Alerts and Notifications

Set price alerts on symbols and receive real-time notifications when targets are hit.

## Overview

TradeTally's alerts and notifications system lets you monitor price movements and receive timely updates through multiple channels. Price alerts are a **Pro tier** feature that support in-app browser notifications, email alerts, and push notifications to mobile devices.

The notification system also delivers other event types including trade comments from the community, earnings announcements, news alerts for open positions, behavioral pattern warnings, achievement and challenge updates, and broker reconnection reminders.

## Price Alerts

### Alert Types

TradeTally supports three types of price alerts:

| Alert Type | Description | Required Field |
|-----------|-------------|----------------|
| **Above** | Triggers when the price rises above a target | `target_price` |
| **Below** | Triggers when the price falls below a target | `target_price` |
| **Change Percent** | Triggers when the price changes by a given percentage | `change_percent` |

### Creating a Price Alert

1. Open **Price Alerts** from the user menu, or the **Price Alerts** tab on the **Watchlists** page.
2. Click **Create Alert**.
3. Enter the stock symbol (e.g., `AAPL`). The form shows the symbol's current price below the symbol field so you can pick a sensible target. If the price cannot be loaded, click **Retry**.
4. Select the alert type: **Price Above**, **Price Below**, or **% Change**.
5. Enter the target price or percentage threshold.
6. Choose notification methods:
    - **Browser notifications** -- real-time in-app alerts via SSE (Server-Sent Events)
    - **Email notifications** -- sends an email when the alert triggers
7. Optionally enable **Repeat** to keep the alert active after it triggers.
8. Click **Create**.

!!! note "Price validation"
    The system validates your target against the current market price. An "above" alert must have a target price higher than the current price, and a "below" alert must have a target lower. You also cannot create a second active alert of the same type at the same target price for a symbol.

### Managing Alerts

From the **Price Alerts** page, you can:

- View all active and triggered alerts with current market prices
- Edit an alert's target price, percentage threshold, or notification preferences
- Reactivate a triggered alert by toggling it back to active
- Delete alerts you no longer need
- Filter alerts by symbol or active/inactive status

### How Alerts Trigger

A background monitoring process periodically checks active alerts against current market data from the `price_monitoring` table:

- **Above alerts** trigger when the current price is greater than or equal to the target price
- **Below alerts** trigger when the current price is less than or equal to the target price
- **Change percent alerts** trigger when the absolute percentage change meets or exceeds the threshold

When an alert triggers:

1. A notification record is created in `alert_notifications`
2. A browser notification is pushed via SSE if the user is connected
3. A push notification is sent to registered iOS devices, unless push is turned off for that alert
4. A `price_alert.triggered` event is sent to any webhook destinations you configured
5. A one-time alert is marked inactive (you can reactivate it later); a repeating alert stays active and records the trigger time

### Webhook Destinations (Slack, Discord, Custom)

Pro users can send every triggered price alert to Slack, Discord, or a custom HTTP endpoint. Webhook destinations are managed from the **Price Alerts** tab on the Watchlists page or from **Profile** > **Notifications**.

1. Expand the webhook destinations panel and add a destination.
2. Choose the **Destination Type** (Slack, Discord, or Custom). Slack and Discord URLs are detected automatically.
3. Enter the webhook URL and an optional description. Custom destinations can also send extra HTTP headers.
4. Use **Test** to send a sample delivery. Each destination shows when it last delivered or failed, and whether it is disabled.

All destinations receive the `price_alert.triggered` event. Slack and Discord destinations receive a formatted message; custom destinations receive the standard TradeTally webhook payload (see [API Keys and Webhooks](api-webhooks.md#webhooks)).

!!! note "Self-hosted instances"
    Webhook deliveries are processed by the webhook event bridge, which only runs when `ENABLE_V1_WEBHOOKS=true` is set.

### Testing Alerts

Each alert has a **Test** option that sends a test notification through all configured channels without requiring the actual price condition to be met. Use this to verify your notification setup is working.

## Notification Channels

### In-App Browser Notifications

Real-time notifications are delivered through Server-Sent Events (SSE). When you are logged in and have the application open, you automatically connect to the notification stream.

The notification bell in the navigation bar shows your unread count and provides quick access to recent notifications.

!!! info "Pro tier required"
    Real-time SSE notifications require Pro tier. On self-hosted instances where billing is disabled, all users have access.

### Email Notifications

Email alerts are sent when price targets are hit, provided:

- Email is enabled on the alert (`email_enabled: true`)
- Email is configured on the server (SMTP settings in `.env`)
- The user has email notifications enabled in their preferences

!!! warning "Email configuration required"
    Email alerts require a working SMTP configuration. Self-hosted users must configure `EMAIL_HOST`, `EMAIL_USER`, and `EMAIL_PASS` environment variables. See the deployment documentation for details.

### Push Notifications (Mobile)

Push notifications are delivered to registered iOS devices via Apple Push Notification Service (APNS). This requires:

- `ENABLE_PUSH_NOTIFICATIONS=true` in the environment
- APNS key file and credentials configured (`APNS_KEY_PATH`, `APNS_KEY_ID`, `APNS_TEAM_ID`)
- A registered device token from the mobile app
- Push notifications left enabled in the app's notification preferences

Push notifications are sent for price alerts and for new inbox notifications: achievements, level ups, challenges joined or completed, leaderboard ranking updates, news on open positions, earnings announcements, behavioral alerts and trade reminders, portfolio alerts, broker reconnection notices, and web mention alerts. The per-category preferences below apply to push as well, and a push failure never prevents the notification from being saved to your inbox or delivered in the browser. See [Mobile App](mobile.md#push-notifications) for setup details.

## Notification Types

Beyond price alerts, the system delivers several other notification types:

| Notification Type | Description | Preference Setting |
|------------------|-------------|-------------------|
| **Price Alerts** | Target price reached or percentage change exceeded | `notify_price_alerts` |
| **Earnings Announcements** | Upcoming earnings for watchlist and open positions | `notify_earnings_announcements` |
| **News on Open Positions** | Breaking news for stocks you currently hold | `notify_news_open_positions` |
| **Trade Reminders** | Behavioral analytics alerts (revenge trading, overconfidence) | `notify_trade_reminders` |
| **Portfolio Alerts** | Investment holdings crossing the thresholds you set | Configured on the Holdings tab |
| **Trade Comments** | Comments on your public trades from other users | Always enabled |
| **Achievement Earned** | Gamification achievements unlocked | Always enabled |
| **Level Up** | XP level progression updates | Always enabled |
| **Challenge Updates** | Challenge joined or completed | Always enabled |
| **Leaderboard Ranking** | Changes to your leaderboard position | Always enabled |
| **Broker Reconnection** | A broker connection needs to be re-authorized, or will soon | Always enabled |
| **Web Mention Alerts** | Matches for your web mention rules | `notify_web_mentions` |

## Managing Notification Preferences

### Global Preferences

1. Navigate to **Profile** and open the **Notifications** tab.
2. Toggle each notification category on or off:
    - **News on Open Positions** -- receive alerts when news breaks for your current holdings
    - **Earnings Announcements** -- get notified about upcoming earnings
    - **Trade Reminders** -- behavioral pattern warnings and trade-related reminders
    - **Price Alerts** -- enable or disable all price alert notifications
    - **Marketing Emails** -- weekly summaries, product tips, and similar emails

### Per-Alert Preferences

Each individual price alert has its own notification method settings:

- **Browser enabled** -- receive in-app real-time notification
- **Email enabled** -- receive email notification
- **Push enabled** -- receive a push notification on your iOS devices

The web form shows the browser and email options. The push option is set from the iOS app; alerts created on the web, and alerts created before this option existed, have push enabled by default. At least one notification method must be enabled per alert.

## Notification Center

The **Notifications** page provides a unified view of all your notifications:

- View price alert triggers, trade comments, achievements, and other account notifications in one feed
- Mark notifications as read, or use **Mark all read**
- Select notifications to delete, or use **Clear all**
- Paginated view (20 per page) with newest notifications first

General notifications (achievements, news, broker notices, and similar) are listed for the past 30 days. Price alert triggers and trade comments remain until you delete them.

The notifications API also supports filtering by unread status and by category, which the mobile app uses for its notification tabs. Categories are `alerts`, `trades`, `achievements`, `mentions`, `account`, `news`, and `other`, and each category is paginated separately.

### Unread Count

The notification badge in the navigation bar displays your total unread count, combining unread price alert notifications, trade comments, and general notifications.

## Enrichment Updates

When you import trades, the system enriches them with additional data (company names, sectors, etc.). The notification stream delivers real-time enrichment status updates so you can see progress without refreshing the page.

## System Announcements

Administrators can broadcast system-wide announcements to all connected users through the notification stream. These appear as system notifications in the notification center.
