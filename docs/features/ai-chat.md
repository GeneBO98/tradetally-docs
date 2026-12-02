# AI Chat

Ask questions about your trading in plain language and get answers built from your own trades, open positions, and journal.

## Overview

Open **AI Chat** (Pro) from the sidebar. Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

Each message is answered with your current data. TradeTally rebuilds the context for every message, so a conversation you come back to days later uses your latest trades, positions, and journal entries, not the data from when the chat started.

![AI Chat answering a question about recent trades](../assets/images/screenshots/ai-chat.png)

!!! note "AI provider required"
    AI Chat sends your question and the relevant trading data to an AI provider. On a self-hosted instance, an admin sets a default provider in **Settings** > **AI & Integrations** > **Admin AI Provider Settings**, and each user can set their own in **AI Provider Settings** on the same tab. See [Settings](settings.md) and [Administration](../deployment/admin.md).

## What You Can Ask

AI Chat answers questions about trading, investing, the markets, and your journal. Good starting points:

- How your open positions look right now, including current quotes and unrealized P&L
- Your performance over a period, and your biggest weaknesses
- Which symbols, strategies, and setups make or lose you the most money
- What your journal entries say about your discipline
- A stock you hold or trade: mention a ticker like `NOW` or `$NOW` to pull in your history on it, plus the latest quote, earnings, and news when market data is available

A new chat shows four suggested questions you can click to get started.

Questions unrelated to trading (recipes, travel, general coding, and so on) are declined with the message "Questions must be related to trading, investing, the markets, or your trading journal." A declined message is not stored and uses no credits.

!!! warning
    AI responses are not financial advice.

## Asking About a Set of Trades

When your question describes a group of trades, AI Chat turns it into a trade filter and runs it against your full history, so it can answer about trades well outside your recent activity. It recognizes:

| Filter | Examples |
|--------|----------|
| **Date range** | "today", "yesterday", "last week", "this month", "last month", "this quarter", "Q3", "YTD", "last year", "last 30 days", "in September", "since March", "in 2025" |
| **Symbol** | "my AAPL trades", "$TSLA" |
| **Outcome** | "losing trades", "winners", "breakeven trades" |
| **Side** | "shorts", "long trades", "went long" |
| **Instrument** | "options", "futures", "forex", "crypto", "stocks" |
| **Status** | "open positions", "closed trades" |
| **Strategy, setup, tag** | Any strategy, setup, or tag you already use, matched by name. Tags can also be written as `#tagname`. |
| **Quality grade** | "grade A trades", "B-grade setups" |
| **Weekday** | "on Mondays", "Friday trades" |

Ranking questions such as "top 5 winners in September" or "my 3 biggest losers last month" list trades by P&L instead of by date. Up to 20 trades can be listed.

Under each answer, a line such as **Looked at 14 trades: losers, last month** shows how your question was interpreted and how many trades matched. If the count looks wrong, rephrase the question with more specific terms.

### Follow-Up Questions

Follow-ups keep the filter from your earlier question. After asking "show me my losing AAPL trades last month", you can ask "which of those were shorts?" or "and the winners?" and the answer stays on the same set of trades, narrowed or adjusted by the new question. Asking an unrelated question starts a fresh filter.

## Conversations and History

The left panel lists your conversations.

- **New chat** starts an empty conversation.
- Click a conversation to reopen it. A conversation older than a day shows "Started *date*. New messages use your current data."
- The filter above the list switches between **All**, **Chats**, **Trades** (AI analyses started from a trade's detail page), and **Performance** (performance analyses from Analytics).
- Hover a conversation and click the trash icon to delete it and all of its messages. Deleting does not refund credits.

A chat conversation holds up to 50 messages. When it reaches the limit, start a new chat to keep going. Trade and performance analyses allow up to 20 follow-up questions.

Press **Enter** to send and **Shift+Enter** for a new line. Messages can be up to 4,000 characters.

## Account Context

AI Chat follows the global account filter in the navigation bar. The line under the message box shows the scope, for example **Context: All accounts** or the name of the selected account. When an account is selected, figures in the answer cover only that account. Change the filter before sending to switch scope.

## What the AI Knows About You

Every AI Chat message, along with other AI features (analyses, recommendations, dashboard insights, and the [Edge Report](edge-report.md) narrative), includes a profile of you as a trader. It combines:

- Your Trading Profile (strategies, styles, risk tolerance, experience, markets, goals)
- Patterns your trades reveal, and behavioral tendencies
- Your latest Edge Report, playbook rules and adherence, risk limits, watchlists, and holdings
- What you wrote about yourself and your saved memory notes

### About My Trading and Memory Notes

Go to **Profile** > **Trading Profile** and find **What the AI should know about you**:

| Field | Description |
|-------|-------------|
| **About my trading** | Up to 2,000 characters in your own words: what you trade, your rules, and what you are working on |
| **Things the AI should remember** | Up to 20 short notes of up to 300 characters each, such as "I overtrade after green days" |

Click **Add** to add a note, then **Update Trading Profile** to save.

### Saving a Note From a Chat

When a message asks the AI to remember something (for example "remember that I don't trade the first 15 minutes" or "from now on, keep in mind..."), a **Remember this for future conversations?** prompt appears above the message box with the proposed note. Click **Save** to add it to your memory notes, or **Dismiss** to skip it. Nothing is stored unless you click Save.

This prompt needs either your own AI provider (set in Settings) or the admin's **Follow-up Question Checker** model to be enabled. On a server that uses only the admin's default provider with no checker model, add notes in your profile instead.

## AI Credits

On tradetally.io, AI Chat uses AI credits. The badge in the page header shows your remaining credits, and the **Send** button shows what the next message costs. Credits reset at the start of each month. If you connect your own AI provider in Settings, messages do not use credits and the badge reads **Your AI**.

Self-hosted instances have unlimited credits, and the badge reads **Unlimited**.

## Troubleshooting

### "No AI provider configured"

No provider is set for your account or as the server default. Configure one in **Settings** > **AI & Integrations**.

### The answer looked at the wrong trades

Check the **Looked at** line under the answer. Name the strategy, setup, or tag exactly as you use it in TradeTally, give an explicit date range, or start a new chat if an earlier filter is being carried over.

### The answer only covers one account

The global account filter is set to a single account. Switch it to all accounts and ask again.

## Next Steps

- [Edge Report](edge-report.md) - Weekly summary of your edge and your biggest leak
- [Analytics](analytics.md) - Performance metrics and charts
- [Trading Journal](journal.md) - Journal entries the AI reads
