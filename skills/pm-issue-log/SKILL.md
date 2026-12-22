---
name: pm-issue-log
description: Create and maintain a project issue log, capturing problems that have already happened with an ID, owner, impact, next action and due date, and tracking them to closure. Use whenever the user mentions issues, blockers, an issue log or register, RAID, "something has gone wrong" or problems raised in a meeting, or needs open issues chased or summarised, even if they do not ask for a log by name.
---

# PM issue log

An issue is something that has happened and is affecting the project now. The log makes sure each one has an owner, a next step and a date, and that it gets closed.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The current log, if any, in whatever form. Keep its IDs; if there are none, number from I-01.
- New material: meeting notes, the status record, tracker items flagged as blocked, emails the user points to.
- The organisation's severity scheme if it has one. Otherwise: Critical (stops the project or breaches a tolerance now), High (will breach a tolerance unless resolved by a date), Medium (slows work, a workaround exists), Low (nuisance).

## Steps

1. **Capture.** From the new material, list things that have gone wrong or are blocking work. One issue per row; split bundled problems.
2. **Check it is an issue.** If it might happen but has not, it is a risk: pass it to `pm-risk-register`. If a risk has now happened, close the risk as "occurred" and link it here.
3. **Write each issue plainly:** what has happened, what it is affecting (which milestone, cost or deliverable, with the number where known), since when.
4. **Set severity with its basis**, one owner, the next action, and the date that action is due. Record any workaround in use.
5. **Decide whether it escalates.** Critical issues, and High issues whose fix is outside the team's control, go to the sponsor or steering committee: say so and draft the escalation line for the status record.
6. **Review open issues.** For each: did the last action happen, has the impact changed, can it close? Closing needs a resolution note and a date, and a check that linked risks and change requests are updated.
7. **Mark movement:** New, Open, Escalated, Closed.

## Output

An Excel workbook (sheet "Issues", beside the risk register where there is one) with one row per issue:

ID · Raised · Raised by · Issue · Impact · Severity · Owner · Workaround · Next action · Due · Status · Escalated to · Resolution · Closed on · Linked risk, change or dependency · Source

Plus a short summary: open by severity, new this period, closed this period, actions overdue, issues with no owner, and average age of open issues. The top issues go into the status record.

## Watch for

- Issues that sit open with a due date in the past. List them first.
- "Monitoring" as a next action on something that has already happened. An issue needs a fix or an accepted consequence.
- Blame. The log records what happened and what is being done, not whose fault it was.
