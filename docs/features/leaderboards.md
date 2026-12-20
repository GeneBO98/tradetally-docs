# Leaderboards and Gamification

Track achievements, compare results with other traders, and level up through TradeTally's gamification system.

## Overview

Open **Community > Leaderboard** in the sidebar (`/leaderboard`). You earn experience points (XP) by unlocking achievements and completing challenges, and you appear in leaderboard rankings across several categories. The system is built to reward disciplined habits rather than risk-taking.

!!! info "Background processing"
    Gamification is enabled by default. A background scheduler refreshes leaderboards, creates the rotating weekly and monthly challenges, and updates challenge progress. Setting `ENABLE_GAMIFICATION=false` (or `DISABLE_BACKGROUND_JOBS=true`) in your `.env` file stops that scheduler.

## XP and Leveling

Every achievement you unlock awards XP, which accumulates to determine your level. Your current level, total points, and progress toward the next level are shown in the page header with a radial progress indicator.

| Level | XP needed from the previous level | Cumulative XP |
|-------|-----------------------------------|---------------|
| 1     | 0                                 | 0             |
| 2     | 100                               | 100           |
| 3     | 100                               | 200           |
| 4     | 150                               | 350           |
| 5     | 200                               | 550           |
| 6     | 250                               | 800           |

Levels 2 and 3 each need 100 XP. From level 4 onward, each level needs 50 more XP than the one before it. There is no level cap. Challenge rewards count toward the same XP total as achievements.

## Page Tabs

The Leaderboard page has four tabs: **Overview**, **Achievements**, **Challenges**, and **Rankings**. The last tab you viewed is remembered.

You can link straight to a tab with the `tab` query parameter:

| Tab | Link |
|-----|------|
| Overview | `/leaderboard?tab=overview` |
| Achievements | `/leaderboard?tab=achievements` |
| Challenges | `/leaderboard?tab=challenges` |
| Rankings | `/leaderboard?tab=leaderboards` |

### Overview

The Overview tab gives a quick snapshot of your progress:

- **Achievements**: total number of achievements earned
- **Rank**: your current overall leaderboard position
- **Current Streak**: consecutive days with trading activity
- **Progress**: XP bar showing progress toward the next level

Below the stats cards, **Recent Achievements** lists your most recently unlocked achievements with their XP values. Click **Check for new achievements** to check your latest trading data right away instead of waiting for the background job.

### Achievements

A grid of all available achievements. Each card shows:

- Achievement name and description
- XP reward
- Earned or locked status
- Date earned (if unlocked)
- Rarity: the share of traders who have earned it, for example "4.2% of traders". Hover over it to see how many traders that is.

The rarity percentage is colored by how rare the achievement actually is (2% or less, up to 10%, up to 30%, up to 60%, and more common), not by its XP value.

Earned achievements have a highlighted border and an "Earned" badge. Locked achievements are dimmed with a lock icon.

**Achievement categories include:**

- **Trading Milestones**: first trade and trade count thresholds (10, 50, 100, 500 trades)
- **Profitability**: first profitable trade, green days, profitable streaks, weekly P&L targets
- **Risk Management**: setting stop losses and take profits, closing trades at 2R or 3R or more, staying within plan (stop loss set and no loss beyond 1R). Risk/reward badges are based on R-multiples.
- **Discipline**: no revenge trading for consecutive days, discipline score maintenance. No-revenge badges only count days that the background revenge trading analysis has already checked, so a day without analysis is not treated as a clean day.
- **Activity**: trading streaks, early and late market trades (for example, within the first 10 minutes after the 9:30 ET open), weekend activity
- **Diversity**: trading different symbols, sector diversity
- **Community**: completing challenges, peer group rankings

Portfolio Booster uses the starting balance from **Accounts > Account & Cashflow**. High Roller has four tiers; the top one is for a single position of $100,000 or more.

### Challenges (Pro)

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

The Challenges tab lists the challenges running this week and this month, with time remaining, your progress, the XP reward, and how many traders have joined or finished. A history section shows past challenges you joined, marked as completed (with the XP earned) or missed. See [Challenge Details](#challenge-details) below.

### Rankings

The Rankings tab has two sections:

1. **My Rankings**: your position on each active leaderboard, with optional peer group filtering
2. **All Leaderboards**: full ranked tables for each leaderboard category

Without Pro, each leaderboard shows the top 10 entries. Full leaderboards (up to 100 entries) are **(Pro)**.

## Leaderboard Categories

| Leaderboard | Metric | Period |
|-------------|--------|--------|
| All-Time P&L Rankings | Total profit/loss across closed trades | All time |
| Monthly P&L Rankings | Profit/loss for the current month | Monthly (resets) |
| Weekly P&L Rankings | Profit/loss for the current week | Weekly (resets) |
| Best Single Trade | Highest profit from a single trade | All time |
| Worst Single Trade | Largest loss from a single trade | All time |
| Most Consistent Trader | Consistency score (see below) | All time |

Every trader is ranked unless they opt out (see [Privacy and Anonymous Usernames](#privacy-and-anonymous-usernames)). Amounts in other currencies are converted to USD for ranking.

### Consistency Score

The **Most Consistent Trader** leaderboard ranks traders on a score from 0 to 100 that rewards repeatable, positive results:

- You need at least **10 closed trades** to appear.
- A trader whose average P&L per trade is zero or negative scores 0.
- The score combines three parts: expectancy (45%), P&L stability (35%, lower volatility relative to your average trade size scores higher), and win rate (20%).
- The result is scaled by sample size, so the score reaches its full weight at about 50 closed trades.

## Peer Group Filtering (Pro)

!!! tip "Compare with similar traders"
    Click **Filter by Peers** on the Rankings tab to narrow leaderboard results to traders with similar characteristics.

Available filters:

- **Trading Strategy**: filter by strategy type (scalping, day trading, swing, and so on)
- **Average Position Size**: Micro (under $1K per trade), Small ($1K to $10K), Medium ($10K to $50K), Large ($50K to $250K), Extra Large ($250K and up)
- **Average Profit Per Trade**: Small ($0 to $50), Moderate ($50 to $100), Good ($100 to $200), High ($200 to $500), Exceptional ($500 and up)

Your filter choices are remembered between visits.

## Challenge Details

Challenges are time-limited objectives that reward consistent, disciplined habits. A new set is created automatically each period: weekly challenges run Monday through Sunday, and monthly challenges run for the calendar month.

| Challenge | Period | Goal | Reward |
|-----------|--------|------|--------|
| Show Up | Weekly | Trade on 4 different days this week | 60 XP |
| Defined Risk Week | Weekly | Close 10 trades that had a stop loss set | 75 XP |
| Write It Down | Weekly | Add notes to 5 closed trades this week | 60 XP |
| Revenge-Free Week | Weekly | Trade on 3 days this week with no revenge trades detected | 100 XP |
| Trade Journal Month | Monthly | Add notes to 25 closed trades this month | 150 XP |
| Consistency Month | Monthly | Trade on 15 different days this month | 150 XP |

Notes count toward the journaling challenges when they are at least 20 characters long. For **Revenge-Free Week**, days count only after revenge trade detection has checked them, and any detected revenge trade resets progress for that week.

Administrators can also create one-off challenges, which appear alongside the monthly set.

**How challenges work:**

1. Open the **Challenges** tab on the Leaderboard page.
2. Click **Join** on a challenge to start tracking your progress.
3. Progress updates automatically based on your trades during the challenge period.
4. Completing a challenge awards its XP once and may unlock a linked achievement.
5. Challenges that end without completion appear as **Missed** in your history.

## Practice Rewards, Weekly Quests, and Recaps

Beyond achievements and challenges, TradeTally rewards consistent trading and review habits:

- **Practice rewards**: earn rewards for disciplined review workflows and practice habits. Sample trades from onboarding are isolated from rewards so only real activity counts.
- **Weekly quests**: rotating weekly objectives focused on repeatable habits (such as reviewing trades, journaling, and honoring stops).
- **Periodic recaps**: summaries of your recent quest progress, earned rewards, and streaks.

## Celebrations

When you earn an achievement, complete a challenge or weekly quest, receive a practice reward, or level up, a full-screen celebration plays with updated animations (including animated reward candles), particle effects, and a short synthesized chime. Several achievements earned together are shown as one group, and a level-up shows the new level number.

- On iPhone and iPad, the chime is silenced when the ring/silent switch is set to silent. On other devices it follows your system volume and mute settings.
- Browsers only allow sound after you interact with the page, so a celebration that arrives before your first click or tap may play without sound.
- If your operating system has reduced motion enabled, the celebration uses simplified animation.

## Privacy and Anonymous Usernames

All leaderboard entries use **anonymous display names** rather than real usernames. Your anonymous leaderboard name is shown at the top of the page.

Privacy controls are stored per user and are available through the `/api/gamification/privacy` endpoint (there is no toggle for them in the web app). They let you:

- **Show on Leaderboards**: choose whether your data appears in any leaderboard rankings. This is on by default.
- **Participate in Challenges**: choose whether you can join challenges.

!!! warning "Opting out"
    If you turn off leaderboard visibility, your results are excluded from all leaderboard calculations. You will not appear in any rankings and other users cannot see your performance data.

## How XP Is Earned

XP is earned by unlocking achievements and completing challenges. Each achievement and challenge has a set point value that is added to your total when you earn it. No XP is awarded for simply placing trades or making a profit.

When you earn new achievements:

1. XP is added to your total.
2. Your level is recalculated from the new total.
3. If your level increased, a level-up notification is sent.
4. Leaderboard rankings are refreshed to reflect your new score.
5. An achievement notification appears in your notification feed and, if you use the iOS app with push notifications enabled, on your device.
