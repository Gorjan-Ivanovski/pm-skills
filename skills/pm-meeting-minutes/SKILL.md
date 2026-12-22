---
name: pm-meeting-minutes
description: Turn a meeting transcript, recording summary or rough notes into clear minutes with decisions, actions with owners and due dates, and the risks and issues raised, ready to send to attendees. Use whenever the user shares meeting notes or a transcript, asks for minutes, notes, a summary, actions or decisions from a meeting, or wants a follow-up email after a meeting, for any project meeting from a stand-up to a steering committee.
---

# PM meeting minutes

A meeting produced three things worth keeping: what was decided, who is doing what by when, and what was raised that needs tracking. Minutes capture those and little else.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The transcript, recording summary or notes. Ask for the attendee list and date if they are not in it.
- The meeting's purpose or agenda, and for a recurring meeting, the previous minutes and open actions.
- Names and roles from `project.md`, to resolve "Sam said" to the right Sam.

## Steps

1. **Read the whole thing first.** Decisions are often made, reopened and remade; record where the discussion ended, not the first thing said.
2. **Pull out decisions.** Each is one sentence stating what was decided, by whom, with any condition. If something was discussed but not decided, it is not a decision: list it under open questions with who will resolve it.
3. **Pull out actions.** Each has a verb, a single owner and a due date. If the transcript gives no owner or date, do not supply one: mark it DATA NEEDED and list it for the user to confirm. An action for "the team" has no owner.
4. **Carry forward previous actions**, marked done, in progress or overdue, from what was said.
5. **Note risks, issues, dependencies and changes raised**, each in a line, for the registers. Offer to add them with `pm-risk-register`, `pm-issue-log` and `pm-dependency-tracker`.
6. **Summarise the discussion** only as far as a person who was absent needs: a few lines per agenda item on the point reached and why. No verbatim account, no attribution of opinions unless the user asks or the forum requires it.
7. **Check names, dates and figures** against the transcript. Anything you are unsure you heard correctly is flagged, not guessed.
8. **Draft the cover message** to attendees: decisions and actions first, minutes attached or below, corrections by a date.

## Output

Minutes in this order:

1. Meeting, date, attendees, apologies
2. Decisions: numbered, one sentence each, with the decider
3. Actions: ID, action, owner, due date, status
4. Open questions: who will resolve each, and by when
5. Discussion by agenda item, a few lines each
6. Raised for the registers: risks, issues, dependencies, changes
7. Next meeting

For a formal forum such as a steering committee, give a Word document. Otherwise give text ready to paste into an email or the team's wiki. Actions can also be created as tracker tickets through `pm-jira-updater` once the user confirms them.

## Watch for

- Putting words in people's mouths. If attribution matters and the transcript is unclear, ask.
- Sensitive remarks about people. Leave them out of minutes that will be circulated.
- A long summary with the actions buried at the end. Decisions and actions lead.
