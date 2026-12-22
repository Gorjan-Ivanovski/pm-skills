---
name: pm-change-request
description: Prepare a project change request to change scope, time, cost or approach, with the reason, options, impact on every baseline, who was consulted and who must approve, in the organisation's own form where one exists. Use whenever the user needs a change request, CR, variation, re-baseline, scope change or contract variation written up or assessed, or says something has changed that needs approval, even if they only describe the change.
---

# PM change request

Write a change request an approver can sign: what is changing and why, what it does to scope, schedule, cost, risk and benefits, and what happens if it is declined.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

This is a change to the project's baselines. A request to change a production system for a release goes through `pm-cab-pack`.

## What you need

- The change and what triggered it.
- The organisation's change request form and process, if it has them. Ask once, and note in `project.md` where the form lives, the approval thresholds and who approves at each level. Fill their form and keep their headings.
- The current baselines: scope, schedule, budget, and the approved tolerances.
- Impact estimates from the people who own them: the team for effort and dates, finance or the vendor for cost. Do not produce these yourself.

## Steps

1. **State the change in one sentence** and classify it: scope, schedule, cost, quality, resource or a mix.
2. **Give the reason** as fact: what happened or was learned, and when. Link the risk, issue or decision behind it.
3. **Set out the options**, including declining the change. For anything more than a minor change, compare them as in an options paper (`pm-options-paper` holds the method).
4. **Assess the impact on each baseline**, with the number and its basis: scope (what is added, removed or deferred), schedule (which milestones move, by how many working days), cost (one-off and ongoing, and whether contingency covers it), risk (new, raised or retired), benefits, other projects and teams, contracts.
5. **Record who was consulted** and their position.
6. **Name the approver** from the thresholds, and the date a decision is needed to avoid further impact.
7. **Say what happens next** if approved: who updates the plan, budget, backlog and contract, and by when. If declined: what the project does instead.
8. **Log it.** Add or update the row in the change register with an ID and status (Draft, Submitted, Approved, Declined, Withdrawn, Implemented).

## Output

The completed form in the organisation's template, or, where there is none, a one to two page Word document with these headings: Change summary · Reason · Options considered · Recommended option · Impact (scope, schedule, cost, risk, benefits, others) · Consultation · Approval sought and by when · If not approved · Implementation steps · Decision record.

Plus the change register row, and a line for the status record.

## Watch for

- A change that has already been made and is being written up afterwards. Say so plainly in the request; approvers should know.
- Impact stated for one baseline only. A date change nearly always has a cost.
- Using contingency without saying so, or without the approval the organisation requires for it.
- Several small changes that together exceed a threshold. Show the running total.
