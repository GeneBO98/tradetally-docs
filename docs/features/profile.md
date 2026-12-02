# Profile

Manage your account information, security settings, trading profile, and public trading presence.

## Overview

The **Profile** page is where you manage your account. Open it from the user menu: click your name at the bottom of the sidebar and choose **My Profile**. From here you can update your personal information, set up two-factor authentication and passkeys, manage API keys and notification preferences, describe your trading for the AI features, and delete your account.

![Profile page](../assets/images/screenshots/profile.png)

The page is organized into four tabs:

| Tab | Contents |
|-----|----------|
| **Profile** | Profile picture, profile information, and the Danger Zone for deleting your account |
| **Security** | Two-factor authentication, passkeys, and API keys |
| **Notifications** | Notification preferences and price alert webhook destinations |
| **Trading Profile** | Risk tolerance, experience level, average position size, after-trade excursion tracking, trading strategies, styles, markets, goals, sector preferences, and what the AI should know about you |

App-wide preferences such as analytics settings, AI providers, privacy, and data export live on the separate [Settings](settings.md) page.

## Profile Picture

Upload a PNG, JPG, or WebP image (up to 50 MB) from the **Profile** tab. The image is resized to 512x512 and is used in the sidebar and on your public profile. Click **Save photo** to apply it, or **Remove photo** to return to the initials avatar.

## Profile Information

### Editable Fields

| Field | Description | Notes |
|-------|-------------|-------|
| Full Name | Your display name | Optional |
| Email | Account email address | Requires 2FA to be enabled before changes are allowed |
| Timezone | Preferred timezone | All trade times display in this timezone |
| Time Format | 12-hour or 24-hour | Affects time display across the entire application |

!!! note "Username is permanent"
    Your username is set during registration and cannot be changed. It is your unique identifier and forms part of your public profile URL.

### Updating Your Profile

1. Open **Profile** from the user menu and select the **Profile** tab.
2. Change any of the editable fields.
3. Click **Update Profile** to save.

## Trading Profile

The **Trading Profile** tab describes how you trade. TradeTally uses it to tailor AI analysis, recommendations, and insights.

- **Risk tolerance**, **experience level**, and **average position size**
- **After-trade excursion tracking**: how long after exit to keep measuring price movement, either automatically from your trading profile or a manual duration
- **Trading strategies**, **styles**, **primary markets**, **goals**, and **preferred sectors**: click the options that apply

### What the AI Should Know About You

This section feeds every AI feature: AI chat, trade analysis, recommendations, and insights.

| Field | Limit | Use it for |
|-------|-------|------------|
| **About my trading** | 2,000 characters | In your own words: what you trade, your rules, and what you are working on right now |
| **Things the AI should remember** | 20 notes, 300 characters each | Short facts the AI carries into every conversation, such as "I overtrade after green days" |

To add a memory note, type it and click **Add** (or press Enter). Click **Remove** next to a note to delete it.

Click **Update Trading Profile** to save. Notes you add or remove are not saved until you click this button.

See [AI Chat](ai-chat.md) for how the AI uses this information.

## Public Profile

Every user has a public profile URL at `/u/:username`. Public profiles are **off by default**. While yours is off, visitors see "This profile is private" instead of your trading data.

### Turning On Your Public Profile

1. Open **Settings** and stay on the **General** tab.
2. In **Privacy Settings**, turn on **Public Profile**.
3. Click **Save Privacy Settings**.

If you mark a trade public while your profile is private, TradeTally asks whether you want to make your profile public. Click **Yes, make my profile public** to turn it on.

When your profile is public, the page is visible to anyone, even without a TradeTally account.

### What the Public Profile Shows

- **Avatar**: your profile picture or an initials avatar
- **Username**: displayed as @username
- **Full Name**: if provided
- **Member Since**: account creation date
- **Public Trades**: trades you have marked public

### Public Trade Sharing

To share a trade, check **Make this trade public** on the trade form. Public trades appear on your profile page. Each shared trade shows:

- Symbol, side (long/short), and open/closed status
- Entry and exit prices
- Quantity
- P&L in dollars and percentage
- Tags applied to the trade
- Notes (if any)

Visitors can click through to view full trade details.

Profiles that do not exist return "User not found".

## Two-Factor Authentication (2FA)

Two-factor authentication requires a code from an authenticator app in addition to your password.

### Enabling 2FA

1. Open **Profile** and select the **Security** tab.
2. Find the **Two-Factor Authentication** section.
3. Click **Enable 2FA**.
4. Scan the QR code with your authenticator app (Google Authenticator, Authy, and so on).
5. Enter the verification code to confirm setup.
6. Save your backup codes in a secure location.

### When 2FA Is Enabled

- A green status message confirms 2FA is active
- The number of remaining backup codes is displayed
- You can turn 2FA off with the **Disable 2FA** button
- Email address changes become available (they are locked while 2FA is off)

!!! warning "Backup codes"
    Store your backup codes securely. If you lose access to your authenticator app, backup codes are the only way to recover your account.

### Disabling 2FA

1. Click **Disable 2FA** in the Two-Factor Authentication section.
2. Confirm when prompted.

After disabling 2FA, email changes are locked again until 2FA is re-enabled.

## Passkeys

Passkeys let you sign in without a password, using your device's biometrics, a security key, or a PIN.

### Managing Passkeys

The Passkeys section lists all registered passkeys with:

- **Device Name**: identifier for the passkey
- **Date Added**: when the passkey was registered
- **Last Used**: most recent sign-in with this passkey

### Adding a Passkey

1. Open **Profile** and select the **Security** tab.
2. Find the **Passkeys** section.
3. Click **Add passkey**.
4. Follow your browser or device prompt to register the credential.
5. The new passkey appears in your list.

### Removing a Passkey

1. Find the passkey in the list.
2. Click **Delete** next to it.
3. Confirm the deletion.

!!! info "Browser support"
    Passkey support depends on your browser and operating system. Most modern browsers on recent OS versions support passkeys.

!!! note "Face ID and Touch ID in the iOS app"
    The iOS app can also offer Face ID or Touch ID sign-in after you log in with your password. This is separate from passkeys and is set up in the app. See [Mobile App](mobile.md#biometric-login).

## API Keys

The **Security** tab also lists your personal API keys **(Pro)**. Each key shows its name, key prefix, permissions, last used date, and expiration. You can **Create API Key**, **Deactivate** or **Activate** a key, or **Delete** it. See [API Keys and Webhooks](api-webhooks.md) for details.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

## Notifications

The **Notifications** tab holds your notification preferences and, for price alerts, your webhook destinations. See [Alerts and Notifications](alerts-notifications.md#managing-notification-preferences).

## Community Features

Your profile connects you to the wider TradeTally community:

- **Public Trades**: share trades on your profile for others to learn from
- **Leaderboard Participation**: you appear on leaderboards under an anonymous name (see [Leaderboards](leaderboards.md))
- **Peer Comparisons**: traders with similar characteristics can be compared through peer group filters on the leaderboard

## Deleting Your Account

The **Danger Zone** at the bottom of the **Profile** tab permanently deletes your account, including all trades, analytics data, and settings. This cannot be undone.

1. Click **Delete My Account**.
2. Enter your password to confirm.
3. Click **Delete Account**.

Your account is deleted immediately and you are logged out. For security, deletion attempts are limited to 5 per 15 minutes.

!!! tip "Export first"
    Download a backup of your data from **Settings > Data Management** before deleting your account. Deleted accounts cannot be restored.

## Related Settings

Some settings that affect your experience live outside the Profile page:

- **Dark mode**: switch between light and dark appearance from the button in the sidebar
- **App preferences, privacy, AI providers, and data export**: see [Settings](settings.md)
