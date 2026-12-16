# Prop Firm

Track a funded or evaluation account against its firm's rules: daily loss limit, maximum drawdown, profit target, and minimum trading days.

## Overview

Prop firm evaluations end the moment you break a rule. The Prop Firm page attaches those rules to one of your trading accounts as a **rule profile**, then measures the account's trades against them: how much room you have left today, how far you are from the drawdown floor, how close you are to the profit target, and whether any rule has already been broken.

Navigate to **Strategy** > **Prop Firm** in the sidebar, or go to `/analysis/prop-firm`.

![Prop Firm page showing a rule profile with profit target, drawdown buffer and daily loss meters](../assets/images/screenshots/prop-firm.png)

## Before You Start

A rule profile is tied to a [trading account](accounts.md) by its **Account Identifier**, and it reads the trades imported or synced into that account. So:

- The account must exist on the **Accounts** > **Trading Accounts** page and have an account identifier. Accounts without one don't appear in the profile form.
- The trades you want measured must be linked to that account. See [Account Detection During Import](accounts.md#account-detection-during-import).
- Each account can have one rule profile.

Archived accounts don't appear in the account list when you create a profile. A profile that already exists keeps working after its account is archived.

## Creating a Rule Profile

1. Click **Add rule profile**.
2. Fill in the form:

| Field | Required | Description |
|---|---|---|
| **Trading account** | Yes | The account the rules apply to. It can't be changed after the profile is created. |
| **Label** | No | A display name, for example "Topstep 50K eval". Defaults to the account identifier. |
| **Account size** | Yes | The starting balance of the evaluation or funded account. |
| **Evaluation start date** | Yes | Only trades on or after this date count. |
| **Minimum trading days** | No | The number of days with closed trades the firm requires before you can pass. |
| **Max daily loss** | No | The most you can lose in a single day. |
| **Profit target** | No | The profit you need to pass. |
| **Max drawdown** | No | The most the account can fall from its reference point before it fails. |
| **Drawdown mode** | No | **Static** or **Trailing** (see below). Defaults to Static. |

3. Click **Add profile**.

Leave a rule blank if your firm doesn't use it. Its meter is then hidden and it is never flagged as broken.

### Static vs. Trailing Drawdown

| Mode | Label in the form | How the floor works |
|---|---|---|
| **Static** | Static (fixed floor below start) | The floor is fixed at **Account size** minus **Max drawdown**. |
| **Trailing** | Trailing (floor follows high water) | The floor is the highest closing equity so far minus **Max drawdown**. It moves up with each new high and never moves back down. |

Both modes start at the same floor before your first trade.

## Reading a Profile Card

Each profile appears as a card headed by its label, a status badge, and the line "Account ... since ..." showing the identifier and start date.

### Status Badge

| Badge | Meaning |
|---|---|
| **On track** | No rule broken and no limit close to being reached |
| **Warning** | 25% or less of today's daily loss limit is left, or the drawdown buffer is down to 25% or less of **Max drawdown** |
| **Breached** | At least one day broke the daily loss limit or closed below the drawdown floor |
| **Passed** | Total P&L has reached the profit target, the minimum trading days are met, and no rule was broken |

A breach doesn't clear with later profits: once a day breaks a rule, the badge stays **Breached** unless that day's trades or the profile's rules change.

### Headline Numbers

- **Equity**: account size plus total P&L since the start date, with the total P&L shown below it
- **Today**: P&L for today
- **High Water**: the highest closing equity reached
- **Trading Days**: days with closed trades since the start date, shown against the minimum when you set one

### Meters

- **Profit target**: P&L so far against the target, with a percentage
- **Drawdown buffer**: the mode, the current floor, and how much is left before equity reaches it
- **Daily loss headroom**: how much of today's daily loss limit is left. Losses use it up; gains don't add to it.

The drawdown and daily loss bars turn amber at 25% remaining and red when nothing is left.

### Rule Breaches

When a rule has been broken, a banner lists each breach with its date, the rule (**Daily loss limit** or **Drawdown floor**), and the amount. The first five are listed, oldest first, followed by a count of the rest.

## How It Is Calculated

The page works from the closed trades in your journal:

- Trades are grouped by trade date. Each day's realized P&L is added to the running equity.
- A day breaks the daily loss rule when its P&L is a bigger loss than **Max daily loss**.
- A day breaks the drawdown rule when equity at the end of that day is below the floor.
- Trades in other currencies are converted to US dollars, and amounts on the page are shown in dollars.

!!! warning "End-of-day accounting, not a live risk engine"
    Your journal holds realized P&L per trade, not your account's open equity during the day. An intraday drawdown that recovered before the close won't show up here, and the page doesn't watch open positions. Use your broker's or firm's own dashboard for real-time limits.

Because the numbers come from your trades, keep the account's trades up to date with [Broker Sync](broker-sync.md) or regular [imports](../usage/importing-trades.md).

## Editing and Deleting

- Click **Edit** on a card, change the fields, and click **Save changes**. The trading account can't be changed; delete the profile and create a new one to move the rules to another account.
- Click **Delete**, then **Delete** in the confirmation dialog. Only the rule profile is removed. Your trades are not affected.

When an evaluation ends, you can delete its profile, or [archive the account](accounts.md#archiving-an-account) to keep its history out of your active account lists.

## Hypothetical Challenge Simulator

Before paying for a new evaluation, use the collapsible **Challenge Simulator** card on the Prop Firm page to test how your own trading history would perform under a firm's rules.

- Resamples your historical daily P&L into simulated evaluation runs.
- Steps each run against the rules you configure: **profit target**, **max daily loss**, **static or trailing drawdown**, and **trading-day limits**.
- Estimates your **pass and fail odds** so you can see whether your current risk and consistency fit the challenge rules before starting.

The card's collapsed state is remembered and synced across devices.

## Where Else the Rules Are Used

- **What-If Mistake Simulator** on the [Performance](analytics.md) page: the daily loss limit rule defaults to your tightest prop firm daily loss limit.
- **AI features**: your rule profiles (account size, daily loss, drawdown and profit target) are included in the context TradeTally gives the AI, so its feedback can take your firm's limits into account. See [AI Chat](ai-chat.md).

## Related

- [Trading Accounts](accounts.md)
- [Broker Sync](broker-sync.md)
- [Analytics](analytics.md)
