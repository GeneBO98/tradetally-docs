# Administration

This page covers the admin tasks on a self-hosted TradeTally instance: creating the first admin, controlling sign-ups, managing users, setting instance-wide AI defaults, running the stock scanner, and backups.

## The First Admin

The first account registered on a new instance becomes the administrator. It is verified automatically and does not need approval, whatever `REGISTRATION_MODE` is set to, so you can always create it, even with registration disabled.

Later accounts are created as regular users. An admin can promote any user to admin from **Admin** > **Users**.

To open the admin area, select your name or avatar at the bottom of the sidebar to open the user menu, then choose **Admin**. The menu item appears only for admins.

## Registration Modes

`REGISTRATION_MODE` in `.env` controls who can create an account after the first admin:

| Mode | Behaviour |
|------|-----------|
| `open` (default) | Anyone who can reach the instance can register. |
| `approval` | Anyone can register, but new accounts cannot sign in until an admin approves them. The user sees "Please wait for admin approval before you can sign in." |
| `disabled` | No new accounts. Only the very first account on an empty instance can be created. |

An unrecognised value is treated as `open`. After changing the mode, apply it with `docker compose up -d` (Docker) or restart the backend (native).

If [email is configured](docker.md#email-smtp), new users must also confirm their email address before signing in. Without email, accounts are verified automatically.

## Users

**Admin** > **Users** opens **User Management**, which lists every account with its status, last activity, import count, and trade count. The header shows totals for all, active, and pending users.

### Finding Users

Filter the list by **Search** (name or email), **Role**, **Status**, **Marketing**, and a **Joined From** / **Joined To** date range, then select **Apply Filters**. **Reset** clears the filters, and **Export CSV** downloads the current list.

### Status Badges

Each user shows three badges:

- **Active** / **Inactive**: whether the account can be used
- **Verified** / **Unverified**: whether the email address is confirmed
- **Approved** / **Pending**: whether an admin has approved the account (relevant in `approval` mode)

### Actions

| Action | What it does |
|--------|--------------|
| Role selector | Switch a user between **User** and **Admin**. |
| **Verify** | Mark an unverified email address as verified, for example when a user cannot receive the verification email. |
| **Approve** | Approve a pending account so the user can sign in. |
| **Deactivate** / **Activate** | Block or restore access without deleting data. |
| **Delete** | Permanently remove the user and their related data after you confirm with **Delete User**. |

To prevent lockouts, you cannot demote, deactivate, or delete the last remaining admin, and you cannot delete your own account from this page.

## AI Provider Defaults

AI features use the provider, model, and key saved in the app, not environment variables. Admins set the defaults for everyone under **Settings** > **AI & Integrations**. Two admin-only cards appear below the personal AI settings:

![The Settings page](../assets/images/screenshots/settings.png)

**Admin AI Provider Settings**

- **Default AI Provider** and **Default Model**: used by every user who has not chosen their own provider.
- API key, or API URL for Ollama, LM Studio, and Custom providers.
- **Follow-up Question Checker**: optionally, a smaller model that approves trading-related follow-up questions before the default model runs. Choose **Enabled**, then a **Checking Provider** and **Checking Model**.
- Select **Save Admin AI Settings**.

**Admin CUSIP AI Provider Settings**

- The default provider for AI CUSIP lookups. If it is not set, the main admin provider is used.
- Select **Save Admin CUSIP AI Settings**.

Users can override these defaults in their own **AI Provider Settings** and **CUSIP AI Provider Settings** cards. Saved keys are encrypted with `BROKER_ENCRYPTION_KEY`.

AI CUSIP lookups only run when `ENABLE_AI_CUSIP_RESOLUTION=true`. For the supported providers, local model endpoints, and the CUSIP resolution order, see [API Configuration](../getting-started/api-keys.md#ai-provider-configuration).

## Stock Scanner

The 8 Pillars stock scanner on **Investing** > **Investments** > **Stock Scanner** scans Russell 2000 stocks. It runs automatically each quarter, with a daily check that re-runs it when results are missing or out of date (controlled by `ENABLE_STOCK_SCANNER` and `STOCK_SCANNER_CATCHUP_CRON`, see [Other Settings](docker.md#other-settings)).

On a new instance there are no results until the first scan finishes. To start one now, admins can select **Trigger Scan** in the scanner header. The scan runs in the background and the header shows its progress (**Scanning... N%**). A full scan takes a while because it fetches data for every stock. **Trigger Scan** works even when the scheduled scan is turned off.

## Backups

Admins manage in-app backups under **Admin** > **Backups** (**Backup Management**): scheduled backups, retention, manual backups, and restore. Host-level backups with the backup scripts are also recommended. See [Backup & Restore](backup.md).

## Anonymous Error Reporting (Opt-In)

Self-hosted instances can optionally send anonymous daily error counts back to TradeTally to help find and fix server bugs. It is **off by default** and can only be enabled by an administrator.

- **Enable or disable**: go to **Settings** > **System** > **Anonymous error reporting**. The same screen shows the exact pending report that will be sent next and the last report sent.
- **Force off via environment**: set `TELEMETRY_DISABLED=true` or `DO_NOT_TRACK=1` to keep reporting permanently off regardless of the UI toggle. Turning it off deletes the random install ID and any unsent counts.
- **What is sent**: structural error fingerprints (error class/code, route template, TradeTally-only stack frames, and counts) plus basic runtime versions (`app_version`, `install_type`, Node/Postgres major versions, OS/arch) and a random UUID rotated every 30 days.
- **What is never sent**: error messages, real URLs, query strings, request bodies, trades, symbols, accounts, usernames, emails, hostnames, or IP addresses.

## Post-Install Checklist

- [ ] Register the first account (the admin).
- [ ] Choose a `REGISTRATION_MODE`.
- [ ] Add market data keys. See [API Configuration](../getting-started/api-keys.md).
- [ ] Set **Admin AI Provider Settings** if you want AI features for all users.
- [ ] Configure [email](docker.md#email-smtp) if users need password resets.
- [ ] If you use a reverse proxy, set `TRUST_PROXY`. See [Reverse Proxy / HTTPS](docker.md#reverse-proxy-https).
- [ ] Enable **Automatic Backups** and store `BROKER_ENCRYPTION_KEY`, `JWT_SECRET`, and `DB_PASSWORD` somewhere safe off the server.
