# Trading Journal

Document your daily market outlook, trading plans, and post-session reflections.

## Overview

The Trading Journal (also called Diary) is where you record your thoughts before, during, and after each trading session. Consistent journaling helps you identify patterns in your decision-making, track whether you followed your plan, and build discipline over time.

Navigate to **Journal** from the main sidebar to access the journal.

![Trading Journal list view with pinned notes](../assets/images/screenshots/journal.png)

## Views

The journal page offers four views, accessible from the toggle bar at the top:

| View | Purpose |
|------|---------|
| **List** | Chronological list of all journal entries with filters |
| **Calendar** | Monthly calendar showing which days have entries |
| **Templates** | Manage reusable entry templates |
| **AI Analysis** (Pro) | AI-powered analysis of your journal entries over a date range |

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

The header also has **Wrap up today** (see [Session Wrap-Up](#session-wrap-up)) and **New Entry**.

## Pinned Notes

The **Pinned Notes** section at the top of the list view holds notes you want to keep in view, such as your trading rules or a checklist. They are separate from dated journal entries.

- Click **Add Note**, enter an optional title and the content, and save
- Use the edit and delete buttons on a note to change or remove it
- Each note shows when it was last updated

## Entry Types

Each journal entry has a type that categorizes its purpose:

- **Diary Entry** -- daily thoughts and reflections. The default entry type.
- **Playbook Setup** -- trade setups and strategies. The main text field is labeled **Setup Description** instead of **Journal Entry**.

You can filter entries by type using the **Type** dropdown in the filter bar (**Diary** or **Playbook**). Playbook Setup entries are journal notes; they are separate from the rule-based [Playbooks](playbooks.md) used to grade trades.

## Creating a Journal Entry

1. Click **New Entry** in the top-right corner.
2. Optionally pick a template under **Use a Template** to pre-fill the form (see [Templates](#templates) below).
3. Fill in the entry fields:

| Field | Description |
|-------|-------------|
| **Entry Date** | The date this entry applies to (defaults to today) |
| **Entry Type** | Diary Entry or Playbook Setup |
| **Title** | A short summary of the day or session. Recommended when you write more than one entry on the same day. |
| **Market Bias** | Your directional outlook: Bullish, Bearish, Neutral, or No bias |
| **Journal Entry** | The main body of the entry, with a formatting toolbar (bold, italic, headings, strikethrough) |
| **Key Levels** | Important price levels you are watching |
| **Watchlist** | Symbols you plan to trade or monitor |
| **Linked Trades** | Trades from the entry date to link to this entry. Click **Add trades** to open the list. |
| **Tags** | Custom labels for organizing entries (for example, "earnings" or "fed-day") |
| **Did you follow your plan?** | Yes, No, or Not applicable |
| **Lessons Learned** | Key takeaways from the session |
| **Attachments** | Chart screenshots and other images. Click **Add images** to open the uploader. |

4. Click **Create Entry** to save it. When editing, the button reads **Update Entry**.

## Multiple Entries Per Day

You can write as many entries as you like for the same date and entry type -- for example, a pre-market plan, a mid-day check-in, and a post-session review. Each entry is saved separately; nothing is appended to or overwritten in an existing entry.

- In the list view, entries from the same day share a tinted card color, and a "N entries this day" label appears when a day has more than one entry.
- Give each entry a distinct title so you can tell them apart at a glance.
- The **Today's Journal Entries** section on the [Dashboard](dashboard.md) shows how many entries you have written today, displays the most recent one, and has a **New Entry** button for adding another.

## Session Wrap-Up

The Session Wrap-Up closes out a trading day in about a minute. Open it with **Wrap up today** on the Journal page or **Wrap up** on the [Dashboard](dashboard.md#wrap-up-todays-session).

![Session Wrap-Up dialog with today's results and tags](../assets/images/screenshots/session-wrap-up.png)

The dialog shows:

- **Session snapshot**: today's net P&L, win/loss record, win rate, best and worst trades, and the number of quick re-entries after a loss. With no closed trades yet, you can still record a market read or mindset note.
- **Followed your plan?**: Yes, Mostly, or No
- **Market read**: Bullish, Neutral, or Bearish
- **Execution & mindset tags**: one-tap tags such as Disciplined, Followed plan, Patient, Good risk mgmt, Revenge trade, Overtrading, FOMO, Hesitation, Plan deviation, Cut winners early, and Quick re-entry after loss
- **One lesson for tomorrow's open**: a short takeaway

Click **Save wrap-up** to create a Diary entry titled "Session Wrap-Up" with a summary of the day, today's symbols in the watchlist, and today's trades linked. If you already have an entry for today, the dialog says **Updating today's journal entry** and the button reads **Update journal**: the summary is refreshed and today's symbols and trades are added without removing what the entry already holds. **Open full journal** goes to the Journal page.

The session date is today's date on your device.

### Tag Suggestions (Pro)

Under **Suggestions from your notes**, click **Suggest tags** to have your AI provider read today's journal text and your lesson and propose mindset tags. Each suggestion quotes the words from your notes it is based on. Click **Add** to apply a suggestion or **Dismiss** to ignore it. If your notes don't support a tag, the dialog says there is insufficient evidence and leaves the choice to you. Timing alone (such as a quick re-entry) is never treated as proof of a mindset. This needs a configured AI provider, and your text is sent to it.

## Editing and Deleting Entries

There is no separate entry page; entries are read in the list and edited in the entry form.

- In the list view, click **Show more** to read a long entry in full, and use the edit (pencil) and delete buttons on its card.
- In the calendar view, click a day with one entry to open it for editing. A day with several entries switches to the list filtered to that date, and an empty day starts a new entry for that date.
- Deleting asks for confirmation and is permanent.

## Image Attachments

You can attach images to any journal entry, such as chart screenshots. Open the **Attachments** section of the entry form and click **Add images**.

- Choose files, drag and drop, or paste from the clipboard. JPEG, PNG, and WebP are accepted, up to 50MB each and 10 per upload.
- On a new entry, images are uploaded when you save it.
- Images are compressed to WebP to save storage, are stored privately, and are only accessible to the entry owner.
- In the list view, click an attachment thumbnail to preview it.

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
4. Optionally check **Set as default template for new entries**.
5. Save the template.

### Using a Template

There are two ways to start an entry from a template:

- **From the Templates view** -- click the **Apply Template** button on any template. A new entry opens with the template already applied.
- **From the entry form** -- when creating a new journal entry, a **Use a Template** section appears at the top of the form. Click any template to pre-fill the form fields.

The applied template's name is shown next to the template section, and the template's entry type is selected automatically. You can modify any field before saving.

### Managing Templates

- **Edit** -- Update any template from the Templates view.
- **Duplicate** -- Create a copy of an existing template.
- **Default** -- The default template, marked with a **Default** badge, loads automatically when you create a new entry of that type. Only one default per entry type.
- **Delete** -- Remove a template permanently.

Each template shows how many times it has been used, helping you identify your most-used formats.

## AI Analysis (Pro)

The AI Analysis view uses your configured AI provider (Google Gemini, Anthropic Claude, OpenAI, Ollama, or another supported provider) to analyze journal entries over a date range and provide actionable feedback.

### Running an Analysis

1. Switch to the **AI Analysis** view from the toggle bar and click **Analyze Journal**.
2. Choose a quick-select period (**Last 7 days**, **Last 2 weeks**, **This week**, **This Month**, or **Last Month**) or enter a custom **Start Date** and **End Date**.
3. Click **Start Analysis**.
4. The AI reviews all entries in the range and generates a report. Click **Save Analysis** to keep it, **Share** to share it, or **New Analysis** to start over. The report covers:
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

## Best Practices

1. **Write daily.** Even on days you do not trade, documenting your market analysis builds the habit and creates a reference library.
2. **Be specific.** Instead of "market was choppy", note specific levels, catalysts, and how price reacted at key zones.
3. **Record your plan before trading.** Use the pre-market fields (market bias, key levels, watchlist) to commit to a plan before the session begins.
4. **Review honestly.** The "Did you follow your plan?" and "Lessons Learned" fields are most valuable when you are candid about mistakes. **Wrap up today** makes this a one-minute habit.
5. **Use tags consistently.** Tags like "overtraded", "revenge-trade", "a-plus-setup", or "earnings" make it easy to search for patterns later.
6. **Use templates.** Create templates for your common entry types so you spend less time formatting and more time reflecting.
7. **Run AI analysis regularly.** A weekly or monthly AI review can surface patterns you might not notice day-to-day.
