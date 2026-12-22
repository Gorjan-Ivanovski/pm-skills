---
name: pm-run-sheet
description: Build a go-live run sheet for a release or cutover, with pre-activities and approvals, a timed step-by-step sequence with an owner for every step, go and no-go checkpoints, rollback steps, communications and post-implementation verification. Use whenever the user is planning a go-live, release, deployment, cutover, migration weekend or implementation, needs a run sheet, runbook, cutover plan or implementation plan, or is preparing a rehearsal.
---

# PM run sheet

On the night, nobody should have to think about what comes next or who does it. The run sheet holds every step from the approvals beforehand to the verification afterwards, in order, with a name and a time on each.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- What is being released, to which environments, and the approved window (date, start, end, time zone).
- The technical steps from the people doing them: deployment, data migration, configuration, integration switches. You structure and time the steps; the technical content and durations come from the engineers and vendors.
- Who is involved: every team and vendor, the named person for each, and their contact number for the night.
- The organisation's change process: approvals needed before go-live (change board, security, business sign-off), freeze periods, and the template for a run sheet if there is one.
- Rollback: how, how long it takes, and the last point at which it is possible.
- Durations measured in a rehearsal, if one has been run.

## Steps

1. **Pre-activities** (days and hours before): approvals obtained, with reference numbers; backups and their verification; environment checks; access confirmed; communications sent; support rosters confirmed; a freeze on other changes.
2. **Sequence the implementation steps.** One action per row. For each: step number, planned start, duration, the action in words the owner would use, owner, how they confirm it is done, and what it depends on. Mark steps that can run in parallel.
3. **Place go and no-go checkpoints** at the points where the path splits: before the first irreversible step, after migration, before opening to users. For each, state the criteria, who decides, and what happens on no-go.
4. **Find the point of no return** and mark it. Work the rollback duration back from the end of the window: the latest time rollback can start and still finish in the window is the rollback deadline.
5. **Write the rollback steps** as their own sequence, with owners and durations, and how a rolled-back state is verified.
6. **Add verification:** technical checks, then business verification by named business testers with their scripts, then sign-off to open.
7. **Add communications** as steps: start, each checkpoint, completion or rollback, with who sends to whom and the wording drafted.
8. **Add the time after:** monitoring period, hypercare roster, how incidents are raised, and when the project hands to support.
9. **Check the arithmetic.** Sum the durations along the longest path, add contingency, and compare with the window. If it does not fit, say so; do not shorten the engineers' durations.
10. **Walk it through** with the user as a rehearsal on paper: any step with no owner, no completion check or an untested duration is listed.

## Output

An Excel workbook:

- **Summary:** change, window, key contacts, bridge or call details, rollback deadline, approvals with references.
- **Run sheet:** # · Phase · Planned start · Duration · Step · Owner · Backup · Depends on · Done when · Actual start · Actual finish · Status · Notes. Phases: Pre-activities, Implementation, Verification, Go-live, Post-implementation. Checkpoints as highlighted rows.
- **Rollback:** the same columns.
- **Contacts:** role, name, number, hours covered.
- **Communications:** when, from, to, channel, message.

Also a one-page timeline of the window for the bridge, and the checkpoint criteria as a short list for the decision-makers. The plan and rollback feed `pm-cab-pack`.

## Watch for

- Steps owned by a team, not a person. On the night a team cannot be phoned.
- One person on consecutive steps for ten hours. Flag fatigue and single points of failure.
- A rollback that has never been tested. Say so on the summary sheet.
- Verification that only the project team performs. The business confirms it works.
