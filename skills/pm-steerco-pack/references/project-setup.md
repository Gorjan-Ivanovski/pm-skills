# Project setup: asked once, then remembered

Each project has a small project file, `project.md`, recording where its facts live, who the forum is and which tolerances apply. With it, a weekly run goes straight to work. Without it, run the setup below once. The `pm-status-capture` skill uses the same file and the same setup, so whichever skill meets a new project first creates it.

## Where it lives

```
PM Company Profiles/
  <Company>/
    templates/  profile.json  proof/      the company's look (see company-profiles.md)
    projects/
      <Project>/
        project.md     where each source lives, forum, tolerances, distribution
        status/        one status record per week
        packs/         reports built from them
```

Look for the PM folder among the folders available in this session, then for the project. If `project.md` exists, read it and ask no setup questions.

## First-run setup

1. **Folder.** If no PM folder is available, say so and tell the user the one thing to do: create a folder named `PM Company Profiles` and share it with this chat, or name an existing folder to use. If the session can request access to a folder on the user's computer, make that request for that one folder, with the reason. If the user would rather not use a folder, carry on and give them `project.md` as a file to keep and attach next time.

2. **Check what can be reached now.** Before asking anything, look: which connections are live (issue tracker, documents, email, calendar), what files are attached, what is already in the project folder, and whether the company has a confirmed profile. Do not read email or chat content at this stage; only note whether it is available.

3. **Show one checklist.** List every source below as found (and where), missing, or unknown. For each missing one give the single action that fixes it: connect a named service, attach a file or drop it in the project folder, or mark it "not used on this project". Name only the connections this project needs. If the session has a way to suggest a connection to the user, use it for those. Ask whether email and chat should be searched each week; the default is no.

   | Source | Used for |
   | --- | --- |
   | Issue tracker (Jira or other) | Progress, blockers, sprint, planned work |
   | Meeting notes and transcripts | Decisions, actions, new risks, date changes |
   | Schedule or plan | Milestones: baseline and forecast |
   | Risk and issue register | Top risks and issues, movement |
   | Budget tracker | Approved, actual, forecast |
   | Dependency log and change register | Dependencies, change requests |
   | Last pack and last status record | What changed since |
   | Company templates and brand files | The pack's look |
   | Email and chat (optional) | Escalations, approvals |

4. **Ask what cannot be looked up**, together in one message, with choices where the session supports them:
   - The forum's name and how often it meets, and when packs are due before it
   - Sponsor and committee roles, and who the pack goes to
   - The classification label
   - The company, for its template
   - The status tolerances. Offer the defaults and say they should be agreed with the committee:

   | Dimension | On track | At risk | Off track |
   | --- | --- | --- | --- |
   | Schedule | Key milestones within 5 working days of baseline | 6 to 10 working days late | More than 10 working days late |
   | Scope | All committed features in plan | A committed feature will miss go-live without an approved change | More than 10% of features will miss go-live |
   | Budget | Forecast within 5% of approved budget | 5% to 10% over | More than 10% over |
   | Resources | All key roles filled | A key role vacant up to 4 weeks, with cover | Vacant more than 4 weeks, or no cover |
   | Risk | No High items open | High items open, each with a response | A High item with no agreed response |

5. **Write `project.md`** and confirm in three lines: what is connected, what is still missing, and what happens each time from now on.

Do not block on a missing source. Record it as missing, carry on, and show the gap as DATA NEEDED in the pack.

## project.md

```markdown
# Project: Online Booking Platform
Company: Acme    Forum: Steering Committee, monthly, pre-read 3 working days before    Classification: Acme Internal
Sponsor: Chief Customer Officer    Reports go to: Steering Committee distribution list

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
(the agreed table, or "defaults, not yet agreed with the committee")

## Notes
Set up 17 Dec 2026. Anything a later run needs: naming quirks, who owns which source.
```

## Later runs

Read `project.md` and go to each source where it says. If a source has moved or access has lapsed, ask about that one source and correct its line. Save each pack in `packs/`. Keep the file short enough for the user to read at a glance; it is theirs.
