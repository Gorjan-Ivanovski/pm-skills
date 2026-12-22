---
name: pm-standup-prep
description: Prepare a daily stand-up from the team's board, producing a short agenda that leads with blockers, stale and at-risk work and progress towards the sprint goal, and afterwards capturing the blockers and follow-ups raised. Use whenever the user is about to run a stand-up or daily scrum, wants to know what to raise with the team today, asks what is blocked or stuck, or needs a quick read of the board.
---

# PM stand-up prep

Fifteen minutes goes quickly. This skill reads the board beforehand so the stand-up is spent on what is stuck and what threatens the sprint goal, not on a round of status.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The board: the active sprint or the flow board, from the tracker connection, an export or a paste.
- The sprint goal and end date, or for a flow-based team, the current priorities.
- Yesterday's stand-up notes, if any, for blockers already raised.
- The team's limits if they have set them: work in progress limits, how many days without movement counts as stale. Default: stale after three working days with no update.

## Steps

1. **Read progress against the goal.** Days left, work done and remaining, and whether the remaining work fits the remaining days at the team's usual pace. Say it in one line.
2. **List what is blocked**, oldest first: the item, since when, on what or whom, and who is clearing it. Blocked more than two days with nobody clearing it goes to the top.
3. **List what is stale:** in progress with no update past the threshold.
4. **List what is at risk:** items not started that the goal depends on; items larger than the time left; work waiting on review or test with nobody assigned; anything depending on another team this week.
5. **Check the flow:** too much in progress at once, a pile-up in one column, work in progress that is not in the sprint.
6. **Note what was finished** since the last stand-up, briefly. Good news gets a line too.
7. **Turn it into an agenda** ordered by what most needs the team's attention. Suggest the question to ask for each, phrased about the work: "What does the payment story need to get unblocked?" not "Why is this still open?"
8. **After the stand-up**, if the user gives notes: record blockers raised with who is clearing each and by when, follow-up conversations to hold, and any change to the sprint. Offer to update tickets through `pm-jira-updater` and to add blockers that have turned into issues to `pm-issue-log`.

## Output

A stand-up brief short enough to read in a minute:

1. **Sprint in one line:** day N of M, done against remaining, on course or not
2. **Blocked:** item, days, waiting on, who is clearing it
3. **Stale or at risk:** item and why
4. **Flow:** one line if something is off
5. **Done since yesterday**
6. **To raise:** two to four questions
7. **Take offline:** topics that need a longer conversation, with who

Text in the reply; no document needed.

## Watch for

- Turning the stand-up into a status report to the project manager. It is the team's meeting; the brief helps the user notice and unblock, not interrogate.
- Calling out individuals. The brief talks about items and what they need.
- Reading silence on a ticket as no progress. Ask before assuming.
