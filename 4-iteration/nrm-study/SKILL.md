---
name: nrm-study
description: "Plan and run a net revenue management (NRM) study for a restaurant or retail business: data foundation, consumer research, menu architecture, pricing, promotions, and an owned, tested initiative plan. Use when asked to run an NRM, pricing, menu-mix or promo study. Do NOT use for SaaS pricing (finance-based-pricing-advisor)."
type: workflow
domain: 4-iteration
---

# NRM study

## Purpose
Run a net revenue management study for one market or business unit: find where sales are not turning
into profit, and recommend changes to transactions, basket and mix, price, promotions and cost of sales
that a named owner will put in place and measure. The study ends in a sequenced, owned and tested plan,
not only a list of ideas.

## Outputs
**Artifact:** an NRM study (workshop deck or report) and an initiative register
**Format:** markdown or slides; the register as a table or spreadsheet
**Location:** the market team's or project's agreed folder; never mix one market's data into another's study
**Audience:** the market's commercial, marketing, operations and finance leads, and the franchisees or operators who carry out the changes

## Prerequisites
- A sponsor and a named owner in the market, agreed before the work starts.
- Access to transaction-level sales, item prices, item costs and the menu, plus a P&L.
- Budget for consumer research, or an agreed reason to skip it.

## Workflow
The study runs in four phases. Each phase ends with a check-in with the market team.

1. **Data foundation.** Build one commercial model from sales, transactions, prices, costs, menu and P&L.
   Map every item to an NRM lever and category, and record coverage (share of sales mapped). Time this
   phase and report the time: data preparation often takes longer than the analysis.
   For sources, the lever map and data checks, read `references/data-foundation.md`.
2. **Diagnose.** Consumer research, baseline performance, menu architecture, merchandising and basket,
   promotions, and pricing. For each method, its inputs and how to read it, read `references/methods.md`.
3. **Recommend.** Turn findings into strategic priorities, then into initiatives with target items, the
   lever each moves, expected impact, and a wave: no-regret (0 to 3 months, current menu and assets) or
   structural (6 to 12 months, needs product, system or supplier change). Size the value top down by lever,
   and label it as a target to validate.
4. **Execute and measure.** For every initiative, fill owner, timing, what must be true, and the test
   design before the study is called done. For the register, test design and read-out, read
   `references/execution-and-measurement.md`.

For the deliverable's section order, read `references/deliverable-outline.md`.

## Rules
- **Inputs before outputs.** State each input's source, period, granularity and coverage on the page that
  uses it. One metric has one value across the deck; reconcile any two charts that disagree.
- **Recommendations come with their scope.** A gain measured on a subset (orders that add an item) is
  quoted as that, not as a whole-item or P&L gain. A recommendation added in a workshop without analysis
  is marked as such.
- **Value leadership first.** Protect key value items and entry prices before raising prices elsewhere.
- **No initiative without an owner and a test.** Blank owner, timing or test columns mean the study is not finished.
- **Sensitive data stays in the market.** Item costs, franchisee results and store-level figures go only
  to the people the market has cleared. Do not reuse one market's figures as another's benchmark without permission.

## Pitfalls
- **Data tax hidden:** weeks spent stitching files are not reported → nobody fixes the pipeline → report prep time and data gaps as findings.
- **Stale data:** basket or sales data months older than the workshop → recent launches are missing → state the data end date on every page.
- **Day-specific offers without day data:** offers set by weekday or daypart from survey answers alone → weak evidence → use day-of-week sales.
- **Top-down value read as a forecast:** lever sizing is quoted as committed → trust lost when pilots differ → label it a target until a bottom-up case and a pilot confirm it.
- **Empty execution section:** testing and owner pages left blank → recommendations stall after the workshop → treat step 4 as part of the study.
- **One-off analysis:** results cannot be refreshed → follow-up studies start from zero → leave a repeatable data pipeline and the read-out queries.

## Next steps
- `derisk-measurement-advisor` for what to measure before scaling an initiative
- `pol-probe` for a small, cheap test of a single initiative
- `learn-iterate` to fold pilot results into the next wave
