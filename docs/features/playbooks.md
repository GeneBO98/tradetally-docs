# Playbooks

Define structured trading setups with checklists and hard rules, then score trades against them to measure plan adherence.

## Overview

Playbooks are formalized descriptions of your trading strategies. In the app each one is called a **profile**. A profile defines the conditions a trade should meet (side, timeframe, risk parameters) and either a checklist or a set of 0-5 grading criteria. After a trade, you review it against the profile to get an adherence score that measures how well you followed your plan.

Navigate to **Strategy** > **Playbooks & Grading** **(Pro)** in the sidebar. The page is titled **Playbooks & Grading Profiles**.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

![Playbooks & Grading Profiles page with saved profiles and adherence analytics](../assets/images/screenshots/playbooks.png)

## Why Use Playbooks

- **Consistency** -- Codify what a valid trade looks like for each strategy so you stop guessing.
- **Accountability** -- Score every trade against objective criteria rather than relying on memory.
- **Performance insight** -- Compare win rates, profit factors, and average R across playbooks to see which strategies actually work best.
- **Discipline feedback** -- Track "followed plan" vs "broke plan" rates over time to measure improvement.

## Creating a Profile

1. Go to **Strategy** > **Playbooks & Grading** and click **New Profile**.
2. Fill in the profile in the **Create Profile** panel:

### Core Fields

| Field | Description |
|-------|-------------|
| **Name** | A unique name for this setup (for example, "Opening Range Breakout" or "VWAP Reversal") |
| **Description** | Optional explanation of when and how you use this strategy |
| **Review Type** | **Checklist** or **0-5 Grading** (see below) |
| **Market** | The market context (for example, "Small caps" or "SPY options") |
| **Side** | Both, Long, or Short |
| **Timeframe** | Any, Scalper, Day Trading, Swing, or Position |

### Review Type

| Review Type | How you review a trade |
|-------------|------------------------|
| **Checklist** | Pass/fail items weighted into adherence. You tick the items the trade satisfied. |
| **0-5 Grading** | Self-score each criterion from 0 to 5, then hard-rule penalties are applied. The result also gets a letter grade. |

Checklist profiles are used for the playbook review on a trade. 0-5 Grading profiles are used for manual grading. See [Reviewing a Trade](#reviewing-a-trade).

### Hard Rules

Hard rules are pass/fail conditions that reduce the adherence score when a trade breaks them:

| Rule | What it checks |
|------|----------------|
| **Require stop loss for a passing review** | The trade has a stop loss set |
| **Minimum Target R** | The planned reward-to-risk (from the stop loss and take profit targets) meets this threshold, for example 2.0R |
| **Required Strategy** | The trade's strategy matches this value (not case-sensitive) |
| **Required Setup** | The trade's setup matches this value (not case-sensitive) |
| **Required Tags** | The trade has all of these tags |

When **Side** is Long or Short, or a **Timeframe** is chosen, those are checked as hard rules too. Each broken rule subtracts **12 points** from the score.

You can pick an existing strategy, setup, or tag from the lists or add a new one.

### Auto-Suggest

Turn on **Auto-suggest for matching trades** to have the profile suggested on unreviewed trades that match its strategy, setup, side, timeframe, or tag rules. The profile needs at least one of those rules. When several profiles match, the most specific one is suggested. A suggested profile is preselected on the trade with the note **Suggested from trade rules**.

### Checklist Items or Grading Criteria

Each item represents a condition or step you should verify before or during a trade.

1. Click **Add item** (or **Add criterion** for 0-5 Grading).
2. For each item, provide:
    - **Label** (or **Criterion**) -- what the item checks, for example "Volume above average at entry"
    - **Weight** -- how much this item contributes to the score (default 1; increase it for more important items)
    - **Required** -- marks the item as mandatory
3. Click **Create Profile**. When editing an existing profile the button reads **Save Profile**.

!!! tip
    Start with 5-8 checklist items. Too many items make reviews tedious; too few fail to capture the nuances of your strategy.

## Reviewing a Trade

Reviews happen in the **Playbook & Manual Grading** section of a trade's detail page (see [Trades](trades.md)). It has two parts.

### Playbook Assessment

1. Open a trade from the **Trades** list.
2. In **Playbook & Manual Grading**, select a checklist profile under **Playbook**.
3. Check each item the trade satisfied.
4. Answer **Followed plan?** (Yes or No).
5. Optionally add **Review notes**.
6. Click **Save Playbook Review**.

TradeTally calculates the scores and shows **Hard Rule Results**: each rule with its expected and actual value and, when it failed, the reason.

### Manual Grading Profile

Use a 0-5 Grading profile when you want a setup score that does not depend on market-data coverage:

1. Select a profile under **Grading Profile**.
2. Score each criterion from 0 to 5.
3. Optionally add **Grading notes**.
4. Click **Save Manual Grade**.

The review shows the adherence score and its letter grade.

## Adherence Scoring

The adherence score is a 0-100 scale that combines checklist completion with hard rule evaluation.

### How It Works

1. **Checklist Score** -- a weighted percentage of the items:

    ```
    Checklist profiles:  (Sum of checked item weights / Total weight) x 100
    0-5 Grading:         (Sum of (score / 5) x weight / Total weight) x 100
    ```

2. **Rule Evaluation** -- Each hard rule is evaluated against the trade data:
    - Stop loss present (if required)
    - Minimum target R met (if specified)
    - Side matches playbook
    - Timeframe matches playbook
    - Strategy matches (if specified)
    - Setup matches (if specified)
    - Required tags present (if specified)

3. **Penalty Application** -- Each failed rule subtracts 12 points from the checklist score.

4. **Final Score**:

    ```
    Adherence Score = max(0, Checklist Score - Total Penalties)
    ```

    The score is clamped between 0 and 100.

5. **Letter Grade** (0-5 Grading profiles only):

    | Score | Grade |
    |-------|-------|
    | 90-100 | A |
    | 80-89 | B |
    | 70-79 | C |
    | 60-69 | D |
    | Below 60 | F |

### Example

A playbook has 4 checklist items (weight 1 each) and requires a stop loss:

- Trader checks 3 of 4 items: Checklist Score = 75
- Trade has no stop loss: -12 penalty
- **Adherence Score = 75 - 12 = 63**

### Violation Summary

When rules are violated, TradeTally generates a plain-language violation summary. For example:

- "Trade is missing a stop loss."
- "Trade does not meet the minimum planned target R."
- "Trade side does not match the long playbook."

These messages appear in **Hard Rule Results** so you can see exactly what went wrong.

## Timeframe Classification

When a playbook specifies a timeframe, TradeTally automatically classifies the trade's hold time:

| Classification | Hold Duration |
|----------------|---------------|
| Scalper | Less than 15 minutes |
| Day Trading | 15 minutes to 24 hours |
| Swing | 1 to 7 days |
| Position | More than 7 days |

If the trade's timeframe does not match the playbook's expected timeframe, a penalty is applied.

## Adherence Analytics

The **Adherence Analytics** section aggregates data across all your reviews. It follows the global account filter. **Review trades** shows how many unreviewed trades are waiting and opens the Trades list pre-filtered to unreviewed trades (`/trades?playbook_review=unreviewed`). Saving a playbook review updates filtered analytics summaries immediately.

### Overview Cards

Four summary cards at the top show:

- **Active profiles** -- how many profiles are currently active
- **Reviewed trades** -- total number of trades with playbook reviews
- **Avg adherence** -- the overall average adherence score across all reviews
- **Followed vs broken** -- count of trades where you followed the plan vs broke it

### Per-Playbook Table

A breakdown table shows performance metrics for each playbook:

| Column | Description |
|--------|-------------|
| Profile | The profile name |
| Reviewed | Number of trades reviewed against this profile |
| Win Rate | Percentage of reviewed trades that were profitable |
| Profit Factor | Ratio of gross profits to gross losses |
| Avg R | Average R-value of reviewed trades |
| Adherence | Average adherence score for this profile |

This table answers the question: "Which of my strategies performs best, and am I following them properly?"

### Recent Reviews

**Recent Reviews** lists the 20 most recent trade reviews, showing the symbol, date, adherence score, and **Followed plan** or **Broke plan**. Click a symbol to open the trade.

## Managing Profiles

All profiles, active and archived, are listed under **Saved Profiles**. Each card shows the side, timeframe, number of items, review type, **Auto-suggest** and **Stop required** badges when those options are on, the review count, and the average adherence.

### Editing

Click a profile in **Saved Profiles** to load it into the **Edit Profile** panel. Change any field or item, then click **Save Profile**. Existing reviews are not recalculated. Click **Clear** to empty the form.

### Archiving

Open a profile and click **Archive**, then confirm. Archived profiles:

- Show an **Archived** badge in **Saved Profiles**
- Appear as "(Archived)" and cannot be selected for new reviews on a trade
- Keep all their historical reviews and analytics data

Active profiles show an **Active** badge.

## Best Practices

1. **Create one profile per strategy.** If you trade opening range breakouts and VWAP reversals, create a separate profile for each.
2. **Be specific with checklist items.** "Good entry" is vague. "Entry within 0.5% of VWAP after a confirmed bounce" is actionable.
3. **Use weights to prioritize.** Give higher weights to the items that most impact trade outcome (e.g., position sizing, stop placement).
4. **Review every trade.** The analytics are only meaningful when you consistently review trades. Skipping reviews creates blind spots.
5. **Compare followed vs broken.** If trades where you "broke plan" still win at a decent rate, your playbook rules may need adjustment.
6. **Monitor adherence trends.** A declining average adherence score is an early warning sign of loosening discipline.
7. **Iterate on profiles.** As your strategy evolves, update checklist items and rules. Archive profiles that no longer reflect how you trade.
8. **Use minimum target R.** Setting a minimum reward-to-risk requirement prevents you from taking trades with unfavorable setups.
9. **Test the cost of broken rules.** The [What-If Discipline Simulator](behavioral-analytics.md#what-if-discipline-simulator-pro) can remove broken-playbook trades from your history to show what they cost.
