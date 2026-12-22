# PM skills for Claude and ChatGPT

36 skills for running IT projects, installed together as one plugin or one at a time. Each folder under `skills/` is one skill, and the same files work in both apps.

By Gorjan Ivanovski, Senior IT Project and Program Manager, Brisbane.

## Install in Claude

Turn on "Code execution and file creation" in Claude under Settings > Capabilities first. On a Team or Enterprise plan, an administrator may control which skills you can add.

- **Claude app, from this repository:** Customize > Plugins > Add > Add marketplace > Add from a repository, then enter `Gorjan-Ivanovski/pm-skills` and install `pm-skills`.
- **Claude Code:** run `claude plugin marketplace add Gorjan-Ivanovski/pm-skills`, then `claude plugin install pm-skills@pm-skills`.
- **One skill at a time:** download it from the [AI skills page](https://gorjan-personal-website-production.up.railway.app/tools/skills), or zip a folder from `skills/`, and upload it.

## Install in ChatGPT

OpenAI lists skills as available on Business, Enterprise, Healthcare and Edu plans. A workspace administrator may control uploads.

- **One skill at a time:** download it from the [AI skills page](https://gorjan-personal-website-production.up.railway.app/tools/skills), then in ChatGPT choose Plugins > Skills > Add > Upload from your computer. ChatGPT scans a skill before you can use it. Type `@` in a chat to pick it.
- **All 36 together:** download the ChatGPT plugin from the same page, then choose Plugins > Add ZIP file. Some workspaces only let an administrator do this.
- **Codex CLI:** run `codex plugin marketplace add Gorjan-Ivanovski/pm-skills`.

## How they fit together

- **One folder holds your work.** Create a folder called `PM Company Profiles` and share it with the assistant. Where the app cannot share a folder, attach the project file and last output instead. Each company gets a subfolder for its templates and brand files; each project gets a subfolder for its project file, status records, packs, documents and registers.
- **One project file per project.** The first skill to meet a new project runs a short setup: it checks what is connected, shows a checklist of sources, asks the few things it cannot look up, and saves `project.md`. After that no skill asks again.
- **One status record per week.** `pm-status-capture` gathers the week's facts once. The steering committee pack, PMO report and stakeholder update are all written from it, so they agree.
- **One look.** Documents and decks use the default design, or a company's own template and brand once its profile has been confirmed.

## The skills

| Family | Skill | What it produces |
| --- | --- | --- |
| Shared | pm-status-capture | The weekly status record every report is written from |
| Governance reporting | pm-steerco-pack | Steering committee deck, default look or company template |
| | pm-options-paper | Options or decision paper with a recommendation |
| | pm-pmo-weekly-report | One-page PMO report and field values for the PMO tool |
| | pm-stakeholder-update | Short update email, tailored by audience |
| | pm-tricky-email | Drafts for difficult emails and escalations |
| Risks, issues, dependencies, change | pm-risk-register | Risk register with ratings, responses and movement |
| | pm-issue-log | Issue log tracked to closure |
| | pm-dependency-tracker | Dependencies with owners both sides and agreement state |
| | pm-change-request | Change request with impact on every baseline |
| Meetings and follow-up | pm-meeting-minutes | Minutes with decisions and owned actions |
| | pm-action-chaser | Chase list by person and the nudge messages |
| Start-up and planning | pm-project-setup | Project file, board design, cadence, ways of working |
| | pm-requirements-capture | Numbered, prioritised requirements with sources |
| | pm-estimation | Estimation session pack and consolidated estimates with ranges |
| | pm-business-case | Business case document or pack with financial summary |
| | pm-schedule | Schedule, plan on a page, what moved and why |
| | pm-delivery-plan | Epics across sprints to go-live, with capacity |
| | pm-resource-plan | Demand against supply by role, gaps and requests |
| | pm-kickoff-pack | Kickoff deck |
| | pm-onboarding-brief | Brief and first-week plan for a new joiner |
| Release and closure | pm-run-sheet | Go-live run sheet with checkpoints and rollback |
| | pm-cab-pack | Change advisory board submission and pack |
| | pm-closure-report | Closure report, handover register, lessons |
| Commercials | pm-budget-update | Updated budget, forecast, variance and movement |
| | pm-statement-of-work | SOW draft, or a review of one received |
| | pm-contract-review | Obligations, dates, money and points for legal |
| | pm-purchase-orders-invoices | Purchase requests, invoice checks, chasers |
| Change management | pm-change-brief-pack | Impact assessment, briefing pack, communications plan |
| | pm-training-handover | Training plan and material, or a handover brief |
| Agile ceremonies | pm-standup-prep | One-minute stand-up brief from the board |
| | pm-backlog-refinement | Readiness review, proposed story fixes, session agenda |
| | pm-sprint-planning | Capacity, draft and final sprint plan |
| | pm-sprint-report | Sprint report with velocity, scope change and forecast |
| | pm-retrospective | Session plan, themed write-up, owned actions |
| | pm-jira-updater | Proposed tracker changes, applied after approval |

## What every skill will and will not do

- It will not invent dates, figures, names or owners. Gaps are marked `DATA NEEDED` and listed for you with who to ask.
- It will not send emails, submit forms, approve invoices or change tickets until you have seen the exact content and agreed.
- Contract and statement of work reviews are from a delivery point of view and are not legal advice.

## State of testing, 22 December 2026

- **ChatGPT:** the files follow the format OpenAI publishes. They have not yet been installed or run in ChatGPT, and the skills that build Word, Excel and PowerPoint files depend on what ChatGPT can run in your workspace.
- `pm-steerco-pack`: the deck builder has been run and rendered in the default look and inside a stand-in company template. Not yet run with a real corporate template or opened in PowerPoint itself.
- `pm-status-capture` and the other 34 skills: written and format-checked, not yet run on a real project. Expect to adjust them after first use.

## Honest limits

These are one practitioner's skills. They are free, they come with no warranty, and you remain responsible for what you send. They are aligned with PRINCE2, the PMBOK Guide and Scrum and are not endorsed by any of them, or by Anthropic or OpenAI.

## Licence

[MIT](LICENSE). You can use, change and share these skills, including at work, as long as you keep the copyright notice.
