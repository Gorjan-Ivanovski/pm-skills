---
name: pm-dependency-tracker
description: Find, map and track the dependencies of an IT project, both between its own workstreams and on other teams, vendors and projects, with a named owner on each side, a needed-by date and an early warning when one is at risk. Use whenever the user mentions dependencies, "waiting on" another team, cross-team blockers, handoffs, integration points or a critical path, or says dependencies are not tracked well, even if they do not ask for a tracker.
---

# PM dependency tracker

Dependencies fail quietly: everyone assumes the other team knows. This skill makes each one explicit, with a named person on both sides, the date it is needed, and a check that the giver has agreed.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What a dependency is here

Something this project needs from someone else, or something someone else needs from this project, by a date, that would delay work if it were late. Each has a **giver** and a **receiver**. Inbound: this project receives. Outbound: this project gives. Internal: between this project's own workstreams.

## What you need

- The plan: schedule, delivery plan or sprint plan, so needed-by dates come from real milestones.
- The tracker: issue links of type "blocks" or "is blocked by", items waiting on other teams.
- Meeting notes and the status record: anything "waiting on", "pending from", "once X delivers".
- The existing tracker if one exists.

## Steps

1. **Find them.** Walk the plan milestone by milestone and ask what each needs from outside the team doing it: environments, data, access, approvals, another team's release, a vendor deliverable, a decision, people. Add what the tracker links and meeting notes show. Then ask the user what is missing; the important ones are often unwritten.
2. **Write each one as a commitment:** what is needed, in enough detail that the giver could confirm it; from whom (team and a named person); for which milestone; needed by which date; what happens if it is late.
3. **Record whether the giver has agreed.** This is the field that matters most. States: Not yet raised, Raised, Agreed, Delivered. A dependency the giver has not agreed to is a risk whatever the plan says.
4. **Work out slack.** Needed-by date against the giver's committed date. No committed date, or less than a week of slack on a key milestone, is At risk.
5. **Set status** against that: On track (agreed, with slack), At risk (not agreed, or little slack, or the giver has signalled doubt), Off track (the committed date is after needed-by, or the giver has declined), Complete.
6. **Show the chain.** For each key milestone, list the dependencies it rests on in order, so the critical ones are visible. If a picture helps, draw milestones left to right with the dependencies feeding each one.
7. **Each week:** update states, flag anything that moved, and list the conversations the user needs to have, as messages ready to send: "We need X by D for Y. Can you confirm you can meet that date?"
8. **Link outward.** An at-risk dependency becomes a risk in the risk register; a missed one becomes an issue.

## Output

An Excel workbook (sheet "Dependencies") with one row per dependency:

ID · Direction · What is needed · Giver team · Giver owner · Receiver owner · For milestone · Needed by · Giver's committed date · Slack in working days · Agreement state · Status · Impact if late · Last confirmed · Linked risk or issue · Source

Plus a summary: dependencies not yet agreed, those at risk or off track, what is due in the next two weeks, and the confirmation messages to send. The at-risk ones go into the status record and the pack's dependencies slide.

## Watch for

- A dependency with a team but no person. It has no owner until someone is named.
- Dates the giver never heard. Confirm, do not assume.
- Tracking every handoff. Keep it to what would delay a milestone; a tracker of a hundred rows is ignored.
