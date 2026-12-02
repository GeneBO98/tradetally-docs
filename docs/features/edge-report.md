# Edge Report

A weekly read on what is working in your trading and what is costing you money, with one concrete thing to work on next week.

## Overview

Go to **Reports** > **Edge Report** (Pro) in the sidebar. Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Each report covers one Monday to Sunday week of closed trades and shows:

- Your numbers for the week, compared with the week before
- **Your edge**: the group of trades that made you the most money
- **Your leak**: the pattern that cost you the most
- **This week's action item**: one specific change for next week
- **Coach's notes**: a short written summary
- **Playbook adherence**, if you use [Playbooks](playbooks.md)

![Edge Report showing the week summary, edge, leak, and action item](../assets/images/screenshots/edge-report.png)

## Getting a Report

Reports are created two ways:

- **Automatically**: when the weekly email is turned on (see [Weekly Email](#weekly-email)), a report for the previous week is generated every Monday.
- **On demand**: click **Generate latest report** in the page header (or **Generate now** if you have no reports yet).

Generating on demand builds the report for the most recent completed week. If that week has no closed trades, the report covers the most recent week that does. Generating again for the same week replaces the earlier report. If you have no closed trades at all, the page shows "No completed trades in the report period, so no report was generated".

Sample trades are left out of every report.

### Choosing a Week

When you have more than one report, a row of week buttons (for example **Nov 17 – Nov 23**) appears at the top. Click one to view that week. Your 12 most recent reports are listed.

## Report Sections

### Week Summary

The card is titled **Week of** *start* **–** *end* and shows when the report was generated.

| Metric | Description |
|--------|-------------|
| **Net P&L** | Total P&L for the week, with the change versus the prior week |
| **Win Rate** | Win rate for the week, with the change in percentage points versus the prior week |
| **Trades** | Number of closed trades, with wins and losses |
| **Profit Factor** | Gross profit divided by gross loss |

### Your Edge

The most profitable group of trades for the week, chosen from three dimensions:

- A **strategy** (for example "Breakout strategy")
- A **symbol**
- An **entry hour** (shown as "Trading around 10:00 AM")

Groups with at least two trades are preferred, so a single lucky trade is not called your edge. The card shows the group's trade count, win rate, and P&L. If no group made money, the card reads "No repeatable edge stood out this week".

### Your Leak

The pattern with the largest dollar cost for the week. The candidates are:

| Leak | When it applies |
|------|-----------------|
| **Losing symbol** | The symbol with the largest net loss |
| **Losing strategy** | The strategy with the largest net loss |
| **Oversized losing trades** | You had at least two losers and your average loser was more than 1.5 times your average winner |
| **Consecutive losses** | You had three or more losing trades in a row |

The card explains the leak in a sentence, for example how much a symbol cost you or how much larger your average loser was than your average winner. If none of these apply, it reads "No significant leak detected this week."

### This Week's Action Item

One concrete instruction tied to the leak. For example, a losing symbol suggests cutting size or sitting it out, oversized losers suggest capping each loss at your average winner, and a losing streak suggests stopping for the day after two consecutive losses.

### Coach's Notes

A short narrative summary of the week. When an AI provider is configured for your account or as the server default, it is written by that provider, using your trading profile and playbooks for context. Without an AI provider, or if the AI call fails, a plain summary of the same figures is shown instead, so a report is always produced.

To set up an AI provider on a self-hosted instance, see [Settings](settings.md) and [Administration](../deployment/admin.md).

### Playbook Adherence

Shown when you have at least one playbook. It summarizes your playbook reviews:

| Metric | Description |
|--------|-------------|
| **Reviewed trades** | Trades reviewed against a playbook |
| **Followed plan** | Reviews marked as following the plan |
| **Broke plan** | Reviews marked as breaking the plan |
| **Avg adherence** | Average adherence score |

These figures cover all of your playbook reviews, not only the report week.

## Weekly Email

To receive each report by email every Monday:

1. Go to **Settings** > **General** > **Analytics Preferences**.
2. Turn on **Weekly Edge Report**.
3. Click **Save Analytics Settings**.

The empty Edge Report page also has an **Enable weekly emails** button that opens Settings.

The weekly run happens on Monday morning (11:30 UTC by default) and covers the previous Monday to Sunday. Weeks with no closed trades are skipped. While the email setting is on, a report you generate with **Generate latest report** is emailed as well.

!!! note "Self-hosted email"
    The email is sent only when SMTP is configured (`EMAIL_HOST`, `EMAIL_USER`, `EMAIL_PASS`, `EMAIL_FROM`). Without it, reports are still generated and shown on the Edge Report page.

## Next Steps

- [AI Chat](ai-chat.md) - Ask follow-up questions about your week
- [Playbooks](playbooks.md) - Review trades against your plan
- [Analytics](analytics.md) - Full performance breakdowns
