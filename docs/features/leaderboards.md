# Leaderboards and Gamification

Track achievements, compete with peers, and level up your trading skills through TradeTally's gamification system.

## Overview

The **Leaderboard** page brings a gamification layer to your trading journey. Earn experience points (XP) by unlocking achievements, climb leaderboard rankings across multiple categories, and join community challenges -- all designed to encourage disciplined trading habits rather than reckless risk-taking.

!!! info "Background Processing"
    Gamification is enabled by default. A background scheduler refreshes leaderboards, creates the rotating weekly and monthly challenges, and updates challenge progress. Setting `ENABLE_GAMIFICATION=false` (or `DISABLE_BACKGROUND_JOBS=true`) in your `.env` file stops that scheduler.

## XP and Leveling

Every achievement you unlock awards XP, which accumulates to determine your level. Your current level, total points, and progress toward the next level are displayed in the page header alongside a radial progress indicator.

**Level progression formula:**

| Level | XP Required to Reach | Cumulative XP |
|-------|---------------------|---------------|
| 1     | 0                   | 0             |
| 2     | 100                 | 100           |
| 3     | 150                 | 250           |
| 4     | 200                 | 450           |
| 5     | 250                 | 700           |
| 6     | 300                 | 1,000         |

Each subsequent level requires 50 more XP than the previous increment. The system scales indefinitely, so there is no level cap. Challenge rewards count toward the same XP total as achievements.

## Page Tabs

The Leaderboard page is organized into four tabs: **Overview**, **Achievements**, **Challenges**, and **Rankings**. The last tab you viewed is remembered.

### Overview

The Overview tab provides a quick snapshot of your gamification progress:

- **Achievements** -- Total number of achievements earned
- **Rank** -- Your current overall leaderboard position
- **Current Streak** -- Consecutive days with trading activity
- **Progress** -- XP bar showing progress toward the next level

Below the stats cards, the **Recent Achievements** section lists your most recently unlocked achievements with their XP values. Use the "Check for new achievements" button to trigger an immediate check against your latest trading data.

### Achievements

A grid of all available achievements, each displayed as a card showing:

- Achievement name and description
- XP reward value
- Earned or Locked status
- Date earned (if unlocked)

Earned achievements appear with a highlighted border and "Earned" badge. Locked achievements are dimmed with a lock indicator.

**Achievement categories include:**

- **Trading Milestones** -- First trade, trade count thresholds (10, 50, 100, 500 trades)
- **Profitability** -- First profitable trade, green days, profitable streaks, weekly P&L targets
- **Risk Management** -- Setting stop losses and take profits, closing trades for 2R or 3R or more, staying within plan (stop loss set and no loss beyond 1R)
- **Discipline** -- No revenge trading for consecutive days, discipline score maintenance. No-revenge badges only count days that the background revenge trading analysis has already checked, so missing analysis is not treated as a clean day.
- **Activity** -- Trading streaks, early/late market trades (for example, within the first 10 minutes after the 9:30 ET open), weekend activity
- **Diversity** -- Trading different symbols, sector diversity
- **Community** -- Completing challenges, peer group rankings

Achievement criteria were corrected in October 2026 so that each badge matches its description. For example, risk/reward badges are based on R-multiples, Portfolio Booster uses the starting balance from Account & Cashflow, and the Pattern Spotter badge was retired. High Roller now awards less XP and adds a $100k tier; users who already earned it keep the XP they were awarded. Stored levels were also recalculated to follow the XP curve above.

### Challenges

The Challenges tab lists the challenges running this week and this month, with time remaining, your progress, the XP reward, and how many traders have joined or finished. A history section shows past challenges you joined, marked as completed (with the XP earned) or missed. See [Challenge Details](#challenge-details) below.

### Rankings

The Rankings tab displays two sections:

1. **My Rankings** -- Your personal position across all active leaderboards, with optional peer group filtering
2. **All Leaderboards** -- Full ranked tables for each leaderboard category

## Leaderboard Categories

| Category | Metric | Period |
|----------|--------|--------|
| All-Time P&L | Total cumulative profit/loss | All time |
| Monthly P&L | Profit/loss for the current month | Monthly (resets) |
| Weekly P&L | Profit/loss for the current week | Weekly (resets) |
| Best Trade | Highest single-trade profit | All time |
| Consistency | Score based on profitable day percentage and P&L stability | Configurable |

The **Consistency Score** rewards traders who maintain steady, reliable results. It factors in the percentage of profitable trading days and penalizes high P&L standard deviation, favoring consistent performers over those with volatile swings.

## Peer Group Filtering

!!! tip "Compare with Similar Traders"
    Use the "Filter by Peers" button on the Rankings tab to narrow leaderboard results to traders with similar characteristics.

Available filters:

- **Trading Strategy** -- Filter by strategy type (scalping, day trading, swing, etc.)
- **Average Position Size** -- Micro (under $1K), Small ($1K-$10K), Medium ($10K-$50K), Large ($50K+)
- **Average Profit Per Trade** -- Group by typical trade profit ranges

Filters persist across sessions via local storage.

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

1. Open the **Challenges** tab on the Leaderboard page
2. Click **Join** on a challenge to begin tracking your progress
3. Progress updates automatically based on your trades during the challenge period
4. Completing a challenge awards its XP once and may unlock a linked achievement
5. Challenges that end without completion appear as **Missed** in your history

!!! note "Pro Feature"
    **Revenge-Free Week** depends on behavioral analytics and is marked as a Pro feature for Free tier users. All other challenges can be joined on any tier.

## Celebrations

When you earn an achievement, complete a challenge, or level up, a full-screen celebration plays with an animated badge, particle effects, and a short synthesized chime. Several achievements earned together are shown as one group, and a level-up shows the new level number.

- On iPhone and iPad, the chime is silenced when the ring/silent switch is set to silent. On other devices it follows your system volume and mute settings.
- Browsers only allow sound after you interact with the page, so a celebration that arrives before your first click or tap may play without sound.
- If your operating system has reduced motion enabled, the celebration uses simplified animation.

## Privacy and Anonymous Usernames

All leaderboard entries use **anonymous display names** rather than real usernames to protect trader privacy. Your anonymous leaderboard name is shown at the top of the page.

Privacy controls are stored per user and are available through the `/api/gamification/privacy` endpoint (there is currently no toggle for them in the web app). They allow users to:

- **Show on Leaderboards** -- Toggle whether your data appears in any leaderboard rankings
- **Participate in Challenges** -- Toggle whether you can join challenges

!!! warning "Opting Out"
    If you disable leaderboard visibility, your scores are excluded from all leaderboard calculations. You will not appear in any rankings and other users cannot see your performance data.

## Free vs. Pro Tier

| Feature | Free | Pro |
|---------|------|-----|
| Achievements | Full access | Full access |
| Leaderboard visibility | Top 10 entries only | Full leaderboard (up to 100) |
| Challenges | All except Revenge-Free Week | Full access |
| Peer group filtering | Available | Available |
| XP and leveling | Full access | Full access |

!!! info "Self-Hosted Instances"
    On self-hosted instances without billing enabled, all users have full access to all gamification features with no tier restrictions.

## How XP Is Earned

XP is earned by unlocking achievements and completing challenges. Each achievement and challenge has a defined point value that is added to your total XP when you earn it. There is no XP awarded for simply placing trades or generating profit -- the system rewards disciplined behavior patterns.

When new achievements are earned:

1. XP is added to your `user_gamification_stats` record
2. Your level is recalculated based on the updated XP total
3. If your level increased, a level-up notification is sent
4. Leaderboard rankings are refreshed to reflect your new score
5. An achievement notification appears in your notification feed and, if you use the iOS app with push notifications enabled, on your device
