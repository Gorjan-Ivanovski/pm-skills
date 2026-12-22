---
name: pm-budget-update
description: Update a project budget with the latest actuals, commitments and forecast, working out forecast at completion, variance against the approved budget, contingency position and a plain explanation of what moved. Use whenever the user needs to update, reforecast or report on a project budget, reconcile actuals from finance, work out whether the project is over or under, or prepare budget figures for a status report or steering committee.
---

# PM budget update

Each period the budget needs three things done: the actuals brought in, the remaining cost re-forecast, and the movement explained. This skill does the arithmetic and writes the explanation.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

**Every figure comes from a source.** Actuals from finance or the ledger, commitments from purchase orders and contracts, forecasts from the plan and the people who own the cost lines. Where a figure is missing, mark it DATA NEEDED. Do not estimate costs.

## What you need

- The budget tracker as it stands, with the approved budget by cost line and any approved changes.
- Actuals for the period: the finance report or ledger extract, and its cut-off date.
- Commitments: purchase orders raised, contract values, invoices received and not yet paid.
- What has changed in the plan: dates moved, people added or extended, scope changed.
- Rates and allocations for forecasting people costs (`pm-resource-plan`).
- The organisation's conventions: capital and operating split, cost codes, how contingency is held and released, variance tolerances.

## Steps

1. **Bring in the actuals** line by line. Reconcile the total to the finance report and list any differences: timing, miscoding, items in one and not the other. Do not adjust finance's figures; note the difference and who should correct it.
2. **Update commitments:** what is contracted or ordered and not yet invoiced.
3. **Re-forecast what remains** for each line from the current plan: people from allocation × rate × remaining periods; vendors from contract milestones; other costs from their owners. State the basis beside each forecast.
4. **Calculate** for each line and in total:
   - Forecast at completion = actuals to date + forecast to complete
   - Variance = forecast at completion − approved budget, in dollars and percent
   - Percent spent against percent of timeline elapsed
5. **Show contingency** separately: approved, drawn with approvals, requested, remaining. A forecast overrun is not covered by contingency until its release is approved.
6. **Explain the movement** since last period: each driver in one line with its amount. The drivers should sum to the change.
7. **Set the budget status** against the tolerance in `project.md`, with the trend.
8. **Flag what needs action:** lines forecast over, invoices expected and not received, purchase orders running out, anything needing a change request or a contingency draw.

## Output

- **The updated tracker** (Excel), the user's own file where they have one, with formulas kept live: cost line · approved budget · actuals to date · committed · forecast to complete · forecast at completion · variance · basis. Capital and operating split if used. A movement sheet and a contingency sheet.
- **Budget summary:** approved, actual, forecast at completion, variance and status in one line, the drivers of movement, the contingency position, and actions. This goes into the status record and the pack's budget slide.

Work on a copy of the user's tracker and return it; do not overwrite their file unless they ask.

## Watch for

- Actuals and forecast with different cut-off dates. State both.
- A forecast that still assumes the original end date after the schedule has moved.
- Rounding that hides a tolerance breach.
- Tax, capitalisation or accrual treatment you are unsure of. Flag it for finance; this is not accounting advice.
