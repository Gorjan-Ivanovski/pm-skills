---
name: pm-schedule
description: Draft a new project schedule or update an existing one from estimates, dependencies and progress, with phases, milestones, a baseline, the critical path and a plain account of what moved and why. Use whenever the user needs a timeline, schedule, plan on a page, Gantt chart or milestone plan built or refreshed, has dates that have slipped and needs the knock-on effect worked out, or asks when something will be done.
---

# PM schedule

A schedule is a model of the work: what must happen, in what order, how long each part takes and who does it. This skill builds that model from the estimates, or updates it from progress, and shows what the dates rest on.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

To draft:
- Scope broken into deliverables or epics, with estimates and ranges (`pm-estimation`).
- Who is available, at what allocation, from when (`pm-resource-plan`).
- Fixed dates: regulatory deadlines, change freezes, contract dates, holidays. Ask for the local public holiday calendar and any organisation shutdown.
- Dependencies (`pm-dependency-tracker`).

To update:
- The current schedule and its approved baseline.
- Progress: what finished and when, what is in flight, from the tracker and status record.
- What has changed: new scope, lost time, moved dependencies.

## Steps: drafting

1. **Lay out the phases and milestones first.** A milestone is an event that is plainly done or not: "System test exit signed", not "testing 80% complete".
2. **Sequence the work** under each: what must finish before what can start, and why. Record the logic; a date with no reason behind it cannot be defended.
3. **Turn effort into duration** using real availability: effort ÷ (people × allocation), in working days, less holidays and known leave. State the allocation assumed.
4. **Find the critical path**: the chain that sets the end date. Name it. Everything else has slack; say how much.
5. **Add time for what is uncertain**, as visible buffer before key milestones, sized from the estimate ranges. Do not pad every task.
6. **Check against the fixed dates.** If it does not fit, show the gap and the options (scope, people, date). Do not compress durations to make it fit.
7. **Set the baseline** once the user agrees it, with a version and date.

## Steps: updating

1. Record actual finish dates and re-forecast what remains from current progress, not from the original durations.
2. Carry every slip through the logic to the milestones after it. Report variance in working days against the baseline.
3. Say what moved and why, in one line each, and which milestones are now outside tolerance.
4. If the end date moves outside tolerance, that is a change: draft the options and pass to `pm-change-request`. Do not re-baseline quietly.

## Output

- **Schedule workbook** (Excel): ID · Phase · Task or milestone · Owner · Predecessors · Effort · Start · Finish · Baseline finish · Variance in working days · Status · On critical path · Notes. If the user works in a scheduling tool, give the same in a form it imports (CSV), or the list of edits to make.
- **Plan on a page:** phases as bars across months, milestones as diamonds (baseline outlined, forecast hatched, actual solid), today marked, the critical path highlighted.
- **Change note:** what moved since the last version and why.
- **Assumptions:** allocation, holidays, dependencies assumed met, buffer.

The milestone table feeds the status record and the steering committee pack's schedule slide.

## Watch for

- Dates worked backwards from a deadline. Show the forward plan and the gap.
- Everyone at 100% allocation. Nobody is.
- A plan with no slack anywhere. Then every task is critical and the date is a hope.
- Estimates you made up to fill a gap. Mark DATA NEEDED and say whose it is.
