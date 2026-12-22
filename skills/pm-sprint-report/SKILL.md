---
name: pm-sprint-report
description: Produce a sprint report from tracker data, showing whether the sprint goal was met, what was delivered and what carried over, velocity and predictability trends, scope change during the sprint, and the forecast to finish. Use whenever the user needs a sprint report, sprint review summary, iteration report, velocity or burndown figures, or reporting on sprints for stakeholders or a PMO, including when they say they never get time to do it.
---

# PM sprint report

A sprint report answers what stakeholders actually ask: did the team do what it said, what did we get, and are we still on course. This skill builds it from the tracker so it takes minutes, not an evening.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The sprint's data from the tracker connection or an export: the items in the sprint at the start, added and removed during it, each item's status at the end, estimates, and completion dates.
- The sprint goal and the sprint plan (`pm-sprint-planning`).
- The same for the previous three to five sprints, for trends. If history is not available, report this sprint and say that trends start from here.
- The delivery plan's total scope and target date, for the forecast.
- The team's definition of done. Only items that meet it count as delivered.

## Steps

1. **Goal:** met, partly met or not met, with one sentence of evidence. This leads the report.
2. **Delivered:** items done, grouped by epic, described as outcomes a stakeholder would recognise, with ticket IDs in brackets.
3. **Not delivered:** items committed and not finished, each with the reason in a few words and where it goes next (carried over, back to backlog, dropped).
4. **The numbers**, each with how it was calculated:
   - Committed at sprint start, completed, and completion rate (completed ÷ committed)
   - Velocity this sprint and the average and range of recent sprints
   - Scope change: added and removed after the sprint started
   - Carry-over, and for how many sprints each carried item has been open
   - Defects raised and closed, if the team tracks them
   Count only what the data shows. If estimates are missing on some items, say how many and report in counts as well as points.
5. **Trend:** is delivery becoming more or less predictable? Say what the last few sprints show and nothing more.
6. **Forecast:** remaining scope ÷ velocity gives sprints to finish; give it as a range from the low and high of recent velocity, and the dates that implies against the target. Show the scope line too, so growth is visible.
7. **Blockers and impediments** met in the sprint: what, how long, cleared or still open.
8. **What is needed from stakeholders:** decisions, access, people.
9. **Next sprint:** goal and headline scope, if planned.

## Output

A one-page report (Word, or text for a wiki or email):

1. Headline: goal met or not, and the one thing to know
2. Delivered this sprint
3. Not delivered, and why
4. Numbers table: committed, completed, completion rate, velocity, scope change, carry-over
5. Trend: a small velocity chart of recent sprints and a burn-up against total scope, with the forecast range
6. Blockers
7. Asks
8. Next sprint

The delivered list and forecast feed the status record and the steering committee pack.

## Watch for

- Counting nearly-done work as done.
- Velocity used to compare teams or judge people. It is for forecasting this team's work. Do not break numbers down by person.
- A forecast given as a single date. It is a range.
- Explaining a missed goal with adjectives. Give the cause: scope added mid-sprint, a dependency late, capacity lost.
