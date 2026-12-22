---
name: pm-status-capture
description: Build the single weekly status record for an IT project, the one set of facts that the steering committee pack, the PMO weekly report and the stakeholder update are all written from. Use whenever the user asks for a weekly status, a status capture or refresh, "where are we up to", "pull the status together", or is about to write a steerco pack, PMO report or stakeholder update and has no current status record, even if they only name the report they want.
---

# PM status capture

Gather one week of project facts from wherever they live, reconcile them, and write a single status record. Every report for that week (steering committee pack, PMO weekly, stakeholder update) is then written from this record and nothing else, so the three never disagree and the facts are collected once.

This skill captures. It does not write the reports, and it does not change anything in Jira or any other tracker.

## The one promise

Nothing in the record is invented. No dates, percentages, estimates, budget figures, names or owners appear unless a source supplied them. When a value is missing, write a placeholder that says what is needed and who is likely to have it:

`[needed: forecast date for UAT sign-off, ask the test lead]`

A report built on a guessed date is worse than one with a visible gap, because the gap gets chased and the guess gets believed.

## Step 1: Open the project, or set it up

Each project has a small project file, `project.md`, that records where its facts live, so the user is asked once and not every week. It sits in the user's PM folder:

```
PM Company Profiles/
  <Company>/
    projects/
      <Project>/
        project.md     where each source lives, forum, tolerances, distribution
        status/        one status record per week
        packs/         reports built from them
```

Look for the PM folder among the folders available in this session, then for the project. If `project.md` exists, read it, fix the period (default: the seven days ending today, written as "week ending 18 Dec 2026") and go to Step 2 without asking any setup questions.

If there is no `project.md`, run the setup once.

### First-run setup

1. **Folder.** If no PM folder is available, say so and tell the user the one thing to do: create a folder named `PM Company Profiles` and share it with this chat, or name an existing folder to use. If the session can request access to a folder on the user's computer, make that request for that one folder, with the reason. If the user would rather not use a folder, carry on and give them `project.md` as a file to keep and attach next time.
2. **Check what can be reached now.** Before asking anything, look: which connections are live (issue tracker, documents, email, calendar), what files are attached, and what is already in the project folder. Do not read email or chat content at this stage; only note whether it is available.
3. **Show one checklist.** List every source in the Step 3 table as found (and where), missing, or unknown. For each missing one give the single action that fixes it: connect a named service, attach a file or drop it in the project folder, or mark it "not used on this project". Name only the connections this project needs. If the session has a way to suggest a connection to the user, use it for those. Ask whether email and chat should be searched each week; the default is no.
4. **Ask what cannot be looked up**, together in one message, with choices where the session supports them: the forum's name and how often it meets; sponsor and committee roles; who the reports go to; the classification label; the company, for its template; and the status tolerances. Offer default tolerances (schedule: At risk when a key milestone is 6 to 10 working days late, Off track beyond 10; budget: At risk when forecast cost is 5% to 10% over, Off track beyond 10%) and say they should be agreed with the committee.
5. **Write `project.md`** and confirm in three lines: what is connected, what is still missing, and what happens each week from now on.

Do not block on a missing source. Record it as missing in `project.md`, carry on, and list it under Open items in the record.

What can be reached differs by app, plan and workspace. Where no folder can be shared, ask the user to attach `project.md` and last week's record, and give both back updated at the end to keep and attach next week. Never say a file was saved to a folder unless it was.

`project.md` uses this shape:

```markdown
# Project: <name>
Company: <company>    Forum: <name>, <cadence>    Classification: <label>
Sponsor: <role>       Reports go to: <roles or list name>

## Sources
| Source | Where it lives | How it is reached | State |
| --- | --- | --- | --- |
| Issue tracker | Jira project OBP | connection | found |
| Meeting notes | Drive folder "OBP steerco" | connection | found |
| Schedule | project folder, "OBP schedule.xlsx" | file | found |
| Risk and issue register | | | missing: ask the PMO for the register |
| Budget tracker | | | not used |
| Email and chat | | | left out |

## Tolerances
<the agreed table, or "defaults, not yet agreed with the committee">

## Notes
<date of setup and anything a later run needs: naming quirks, who owns which source>
```

When a source changes, edit its line. Keep the file short enough to read at a glance; it is the user's.

## Step 2: Find last week's record

Look in the project's `status/` folder first, then in the conversation, attached files and project knowledge. If there is a previous record, it is the baseline: this week's record reports what changed against it, and carries forward every item that was open.

If there is none, ask once whether one exists. If not, treat this as the first record and say so in the header. Do not reconstruct a previous week from memory.

## Step 3: Gather

Collect from every source available. Use what the user has already provided before asking for more, and do not stall on a missing source: record the gap and continue.

| Source | What to take from it |
| --- | --- |
| Jira or other tracker | Items completed in the period; items in progress; items blocked or flagged; items overdue; items with no update for more than five working days; the current sprint, its goal and how much is done; work planned for the next period |
| Meeting notes and transcripts | Decisions made and who made them; actions with owner and due date; new risks and issues raised; anything said about dates moving |
| Schedule or plan | Milestones with baseline date and current forecast; what is on the critical path |
| Risk and issue register | New, changed and closed items, with ID, owner, rating and next action |
| Budget tracker | Approved budget, actuals to date, forecast to complete, variance |
| Emails and messages | Escalations, vendor updates, approvals given or waiting |
| The user | Their own read of the week; anything not written down anywhere |

Go to each source where the project file says it lives. If a tracker connection is available, query it directly for the period; otherwise use the export or paste the project file names. If a source has moved or can no longer be reached, ask about that one source and correct its line in the project file. Leave email and chat alone unless the project file says to search them. Read only; never update tickets from this skill.

After gathering, ask the user one question: is there anything that happened this week that is not in any of these sources? The most important fact in a status report is often a hallway conversation.

## Step 4: Reconcile

Sources disagree. The tracker says done and the meeting notes say it failed testing. The plan says 20 January and someone said February in stand-up.

Do not pick a winner silently. List each conflict under "Conflicts to resolve" with both versions and their sources, state which one the record currently uses and why, and ask the user to confirm. Prefer the more recent source and the one closer to the work, and say that this is the basis.

Check also that every person, role and date in the record appears in a source. If a name appears only in your draft, remove it.

## Step 5: Set the status

Give an overall status and a status for each dimension: schedule, scope, budget, resources, risk. Add benefits or quality if the organisation reports them.

Every status is a shape plus a word, so it survives black-and-white printing and never depends on colour:

| Status | Mark | Meaning by default |
| --- | --- | --- |
| On track | ● On track | Forecast is within the approved baseline and tolerance |
| At risk | ▲ At risk | A known threat to a milestone, budget or scope item, with a response in hand that is expected to hold |
| Off track | ■ Off track | A milestone, budget or scope commitment will be missed, or tolerance is breached, unless someone outside the team decides or acts |
| Not started | ○ Not started | Planned, no work yet |
| Complete | ✓ Complete | Finished and accepted |

If the organisation has its own definitions or tolerances, use those and note them in the header.

Each status states the measure behind it in one line: "▲ At risk: UAT start forecast 27 Jan against baseline 20 Jan; recovery depends on the vendor fix landing by 15 Jan." A status with no basis is an opinion and will not survive a steering committee question.

The overall status is the user's judgement call, not a formula. Propose one, give the basis, and point out where it is debatable (for example, schedule at risk but everything else on track). If the dimension statuses and the proposed overall status pull in different directions, say so. Do not soften a status to make the week look better, and do not escalate one without a fact behind it.

## Step 6: Write the record

Write the record as a markdown file named `status-<project>-<YYYY-MM-DD>.md`, using the week-ending date. Save it in the project's `status/` folder when there is one, so next week's run finds it; otherwise give the file to the user. Use this structure every time, in this order, so the reports that read it know where to look. Keep a section and write "None this period" when it is empty; a missing section looks like an oversight.

```markdown
# Status record: <project>, week ending <date>

Prepared by: <name>   Previous record: <date, or "none, first record">
Sources used: <each source with the date it was read or exported>
Status definitions: <default, or the organisation's>

## Headline
<One sentence: the overall status and the one thing that needs attention. Readable alone.>

## Status
| Dimension | Status | Basis | Change since last record |
Overall, Schedule, Scope, Budget, Resources, Risk

## Done this period
<By workstream or epic. Outcomes first, ticket IDs in brackets.>

## Planned next period
<By workstream or epic, with owner.>

## Milestones
| Milestone | Baseline | Forecast | Status | Change since last record |

## Risks
| ID | Risk | Rating | Owner | Response and next action | New / changed / unchanged |

## Issues
| ID | Issue | Raised | Owner | Next action and date | New / open / closed |

## Dependencies
| Dependency | Needed from | Owner on their side | Needed by | Status |

## Decisions
### Needed
| Decision | From whom | By when | What happens if it is late |
### Made this period
| Decision | Made by | Date |

## Actions
| Action | Owner | Due | Status |

## Budget
| Approved | Actual to date | Forecast at completion | Variance |
<Only from supplied figures. Otherwise one placeholder line.>

## What changed since last record
<The short list a reader who saw last week needs: dates moved, statuses changed, risks added or closed, decisions made.>

## Conflicts to resolve
<Each with both versions, their sources, and which one the record uses.>

## Open items
| Missing value | Needed for | Who to ask |
```

Rules for the content:

- Mark where each value came from when it is not obvious from the section: (stated) by the user, (tracker), (calculated) with the sum shown, or (estimate) with its assumptions and a range. A reader needs to know which numbers are measured and which are someone's view.
- Every risk, issue, action and dependency has exactly one named owner. Two owners means none. If no owner is known, the owner cell is a placeholder and the item goes in Open items.
- Report on the work, not on individuals. No per-person output or performance figures.
- State each fact once. If a slipped milestone is in Milestones, the Status basis refers to it rather than retelling it.
- Dates in full (18 Dec 2026). Australian English unless the user writes otherwise.
- Keep the user's own names for workstreams, systems, forums and people.

## Step 7: Check before handing over

Read the record as a steering committee member who will ask "how do you know?" at every line.

- Does the headline match the status table?
- Does every status have a basis, and every date and number a source?
- Is every item that was open last week either still listed or shown as closed?
- Does "What changed" account for every difference from last week's record?
- Are all placeholders listed in Open items?

Fix what fails, then deliver.

## Step 8: Hand over

Give the user the file and a short note, in this order:

1. The headline sentence.
2. Anything they need to confirm: the proposed overall status and each conflict.
3. The open items, grouped by the person to ask, each as a one or two line message they can send as is. Chasing these is usually the user's next half hour, so make it copy and paste.
4. One line offering the reports that can now be written from the record: steering committee pack, PMO weekly, stakeholder update.

When the user confirms or supplies missing values, update the record file rather than answering only in chat. The record is the source the reports read, so it has to be the thing that is right.

## Using the record

A report skill reading this record takes its facts from it and only from it. If a report needs something the record lacks, the fix is to add it to the record first, then write the report. That keeps every report for the week consistent with the others.
