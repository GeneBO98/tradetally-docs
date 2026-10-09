# Trading Journal

Document your daily market outlook, trading plans, and post-session reflections.

## Overview

The Trading Journal (also called Diary) is where you record your thoughts before, during, and after each trading session. Consistent journaling helps you identify patterns in your decision-making, track whether you followed your plan, and build discipline over time.

Navigate to **Journal** from the main sidebar to access the journal.

## Views

The journal page offers four views, accessible from the toggle bar at the top:

| View | Purpose |
|------|---------|
| **List** | Chronological list of all journal entries with filters |
| **Calendar** | Monthly calendar showing which days have entries |
| **Templates** | Manage reusable entry templates |
| **AI Analysis** | AI-powered analysis of your journal entries over a date range |

## Entry Types

Each journal entry has a type that categorizes its purpose:

- **Diary** -- General daily reflection and market notes. The default entry type.
- **Playbook** -- Structured plan entries tied to a specific trading strategy.

You can filter entries by type using the **Type** dropdown in the filter bar.

## Creating a Journal Entry

1. Click the **New Entry** button in the top-right corner.
2. Optionally select a template to pre-fill the form (see [Templates](#templates) below).
3. Fill in the entry fields:

| Field | Description |
|-------|-------------|
| **Entry Date** | The date this entry applies to (defaults to today) |
| **Entry Type** | Diary or Playbook |
| **Title** | A short summary of the day or session. Recommended when you write more than one entry on the same day. |
| **Market Bias** | Your directional outlook: Bullish, Bearish, or Neutral |
| **Content** | The main body of your journal entry (free-form text) |
| **Key Levels** | Important price levels you are watching |
| **Watchlist** | Symbols you plan to trade or monitor |
| **Tags** | Custom labels for organizing entries (e.g., "earnings", "fed-day") |
| **Followed Plan** | Whether you stuck to your trading plan (Yes/No) |
| **Lessons Learned** | Key takeaways from the session |

4. Click **Save** to create the entry.

## Multiple Entries Per Day

You can write as many entries as you like for the same date and entry type -- for example, a pre-market plan, a mid-day check-in, and a post-session review. Each entry is saved separately; nothing is appended to or overwritten in an existing entry.

- In the list view, entries from the same day share a tinted card color, and a "N entries this day" label appears when a day has more than one entry.
- Give each entry a distinct title so you can tell them apart at a glance.
- The **Today's Journal Entries** section on the [Dashboard](dashboard.md) shows how many entries you have written today, displays the most recent one, and has a **New Entry** button for adding another.

## Editing and Deleting Entries

- To edit an entry, click on it from the list or calendar view to open the detail page, then click **Edit**.
- To delete an entry, open it and click **Delete**. This action is permanent.

## Image Attachments

You can upload images to any journal entry (e.g., chart screenshots, market analysis). Images are automatically compressed to WebP format to save storage space.

- Upload images from the entry detail page.
- Each image is stored privately and only accessible to the entry owner.
- Delete individual images from the attachment list.

## Filtering and Search

The filter bar at the top of the list view provides several ways to narrow down entries:

| Filter | Options |
|--------|---------|
| **Type** | All Types, Diary, Playbook |
| **Market Bias** | All Bias, Bullish, Bearish, Neutral |
| **Period** | Custom Range, This Month, or Last Month. Month presets fill in the start and end dates using your local calendar and are remembered in this browser. |
| **Start Date** | Show entries on or after this date (switches the period to Custom Range) |
| **End Date** | Show entries on or before this date (switches the period to Custom Range) |
| **Search** | Free-text search across titles, content, key levels, and lessons learned |

### Tag Search

Type `#` followed by a tag name in the search box to search by tag. As you type, matching tags from your existing entries will appear as suggestions.

## Templates

Templates let you save pre-filled journal structures so you can start each entry from a consistent format.

### Creating a Template

1. Switch to the **Templates** view from the toggle bar.
2. Click **New Template**.
3. Fill in the template fields:
    - **Name** -- a descriptive name (e.g., "Pre-Market Plan", "Post-Session Review")
    - **Description** -- optional summary of when to use this template
    - **Entry Type** -- Diary or Playbook
    - All other journal fields (title, content, market bias, key levels, watchlist, tags, etc.)
4. Optionally mark the template as **Default** for its entry type.
5. Click **Save**.

### Using a Template

There are two ways to start an entry from a template:

- **From the Templates view** -- click **Apply Template** on any template. A new entry opens with the template already applied.
- **From the entry form** -- when creating a new journal entry, a "Use a Template" section appears at the top of the form. Click any template to pre-fill the form fields.

The applied template's name is shown next to the template section, and the template's entry type is selected automatically. You can modify any field before saving.

### Managing Templates

- **Edit** -- Update any template from the Templates view.
- **Duplicate** -- Create a copy of an existing template with a new name.
- **Set as Default** -- The default template auto-loads when creating a new entry of that type. Only one default per entry type.
- **Delete** -- Remove a template permanently.

Templates track a **use count** that increments each time you apply them, helping you identify your most-used formats.

## AI Analysis

The AI Analysis view uses your configured AI provider (Google Gemini, Anthropic Claude, OpenAI, Ollama, or another supported provider) to analyze journal entries over a date range and provide actionable feedback.

### Running an Analysis

1. Switch to the **AI Analysis** view from the toggle bar and click **Analyze Journal**.
2. Choose a quick-select period (**Last 7 days**, **Last 2 weeks**, **This week**, **This Month**, or **Last Month**) or enter a custom **Start Date** and **End Date**.
3. Click **Start Analysis**.
4. The AI reviews all entries in the range and generates a report covering:
    - **Summary** of the trading period
    - **Strengths** identified in your journaling
    - **Areas for improvement**
    - **Key insights** about trading psychology and discipline
    - **Actionable recommendations** (3-5 specific steps)
    - **Risk management assessment**
    - **Emotional discipline** evaluation

!!! info
    AI Analysis requires a configured AI provider. If you see an error about "AI provider not configured", check your AI settings in **Settings** > **AI & Integrations**.

### Long-Running Analyses

Analyses of long periods or with slower models can take several minutes. Keep the page open while the analysis finishes. If the connection to the server drops before the result arrives (for example, a proxy or gateway timeout), TradeTally keeps the analysis running on the server and automatically retrieves the saved result, waiting up to 10 minutes. If it still has not finished, try a shorter date range or a faster AI model.

!!! note "Self-Hosted: Output Length"
    By default, journal analysis uses the selected provider and model's own maximum output length, so long reports are not cut off. Administrators can cap it by setting `JOURNAL_AI_MAX_TOKENS` to a positive token count in the backend `.env`. Leave it blank or `0` to use the provider limit.

!!! note
    The analysis is only as good as the detail in your entries. More thorough journal entries produce more useful AI feedback.

## Statistics

TradeTally tracks journal statistics including:

- **Total entries** by type
- **Market bias distribution** (bullish, bearish, neutral days)
- **Plan adherence rate** (percentage of entries where you followed your plan)

These statistics help you understand your journaling consistency and identify trends in your market outlook.

## Best Practices

1. **Write daily.** Even on days you do not trade, documenting your market analysis builds the habit and creates a reference library.
2. **Be specific.** Instead of "market was choppy", note specific levels, catalysts, and how price reacted at key zones.
3. **Record your plan before trading.** Use the pre-market fields (market bias, key levels, watchlist) to commit to a plan before the session begins.
4. **Review honestly.** The "Followed Plan" and "Lessons Learned" fields are most valuable when you are candid about mistakes.
5. **Use tags consistently.** Tags like "overtraded", "revenge-trade", "a-plus-setup", or "earnings" make it easy to search for patterns later.
6. **Use templates.** Create templates for your common entry types so you spend less time formatting and more time reflecting.
7. **Run AI analysis regularly.** A weekly or monthly AI review can surface patterns you might not notice day-to-day.
