# Alerts and Notifications

Set price alerts on symbols and get notified when targets are hit.

## Overview

TradeTally's alerts and notifications let you monitor price movements and receive updates through several channels. Price alerts **(Pro)** can notify you in the browser, by email, by push notification on the iOS app, and through webhook destinations such as Slack or Discord.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

The notification system also delivers other event types, including trade comments from the community, earnings announcements, news alerts for open positions, behavioral pattern warnings, trades to check, achievement and challenge updates, import outcomes, broker sync incidents, journal updates, and broker reconnection reminders.

![Price Alerts page with webhook destinations and the alert list](../assets/images/screenshots/alerts.png)

## Price Alerts

### Alert Types

| Alert Type | Description | Required Field |
|-----------|-------------|----------------|
| **Price Above** | Triggers when the price rises to or above a target | Target price |
| **Price Below** | Triggers when the price falls to or below a target | Target price |
| **% Change** | Triggers when the price changes by a given percentage | Change percentage |

### Creating a Price Alert

1. Open **Price Alerts** from the user menu (click your name at the bottom of the sidebar), or open the **Price Alerts** tab on **Investing > Watchlists**.
2. Click **Create Alert**.
3. Enter the stock symbol (for example, `AAPL`). The form shows the symbol's current price below the symbol field so you can pick a sensible target. If the price cannot be loaded, click **Retry**.
4. Select the **Alert Type**: **Price Above**, **Price Below**, or **% Change**.
5. Enter the target price or change percentage.
6. Choose notification methods:
    - **Email notifications**: sends an email when the alert triggers
    - **Browser notifications**: real-time in-app alerts while TradeTally is open
7. Optionally check **Repeat alerts (re-trigger after 1 hour)** to keep the alert active after it triggers.
8. Click **Create**.

On tradetally.io, each account can have up to 100 active price alerts. Triggered one-time alerts don't count toward the limit. Self-hosted instances have no limit.

!!! note "Price validation"
    The target is checked against the current market price. A Price Above alert must have a target higher than the current price, and a Price Below alert must have a target lower than it. You also cannot create a second active alert of the same type at the same target price for a symbol.

### Managing Alerts

The **Price Alerts** page lists your alerts with their status (active, triggered, or triggered with repeat), the notification methods in use, and the date created. From the list you can:

- **Edit** an alert's target price or change percentage, notification methods, or repeat setting. To change the symbol or alert type, delete the alert and create a new one.
- **Test** an alert (see [Testing Alerts](#testing-alerts))
- **Delete** alerts you no longer need
- Filter by symbol, or switch the **Status** filter between **Active Only** and **All Alerts**
- Click **Refresh** to reload the list

A one-time alert stops after it triggers and stays in the list as triggered. The web app has no option to reactivate it, so create a new alert if you want to watch the same level again.

The status panel at the top of the page shows whether the market is open and whether your browser is connected to the live notification stream. If your browser has not granted notification permission yet, click **Enable browser notifications**.

### How Alerts Trigger

A background process checks active alerts against current market data:

- **Price Above** alerts trigger when the current price is greater than or equal to the target
- **Price Below** alerts trigger when the current price is less than or equal to the target
- **% Change** alerts trigger when the absolute percentage change meets or exceeds the threshold

A repeating alert triggers at most once per hour. After it fires, it is skipped until at least an hour has passed since the last trigger.

When an alert triggers:

1. The trigger is recorded in your notifications.
2. A browser notification is sent if you have TradeTally open.
3. An email is sent if email is enabled on the alert and email is configured on the server.
4. A push notification is sent to your iOS devices, unless push is turned off for that alert.
5. The alert is sent to any webhook destinations you configured.
6. A one-time alert is marked inactive. A repeating alert stays active and records the trigger time.

### Webhook Destinations (Slack, Discord, Custom)

You can send every triggered price alert to Slack, Discord, or a custom HTTP endpoint. Manage webhook destinations from the **Webhook Destinations** section of the **Price Alerts** page, the **Price Alerts** tab on **Investing > Watchlists**, or **Profile > Notifications**.

1. Click **Add Webhook**.
2. Choose the **Destination Type** (Slack, Discord, or Custom). Slack and Discord URLs are detected automatically and the type is set for you.
3. Enter the webhook URL and an optional **Description**. Custom destinations can also send extra HTTP headers (click **Add Header**).
4. Use the test button on a destination to send a sample delivery. Each destination shows when it last delivered or failed, and whether it is disabled.

Slack and Discord destinations receive a formatted chat message. Custom destinations receive the standard signed TradeTally webhook payload for the `price_alert.triggered` event (see [API Keys and Webhooks](api-webhooks.md#webhooks)).

### Testing Alerts

Click **Test** on an alert to check that in-app notifications reach you. The test adds a "TEST ALERT" entry to your notifications and shows it in the browser if you have TradeTally open. It does not send an email, a push notification, or a webhook delivery, and it does not change the alert.

To test a webhook destination, use the test button on that destination instead.

## Notification Channels

### In-App Notifications

Real-time notifications are delivered over a live connection to the server while you are signed in with TradeTally open. The live connection is **(Pro)**.

The notification bell sits in the icon row at the bottom of the sidebar. It shows your unread count and opens a list of recent unread notifications, with a **View all notifications** link to the full Notifications page.

### Email Notifications

Price alert emails are sent when a target is hit, provided:

- Email is enabled on the alert
- Email is configured on the server (SMTP settings in `.env`)
- You have email notifications enabled in your preferences

!!! warning "Email configuration required"
    Email alerts require a working SMTP configuration. Self-hosted users must configure `EMAIL_HOST`, `EMAIL_USER`, and `EMAIL_PASS`. See the deployment documentation for details.

### Push Notifications (Mobile)

Push notifications are delivered to registered iOS devices through the Apple Push Notification service (APNs). This requires:

- `ENABLE_PUSH_NOTIFICATIONS=true` in the environment
- An APNs key file and credentials configured (`APNS_KEY_PATH`, `APNS_KEY_ID`, `APNS_TEAM_ID`)
- A device token registered by the mobile app
- Push notifications left enabled in the app's notification preferences

Push notifications are sent for price alerts and for new inbox notifications: achievements, level ups, challenges joined or completed, leaderboard ranking updates, news on open positions, earnings announcements, behavioral alerts and trade reminders, portfolio alerts, broker reconnection notices, and web mention alerts. The per-category preferences below apply to push as well, and a push failure never prevents the notification from being saved to your inbox or shown in the browser. See [Mobile App](mobile.md#push-notifications) for setup details.

## Notification Types

| Notification Type | Description | Preference Setting |
|------------------|-------------|-------------------|
| **Price Alerts** | Target price reached or percentage change exceeded | Price Alerts |
| **Earnings Announcements** | Upcoming earnings for watchlist symbols and open positions | Earnings Announcements |
| **News on Open Positions** | Breaking news for stocks you currently hold | News on Open Positions |
| **Trade Reminders** | Behavioral analytics alerts such as revenge trading | Trade Reminders |
| **Trades to Check** | Stored trades that need manual review (such as options that expired in the money at $0, unclear splits, unclear profits or missing entry prices, or misread imports); clicking opens the filtered list (`needs_review=true`), the trade, or the Import page | Always on |
| **Trades Updated** | Summary of automatic profit or position repairs applied to older stored trades; clicking opens the updated trade or the Trades page | Always on |
| **Portfolio Alerts** | Investment holdings crossing the thresholds you set | Set on the Holdings tab |
| **Trade Comments** | Comments on your public trades from other users | Always on |
| **Achievement Earned** | Gamification achievements unlocked | Always on |
| **Level Up** | XP level progression updates | Always on |
| **Challenge Updates** | Challenge joined or completed | Always on |
| **Leaderboard Ranking** | Changes to your leaderboard position | Always on |
| **Broker Reconnection** | A broker connection needs to be re-authorized, or will soon | Always on |
| **Import Outcomes & Sync Incidents** | Completed or failed CSV imports and broker sync errors or warnings | Always on |
| **Journal Updates** | Updates and reminders related to your trading journal | Always on |
| **Web Mention Alerts** | Matches for your web mention rules | Always on (controlled by your web mention rules) |

## Managing Notification Preferences

### Global Preferences

1. Open **Profile** from the user menu and select the **Notifications** tab.
2. Toggle each category on or off:
    - **News on Open Positions** **(Pro)**: alerts when news breaks for stocks you have open positions in
    - **Earnings Announcements** **(Pro)**: upcoming earnings for your watchlist
    - **Trade Reminders** **(Pro)**: behavioral pattern warnings such as revenge trading
    - **Price Alerts** **(Pro)**: turn all price alert notifications on or off
    - **Marketing Emails**: weekly trading summaries, product tips, and similar emails

### Per-Alert Preferences

Each price alert has its own notification methods:

- **Browser notifications**: in-app real-time notification
- **Email notifications**: email notification
- **Push**: push notification on your iOS devices

The web form shows the browser and email options. The push option is set from the iOS app; alerts created on the web have push enabled by default. At least one notification method must be enabled per alert.

## Notifications Page (Pro)

The **Notifications** page (`/notifications`, or **View all notifications** in the bell menu) shows all your notifications in one feed:

- Price alert triggers, trade comments, achievements, and other account notifications
- Mark notifications as read, or use **Mark all read**
- Select notifications to delete, or use **Clear all**
- 20 notifications per page, newest first

General notifications (achievements, news, broker notices, and similar) are listed for the past 30 days. Price alert triggers and trade comments remain until you delete them.

The notifications API also supports filtering by unread status and by category, which the mobile app uses for its notification tabs. Categories are `alerts`, `trades`, `achievements`, `mentions`, `account`, `news`, and `other`, and each category is paginated separately.

### Unread Count

The badge on the notification bell shows your total unread count, combining unread price alert notifications, trade comments, and general notifications.

## Enrichment Updates

When you import trades, TradeTally enriches them with additional data (company names, sectors, and so on). The live notification stream delivers enrichment status updates so you can see progress without refreshing the page.

## System Announcements

Administrators can broadcast system-wide announcements to all connected users through the notification stream. These appear as system notifications.
