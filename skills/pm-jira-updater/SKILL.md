---
name: pm-jira-updater
description: Turn notes, minutes, transcripts or decisions into proposed updates to Jira or another issue tracker, including status changes, comments, new tickets, estimates, links and sprint assignments, shown as a batch for the user to approve before anything is written. Use whenever the user needs tickets created or updated from a meeting, stand-up, planning session, retro or email, wants the board brought up to date, or asks for actions to be raised as tickets.
---

# PM Jira updater

Keeping the board true is tedious and matters: every report downstream reads it. This skill works out what should change from what was said, shows the changes as a batch, and applies them only once the user agrees.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

**Nothing is written to the tracker until the user has seen the exact changes and said yes.** Reading is free; creating, editing, transitioning, commenting, linking and assigning all wait for approval. Never delete tickets.

## What you need

- The source of the changes: stand-up notes, minutes, a planning or refinement write-up, retro actions, an email, or the user's instruction.
- Access to the tracker through its connection. Without one, produce the changes as a list or an import file the user can apply.
- The project's conventions from `project.md` or the board: project key, issue types, workflow states, required fields, components, labels, how epics and sprints are used, the definition of done. Read the board's own configuration before proposing; do not assume a default workflow.

## Steps

1. **Read the source for changes to the board:** work that moved state, new work, changed scope or estimates, blockers raised or cleared, owners changed, decisions that should be recorded on a ticket, actions that need tracking.
2. **Match each to an existing ticket** by key if given, otherwise by searching summary and epic. Show the match you found. If more than one plausibly fits, or none does, ask; a comment on the wrong ticket is worse than none.
3. **Check before creating.** Search for an existing ticket that covers the same thing, and show any near-duplicates.
4. **Draft each change in full:**
   - *New ticket:* type, summary, description (context, what is needed, acceptance criteria where known), epic, priority, reporter, labels; assignee, estimate and sprint only if the source states them
   - *Update:* field, old value, new value
   - *Transition:* from and to, checking the workflow allows it and the definition of done is met for a move to Done
   - *Comment:* the text, dated, saying where the information came from
   - *Link:* blocks, is blocked by, relates to
5. **Show the batch** as a table grouped by ticket, with the source line behind each change so the user can check it. Flag anything you were unsure of and anything missing a required field.
6. **Apply only what is approved**, in order: creates, then links, then updates and transitions, then comments. If the user approves part, apply that part.
7. **Report back:** what was created (with keys and links), what was updated, and anything that failed with the tracker's message. If something failed part-way, say exactly what state things are in; do not retry a create blindly, as that makes duplicates.

## Output

Before approval: the proposed batch.

| Ticket | Change | From | To | Source |
| --- | --- | --- | --- | --- |

After approval: the result list with keys and links, and a line for anything not applied.

Without a tracker connection: the same batch as a table, plus a CSV in the tracker's import format for new tickets.

## Watch for

- Assigning work to people or setting dates the source did not state. Leave them blank and list them as open.
- Moving tickets to Done on someone's say-so in a meeting when the definition of done needs review or test evidence. Ask.
- Bulk changes. More than about twenty changes at once get a second look from the user, in groups.
- Private or sensitive remarks from a meeting going into ticket comments that the whole organisation can read.
- Notifications. Creating and assigning tickets emails people; mention that before applying a large batch.
