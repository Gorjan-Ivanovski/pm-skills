---
name: pm-risk-register
description: Create, refresh and maintain a project risk register, turning what is said in meetings, status and plans into well-formed risks with ratings, owners, responses and next actions, and showing what moved since last time. Use whenever the user mentions risks, a risk register, RAID log, risk review or "what could go wrong", has notes that contain risks, or has not updated the register for a while, even if they do not ask for a register by name.
---

# PM risk register

Keep the risk register alive: catch risks as they emerge, write them so they can be acted on, and show each week what is new, what moved and what closed.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The current register, if one exists, in whatever form: spreadsheet, system export or a list. Keep its IDs.
- New material to mine: meeting notes and transcripts, the status record, the schedule, vendor updates, the dependency tracker.
- The organisation's rating scheme if it has one. Otherwise use likelihood and impact on five points each, rating = the product, banded Low 1 to 5, Medium 6 to 12, High 15 to 25, and record in `project.md` that the default is in use.

## Steps

1. **Harvest.** Read the new material for things that might happen and would hurt: assumptions that may not hold, dates that depend on others, single points of failure, anything described as "hoping", "should be fine" or "waiting on". List candidates with where each was said.
2. **Separate risks from issues.** A risk may happen. If it has happened, it is an issue: pass it to the issue log (`pm-issue-log`) and link the two.
3. **Write each risk in three parts:** cause, event, effect. "Because the vendor's migration tool is new (cause), defects may recur in test cycle 3 (event), delaying test exit past 28 January (effect)." A risk that names only a topic ("vendor risk") cannot be managed.
4. **Rate with a basis.** Give likelihood and impact with one line of reasoning each. Rating is the user's judgement: propose and let them adjust.
5. **Give each risk a response and a next action.** Response type: avoid, reduce, transfer, accept, or for opportunities exploit and enhance. Then the next concrete action, its owner and its date. "Monitor" alone is not a response; say what is watched and what triggers action.
6. **Review the existing risks.** For each: is it still live, has the rating moved, did the last action happen, has it turned into an issue, can it close? Ask the user or the owner where the material does not say. Flag any risk untouched for four weeks.
7. **Show movement.** Mark each risk New, Rising, Stable, Falling or Closed against the last version.

## Output

An Excel workbook (sheet "Risks") with one row per risk:

ID · Raised · Category · Cause · Event · Effect · Likelihood · Impact · Rating · Owner · Response type · Response · Next action · Action owner · Due · Status · Movement · Last reviewed · Linked issue or dependency · Source

Plus a short summary for the user: how many open by rating, the top five with movement, new this period, closed this period, actions overdue, and any risk with no owner. The top five in that form go straight into the status record and the steering committee pack.

## Watch for

- Risks nobody owns. Listed for the user to assign, not assigned by you.
- Ratings that never move. A register where nothing changes is not being managed; say so.
- Risks invented to fill the page. Only what the material or the user supports.
- A response that is really a wish. If nothing is being done, the response type is accept, and the sponsor should know.
