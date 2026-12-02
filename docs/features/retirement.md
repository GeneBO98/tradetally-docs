# Retirement Planner

Project whether your investments, future contributions, and other income can fund the retirement you want, and check whether the plan fits your real cash flow.

Navigate to **Investing** > **Retirement Planner** (Pro) in the sidebar, or go to `/analysis/retirement`.

Features marked Pro need a Pro plan on tradetally.io. Self-hosted instances include every feature.

![Retirement Planner with the plan form on the left and the plan status on the right](../assets/images/screenshots/retirement.png)

## How the Page Works

The page has two columns:

- **Left:** a six-step form, from your ages down to your assumptions, with a **Save plan** button pinned at the bottom
- **Right:** the plan status, a **Projection paths** chart, and a **Compare scenarios** table

The first time you open the planner it is filled with starting assumptions (age 35, retiring at 65, $500 a month, 7% return, 3% inflation, 4% withdrawal rate). A banner reminds you that these are not your plan yet. Work down the form and click **Save plan** when the status reflects your situation.

### Automatic Recalculation

You don't need to press a calculate button. The projection recalculates a moment after you stop typing (about 0.7 seconds). The status line above **Save plan** tells you where things stand:

| Status | Meaning |
|---|---|
| **Projection matches your inputs.** | The results on the right reflect the form |
| **Inputs changed. The projection updates in a moment.** | A recalculation is about to run |
| **Updating the projection...** | A recalculation is running |
| **Fix the highlighted inputs to update the projection.** | An input is invalid, so nothing recalculates until you fix it |

Recalculating does not save. Your edits are kept only after you click **Save plan** (the button reads **Plan saved** when there is nothing new to save). A saved plan is recalculated against your latest portfolio each time you return.

To start over, click **Reset saved plan** at the top of the page and confirm with **Reset plan**. This deletes your saved assumptions only. Your portfolios and investment data are not affected.

## Accounts Included in the Projection

If you have investment accounts, the **Accounts included in the projection** bar appears above the form. Click **Manage** to tick which accounts count toward the tracked portfolio, or **Include all** to select every account. At least one account must stay included. Accounts come from investment lots and eligible open long positions; an account that exists in Settings but holds none of those records is not listed.

This choice is not saved with the plan.

If you pick a single account in the global account filter in the navigation bar, the planner shows an **Account-only preview** for that account. Your saved assumptions stay account-independent. Choose **All Accounts** in the filter for the full household projection and to customize the account list.

## The Six Steps

### 1. When

Enter your **Current age** and **Retirement age**. The planner shows how many years the portfolio has to grow.

### 2. What you have

This step builds your **Starting balance** from up to three sources:

- **Tracked in TradeTally:** the current value of your holdings in the included accounts (see [Investments](investments.md)). If some quotes are still loading, click **Refresh now**.
- **Linked bank accounts:** savings, CD, and other non-checking bank accounts you have linked through Plaid. Tick the ones that hold retirement money and their balances are added to your starting balance. Each tick is remembered for that bank account.
- **Other retirement savings:** anything not tracked or linked, such as a 401(k) or IRA held elsewhere.

If you have linked debts (see [Plaid liabilities](#plaid-liabilities-optional)), a **Debts** summary shows the total balance, monthly minimum payments, and up to four accounts with their type, APR, and an overdue flag. Debt payments count against what you can save.

### 3. What you add

- **Monthly contribution:** how much you add each month
- **Yearly contribution increase:** a percentage to raise the contribution each year, for example to match expected raises

When you have a linked bank account, the [affordability check](#affordability-check) appears in this step.

### 4. What you want

Enter your **Desired yearly retirement spending** in today's dollars. The plan adjusts it for inflation.

Under **Advanced goal options**:

- **Current yearly cost of living:** for reference only; it does not change the goal
- **Minimum portfolio goal override:** leave blank to use the spending-based goal. A value here can only raise the goal, never lower it.

The **How the portfolio goal is calculated** card shows the math in today's dollars:

1. Desired yearly retirement spending
2. Less yearly retirement income once it begins
3. = Yearly spending the portfolio must support
4. Divided by your withdrawal rate = portfolio needed (click **Change** to jump to the withdrawal rate)
5. Plus an **Income bridge** when your other income starts after you retire, covering the years in between
6. Your minimum goal override, if it is higher
7. = **Goal used by this plan**

### 5. Other retirement income

Enter **Estimated yearly income** from Social Security, a pension, rental income, or other sources, and the age it starts (**Income starts at age**). Leave it at zero if you have none. The **Estimate Social Security benefits** link opens the SSA calculators.

### 6. Assumptions

| Field | Used by |
|---|---|
| **Custom yearly return** | The Custom assumption only. Historical scenarios use the portfolio's measured return instead. |
| **Custom future inflation** | The Custom assumption only. Historical scenarios use U.S. CPI-U inflation from the matching period. |
| **Withdrawal rate** | Every scenario, to calculate the portfolio goal. It does not change investment growth. |

## Reading the Results

### Plan Status

The status card is headed **On track** or **Needs adjustment** for the selected scenario. A bar compares the projected balance at your retirement age with the amount needed, in retirement-year dollars and in today's money. Below it:

| Row | What it shows |
|---|---|
| **Where it comes from** | Your starting balance, total contributions, and investment growth |
| **Monthly contribution** | Your current amount and the monthly amount needed to reach the goal |
| **What you can afford** | The affordability verdict (only with a linked bank account) |
| **Goal reached** | The age you reach the goal at your current contribution, or "Not by age 100" |
| **Yearly spending supported** | What the projected portfolio can support in today's money, including other income |
| **Assumptions** | The scenario's return and inflation |

### Scenarios

Scenarios are different return and inflation assumptions applied to the same plan. Every scenario shares your starting balance, contributions, retirement age, withdrawal rate, and goal.

- **Custom assumption:** your **Custom yearly return** and **Custom future inflation**
- **Historical 1-year**, **Historical 5-year**, **Historical 10-year:** your tracked portfolio's annualized return over that period (treating new lots as contributions and including recorded dividends when available), with annualized U.S. CPI-U inflation from the same period

A historical period is only offered when it covers at least 80% of the time and of the portfolio's value. If none qualifies, only the Custom assumption is shown. The **Historical scenario quality** section lists the coverage of each period.

The **Compare scenarios** table lists each scenario's return, inflation, projected balance, and **On track** or **Shortfall** status. Click a row to show that scenario in the status card. The **Projection paths** chart draws every scenario in future dollars, with a goal line that rises with inflation.

!!! note "Limits of the projection"
    Historical scenarios do not replay year-by-year market moves. They assume the period's annualized return and inflation repeat steadily. Taxes, fees, healthcare costs, required distributions, and account-specific tax treatment are not modeled.

## Affordability Check

The affordability check reads your linked bank accounts to answer what you earn, spend, owe, and already save, then tells you whether the plan's contribution fits.

Without a linked bank account, step 3 shows **See what you can actually afford** with a **Link a bank account** button that opens [Account & Cashflow](cashflow.md#plaid-connections), where you connect banks through Plaid.

### Your Cash Flow

Once a bank is linked, the **Your cash flow, from linked accounts** panel shows monthly averages over the last 12 months (or fewer, if the link is newer):

| Figure | Meaning |
|---|---|
| **Take-home income** | Money categorized as income |
| **Spending** | Essential plus discretionary spending, less refunds |
| **Debt payments** | Credit card, mortgage, student and other loan payments |
| **Already saving** | Money moved into brokerage, retirement, or savings accounts |
| **Left over** | Income minus spending, debt payments, and savings |
| **Could save** | What you already save plus what is left over |

Only posted bank transactions are used. Transfers between your own linked accounts are netted out, and spending on cards you have not linked is not seen. Click **Rebuild** to recategorize and recalculate.

Shortcut buttons fill in the form for you:

- **Use what you already save** and **Use everything you could save** set the monthly contribution
- In step 4, the planner shows your yearly spending and debt payments and offers to set the desired retirement spending to 80% of your spending without debt, or to set your cost of living

If no income is found, the panel says so. Link the account your pay lands in, or set a deposit's category to **Income** in the review list.

### How Transactions Are Categorized

Each transaction gets one category: **Income**, **Essential**, **Discretionary**, **Debt payment**, **Savings**, **Own transfer**, **Refund**, or **Other**. The categories are filled in layers, each only touching what the previous layer left blank:

1. **Rules** based on the category Plaid reports for each transaction, plus pairing of matching transfers between your own linked accounts
2. **AI classifier** for transactions the rules could not place. It uses the AI classifier model your administrator configured, or your own AI provider. If no AI provider is available, those transactions stay uncategorized and are left out of the totals; the panel says how many and suggests configuring a provider (see [Settings](settings.md)).
3. **You:** open **Review the largest transactions** and change a category from the dropdown. Your change applies to every transaction with the same description, and categories you set are never overwritten by rules or AI.

A line under the figures shows how many transactions were categorized by rules, by the AI classifier, and by you. In the review list each row is marked **auto**, **AI guess**, or **you**.

### Viability Verdict

For the selected scenario, the **What you can afford** row compares the required monthly contribution with what you could save:

| Verdict | Meaning |
|---|---|
| **Your current contribution already covers this plan.** | You already contribute enough |
| **Affordable with what you have left over.** | You need to contribute more, and the increase fits within what you could save |
| **This plan needs more than your cash flow leaves over.** | The required amount exceeds what you could save. The planner suggests cutting discretionary spending by a percentage, retiring closer to a later age, or both. |
| **No monthly amount reaches this goal by age 100.** | Lower the goal, extend the timeline, or raise the return assumption |

### Plaid Liabilities (Optional)

With liabilities enabled, linking a bank also pulls credit cards, mortgages, and student loans. They appear in the **Debts** summary in step 2 with balances, APRs, minimum payments, and overdue flags.

## Self-Hosting Notes

Plaid is off on self-hosted instances until an administrator configures it. Without Plaid, the planner works with your tracked holdings and the amounts you type in; the linked bank accounts, debts, and affordability check simply don't appear.

To enable it, set `PLAID_CLIENT_ID`, `PLAID_SECRET`, and `PLAID_ENV` (from your Plaid dashboard) and `BROKER_ENCRYPTION_KEY` (at least 32 characters, used to encrypt Plaid access tokens) in `.env` and restart. Docker users should confirm these reach the container (see [How Environment Variables Reach the Container](../deployment/docker.md#how-environment-variables-reach-the-container)).

To include debts, first enable the Liabilities product for your client in the Plaid dashboard, then set:

```bash
PLAID_ENABLE_LIABILITIES=true
```

Liabilities are requested when a bank is linked, so a bank linked before you turned the setting on may need to be relinked to pull its debts. Institutions that don't support liabilities still link normally.

## Related Pages

- [Investments](investments.md): the holdings that make up your tracked portfolio
- [Account & Cashflow](cashflow.md#plaid-connections): link banks through Plaid
- [Settings](settings.md): configure an AI provider
