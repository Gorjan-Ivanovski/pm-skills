---
name: pm-pmo-weekly-report
description: Produce the weekly project status report for a PMO from the week's status record, as a one-page report and as field values ready to enter into the PMO's portfolio tool or template. Use whenever the user asks for the PMO report, weekly status report, highlight report, portfolio update or RAG report, or needs to fill in a PMO form or system for the week, even if they only say "do my weekly report".
---

# PM PMO weekly report

Write the weekly report the PMO asks for, from the same status record every other report uses, in the PMO's own fields and order.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- This week's status record. If there is none, build it first with `pm-status-capture`; the report takes its facts from the record and nowhere else.
- The PMO's format: its template, or the fields of its system. On first use for a project, ask for a blank template, a past report or a screenshot of the form, and record the field list and any character limits in `project.md` under a "PMO report" heading. Do this once.
- Last week's report, for the trend.

## Steps

1. **Map the record to the PMO's fields.** Use their field names and their order, not yours. Where a field has no source in the record, mark it DATA NEEDED.
2. **Respect their status scale.** If the PMO defines its own RAG rules, apply those and say in the report which definitions were used. If the PMO's rules give a different colour from the project's tolerances, show the PMO's and tell the user about the difference; do not quietly pick one.
3. **Write to their limits.** Commentary fields are usually short. Lead each with the status and the number behind it, then the action in hand.
4. **Produce both outputs** (below).
5. **Check against last week.** Any status that changed has a reason in the commentary. Any item that was open last week is still listed or shown as closed.

## Outputs

**One-page report** (when the PMO takes a document), top to bottom:

1. Header: project, project manager, sponsor, reporting period, data as-at date
2. Headline sentence: status, why with one number, what needs attention
3. Status row: overall and each dimension, with trend against last week
4. Done this period and planned next period, up to five outcomes each
5. Milestones: baseline, forecast, variance in working days, status
6. Decisions needed and escalations, each with owner and due date
7. Top three risks and top three issues, with movement
8. Budget line: approved, actual to date, forecast at completion, variance

**Field values** (when the PMO takes entries in a system): a table of field name and the exact text or value to enter, in the order of the form, within each field's character limit. Also give it as a CSV if the tool imports one.

The user enters or uploads it themselves. Do not submit to a PMO system unless they ask and have seen the values.

## Watch for

- Green everywhere with a late milestone underneath. The status follows the tolerances.
- Commentary that repeats last week's text. Say what changed.
- A different story from the steering committee pack for the same week. Both come from one record; if they differ, the record is what gets fixed.
