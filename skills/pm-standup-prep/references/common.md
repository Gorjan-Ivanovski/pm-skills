# Shared conventions for the PM skills

Every skill whose name starts with `pm-` follows these conventions, so their outputs agree with each other and the user is asked for things once.

## The project file

Each project has a `project.md` that records where its facts live, who the forum is, who reports go to, the classification label and the status tolerances. It sits in the user's PM folder:

```
PM Company Profiles/
  <Company>/
    templates/  profile.json  proof/     the company's look
    projects/
      <Project>/
        project.md
        status/      weekly status records
        packs/       decks
        docs/        papers, plans, reports, briefs
        registers/   risk, issue, dependency, action and decision registers
        meetings/    minutes
```

At the start of any task: look for the PM folder among the folders available in this session, then for the project, and read `project.md`. If it exists, ask no setup questions.

If it does not exist, set the project up once before the task. The full procedure is in the `pm-status-capture` and `pm-steerco-pack` skills; in short:

1. If no PM folder is available, tell the user the one thing to do: create a folder named `PM Company Profiles` and share it with the chat, or name a folder to use. If the session can request access to a folder on the user's computer, request that one folder with the reason. If they would rather not use a folder, carry on and give them files to keep.
2. Check what can be reached now (issue tracker, documents, email, calendar, attached files) before asking anything.
3. Show one checklist of sources as found, missing or unknown, with the single action that fixes each gap. Name only the connections this project needs. Email and chat are searched only if the user says so.
4. Ask, in one message, what cannot be looked up: forum and cadence, sponsor and key roles, who reports go to, classification, company, tolerances.
5. Write `project.md` and say in three lines what is connected, what is missing and what happens from now on.

Never block on a missing source. Record it as missing and carry on.

Save each output in the matching project subfolder when there is one, and give the user the file either way. Read last period's version of the same output first when one exists: most PM documents are updates, and what changed is the part people read.

## When something is not available

These skills run in more than one assistant, and what each can reach differs by app, plan and workspace. Check before relying on any of these:

- **No shared folder.** Ask the user to attach `project.md` and the last version of the output, or to paste them. At the end give back the updated files to keep and attach next time. Never say a file was saved to a folder unless it was.
- **Cannot run code, or a library is missing.** Say so in one line, then give the same content in the reply: tables for registers, slide titles and content for a deck, headed text for a document. Never say a file was made when it was not.
- **Another `pm-` skill is named but not installed.** Do that step from what you have, and tell the user which skill would do it more fully.
- **A connection is missing.** Ask for an export or a paste instead.

## Rules every output follows

- **Nothing invented.** No date, figure, estimate, name, owner or percentage that a source did not supply. A missing value is written `DATA NEEDED: <what, and who is likely to have it>`, and every such marker is listed for the user at hand-over.
- **Say where a value came from** when it is not obvious: stated by the user, from the tracker, calculated (show the sum), or an estimate (show assumptions and a range).
- **One named owner** for every risk, issue, action, dependency and decision. A role is fine. Two owners means none.
- **Status is a shape and a word**, never colour alone: ● On track, ▲ At risk, ■ Off track, ○ Not started, ✓ Complete. Use only those words. Each status states the measure behind it and is set against the tolerances in `project.md`.
- **Lead with the point.** A reporting document opens with one sentence giving the status and the one thing that needs attention. A reference document (plan, register, charter) opens with a one-line purpose and keeps plain label headings.
- **Outcomes before activity.** "Build completed on 4 December", not "continued build activities".
- **Report on the work, not on individuals.** No per-person output or performance figures.
- **The user's words.** Keep their names for workstreams, systems, forums and people. Australian English unless the company profile says otherwise. Dates as 17 Dec 2026 in tables and 17 December 2026 in sentences.
- **Nothing leaves without a yes.** Draft emails, tickets, purchase requests and messages; do not send, submit or write to another system until the user has seen the exact content and agreed. Reading is fine; changing is not.

## The look

If the project's company has a confirmed `profile.json`, use it: its template files, colours, fonts, classification label and tone rules. If the user supplies the organisation's own template for a document (a business case, change request or closure report form), fill that template and keep its headings; the rules above still apply inside it.

Otherwise use the default look:

| Element | Default |
| --- | --- |
| Fonts | Georgia for titles, headline sentences and big figures; Arial for everything else |
| Text colours | Ink 1A2433; secondary text 5B6775 |
| Bands and headers | Navy 1F3A5F with white text |
| Focus | One accent, blue 2563EB, used once per page on what the headline names; pale fill E8EFFD for a highlighted cell |
| Panels and rules | Panel F3F5F8; table rules D5DAE1 |
| Status colours | Green 15803D, amber D97706, red B91C1C, always with shape and word |
| Tables | Header row bold on the panel tint, light horizontal rules, no vertical rules, numbers right-aligned, units in headers, no empty cells |
| Documents | A4, body 10.5 pt, page one a summary that reads alone, header with project and document name, footer with classification, version and page number |

Formats, unless the user or the organisation's template says otherwise:

- **Papers, plans, briefs and reports:** a Word document, built with the document skill available in the session.
- **Registers and trackers:** an Excel workbook, built with the spreadsheet skill: one row per item with an ID, frozen header, filters, dropdowns for status and rating, one sheet per register.
- **Packs:** a PowerPoint deck. If the `pm-steerco-pack` skill is installed (in the pm-skills plugin it is the folder beside this skill, `../pm-steerco-pack/`) and its files can be read and run, build with its `scripts/build_deck.py` and the slide types in its `references/pack-spec.md` (points, table, two_tables, decision, schedule, budget, summary), passing the company profile when there is one. Otherwise build with the presentation skill and follow the same design.
- **Emails and messages:** plain text in the reply, ready to paste.

## Handing over

Give the file, then a short note in this order: the headline; what the user must confirm or decide; every DATA NEEDED marker grouped by who to ask, each as a line they can send; and one next step. Do not recap the steps you took.
