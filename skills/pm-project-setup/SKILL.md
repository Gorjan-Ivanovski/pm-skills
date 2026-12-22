---
name: pm-project-setup
description: Stand up a new IT project's working structure in its first days, including the project file, a tracker board design with epics, issue types, workflow and fields, the meeting cadence, and the team's ways of working. Use whenever the user is starting or picking up a project, needs a Jira board or backlog structure set up, wants regular stand-ups and governance meetings put in place, or asks how to get a team organised, at inception or at the start of delivery.
---

# PM project setup

The first week on a project: somewhere to track the work, a rhythm of meetings, and an agreed way of working. This skill produces all three, and the project file every other `pm-` skill reads.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- Where the project is starting from: inception (the goal is a business case) or delivery (funded, with scope).
- Whatever exists: a brief, a business case, a statement of work, a previous team's board.
- The team: roles, who is full or part time, which vendors, where people are located.
- The method the organisation expects: Scrum, Kanban, waterfall stages, or a mix. Ask; do not assume Scrum.
- The tracker in use and whether the user can create projects in it, or must request one.

## Steps

1. **Create the project file.** Run the setup in `references/common.md` and write `project.md`. Everything else hangs off it.
2. **Design the board** to fit the method:
   - *Hierarchy:* initiative or project, epics (a deliverable or outcome someone outside the team would recognise), stories or tasks, sub-tasks only if the team uses them.
   - *Issue types:* story, task, bug, risk or spike as needed. Fewer is better.
   - *Workflow:* the smallest set of states that shows where work waits. To do, In progress, In review or test, Done is enough for most teams. Add Blocked as a flag, not a state.
   - *Fields:* owner, estimate, epic link, target milestone or sprint, and a "waiting on" field for dependencies.
   - *Board views:* by sprint or by flow, plus a view by epic for reporting.
   - *Starting backlog:* epics drafted from the scope or brief, each with a one-line outcome. At inception, the epics are the steps to the business case: requirements, options, estimates, plan, approvals.
3. **Set the cadence.** Propose the meetings, each with purpose, attendees, length, day and time, and what it produces:
   - Stand-up (daily or three times a week, 15 minutes)
   - Planning and review cycle (sprint events, or a weekly plan for flow-based teams)
   - Risk and dependency review (fortnightly, 30 minutes)
   - Sponsor catch-up (weekly or fortnightly)
   - Steering committee (monthly, pack three working days before)
   Check proposed times against calendars if a calendar connection is available. Do not send invitations until the user agrees the list.
4. **Write the ways of working** on one page: how work is requested and prioritised, the definition of ready and done, how decisions are recorded, where documents live, which channel is for what, and how to raise a blocker.
5. **List what the user must do themselves:** tracker project creation or access requests, mailing lists, shared folders, licences.

## Output

- `project.md`
- **Board design:** a short document with the hierarchy, issue types, workflow, fields and starter epics. If a tracker connection is available and the user agrees, create the epics and starter tickets through `pm-jira-updater`; creating the project and workflow itself usually needs an administrator, so give the user the request to send.
- **Cadence table** and draft invitation text for each meeting.
- **Ways of working** one-pager.
- **Day-one checklist** of what is still to be arranged, with owners.

## Watch for

- A workflow with a state for every handoff. Each extra state is a place for tickets to rot.
- Meetings with no stated output. If nothing is produced, question whether it is needed.
- Copying the last project's setup onto a team that works differently.
