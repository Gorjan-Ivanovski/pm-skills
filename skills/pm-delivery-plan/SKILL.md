---
name: pm-delivery-plan
description: Build a solution delivery plan that lays a whole project's epics or deliverables across its sprints or periods from start to go-live, showing what is delivered when, by which team, with capacity, dependencies and release points. Use whenever the user needs a delivery plan, release plan, multi-sprint plan, roadmap by epic or a low-level plan for delivering a project, wants to see whether the scope fits the time, or has only sprint-by-sprint plans and no view of the whole.
---

# PM delivery plan

A sprint plan shows two weeks. A high-level timeline shows phases. The delivery plan sits between them: every epic or deliverable placed across every sprint to go-live, so it is plain whether the scope fits and what each sprint must produce.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The epics or deliverables in scope, each with an estimate in the team's unit (`pm-estimation`, or the backlog).
- The sprint calendar: length, start date, and the dates that matter (go-live, freezes, holidays).
- Capacity: velocity from the last three to five sprints if the team has history, otherwise people × availability, by team if there is more than one.
- Order and constraints: priority, technical sequence, dependencies (`pm-dependency-tracker`), fixed dates.
- What must be true for release: testing cycles, security review, training, change approval.

## Steps

1. **Size the whole.** Total the estimates and compare with total capacity to go-live. State the result first: it fits with this much room, or it is over by this much. Use the velocity range, not a single figure, and say which you used.
2. **Order the epics** by what must come first: dependencies, risk (do the uncertain work early), value, and anything with a fixed date.
3. **Place epics into sprints**, team by team, filling to capacity and no further. An epic usually spans several sprints: show its start and finish. Leave planned room, commonly 15 to 20%, for defects, support and the unplanned, and state the figure.
4. **Add the non-feature work** as its own lines: environments, data migration, integration, test cycles, performance and security testing, training, cutover rehearsal, hypercare.
5. **Mark release points and gates:** what is shippable when, and what each gate needs.
6. **Lay dependencies on the plan.** Each inbound dependency sits in the sprint before the work that needs it. Any that lands late shows immediately.
7. **Show what does not fit**, below the line, with the options: defer, add capacity, move the date. That is a decision for the sponsor, not something to hide by overfilling sprints.
8. **Set it as the baseline** when agreed. Each sprint, update with what was done and re-forecast: burn-up of completed against total scope, with the scope line shown so growth is visible.

## Output

- **Delivery plan workbook** (Excel): a grid with epics or deliverables down the side and sprints across the top (with dates), cells showing planned effort; rows grouped by team or workstream; capacity and load totals per sprint; milestones, releases and dependencies marked; a below-the-line section.
- **Plan on a page** for stakeholders: epics as bars across sprints, releases and gates marked.
- **Forecast:** likely finish with a range from the velocity range, and the burn-up once sprints have run.
- **Assumptions:** velocity basis, capacity, reserve, dependencies assumed met.

This plan gives `pm-sprint-planning` its candidate scope each sprint, and gives the schedule its milestone dates.

## Watch for

- Sprints filled to 100%. The plan is then late on the first defect.
- Planning on the best sprint's velocity. Use the average and show the range.
- Scope added without the line moving. Every addition shows on the burn-up.
- Testing squeezed into the last sprint. Place test cycles where they will really run.
