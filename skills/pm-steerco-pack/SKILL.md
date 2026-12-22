---
name: pm-steerco-pack
description: Build a steering committee pack as a PowerPoint deck from a project's weekly status, in a decision-first layout with status set against tolerances, either in the default look or inside a named company's own template and brand. Use whenever the user asks for a steerco pack, steering committee deck or paper, governance or sponsor pack, board update on a project, or says "for this company, create the steerco" or drops PowerPoint or Word templates or brand guidelines to be used for project reports, even if they do not say "steering committee".
---

# PM steerco pack

Turn one week's status record into a steering committee pack that a sponsor can decide from in five minutes. The pack is a .pptx built by a script from a spec you write, so the layout is the same every time and your effort goes into the content.

The pack exists to get decisions made and to tell the truth about status. Everything below serves those two things.

## What you need before you start

0. **The project file.** Each project has a `project.md` saying where its facts live, who the forum is and which tolerances apply. If it exists, read it and ask no setup questions. If it does not, run the one-time setup in `references/project-setup.md` first: it checks which connections and files are available, shows the user one checklist of what is found and what is missing, asks for the folder and the few facts that cannot be looked up, and saves the answers so no later run has to ask again.
1. **A status record** for the period (the output of `pm-status-capture`). If there is none, build one first with that skill, or gather the same facts directly. Every fact in the pack comes from the record. If the pack needs something the record lacks, add it to the record first.
2. **The decisions** the committee is being asked to make, with options. If the user has not said, ask. A pack with no decision is a status report; say so and still build it, with a "For noting" slide in place of the decision slides.
3. **The company**, so the right look is used (next section).

## Which look: company profiles

The user keeps one folder of company profiles, usually called `PM Company Profiles`, with one subfolder per company:

```
PM Company Profiles/
  <Company name>/
    templates/        PowerPoint and Word templates, brand guideline PDFs, logos (dropped in by the user)
    profile.json      written by the intake below; the user confirms it once
    proof/            a sample pack in this company's look
    projects/
      <Project>/      project.md, weekly status records, packs built from them
```

When the user names a company ("for Acme, create the steerco pack"):

- Find the profiles folder among the folders and files available in this session. If it is not there, follow the folder step in `references/project-setup.md`: tell the user the one thing to do, and request access to that one folder if the session can. Do not guess a path.
- If `<Company>/profile.json` exists with `"confirmed": true`, use it.
- If the company folder has templates but no confirmed profile, run the intake in `references/company-profiles.md` first, show the proof, and get the user's confirmation. This happens once per company.
- If there is no folder for that company, or the user names no company, use the default look and say so in one line.

Never edit or overwrite the user's template files. Work on copies; write only `profile.json` and `proof/` into the company folder.

## Workflow

### 1. Agree the storyline before building

Draft the pack as titles only and show them to the user: the cover headline, then one sentence per slide. Each title is a full sentence that states the conclusion, so the titles read in order tell the whole story. Include the status you propose and each decision with its recommendation.

Wait for the user's agreement or edits. This is the cheapest point to change direction, and the overall status and the recommendations are the user's calls, not yours.

### 2. Write the spec

Write a JSON spec following `references/pack-spec.md`. Read `references/writing-rules.md` before writing any slide text; it holds the title formula, the status rules and the length limits that keep text inside its boxes. `assets/example-spec.json` is a complete worked example.

The standard order, which puts the asks before the evidence:

1. Cover, carrying the status and the headline
2. One slide per decision (up to three), each an options table
3. Executive summary: status band, five dimension tiles, what changed
4. Schedule: baseline against forecast
5. Budget
6. Top risks and issues
7. Dependencies and change requests
8. Next period and actions
9. Appendix: the tolerances each status was set against

Drop a slide only when it has nothing to say this period, and add scope, benefits or resources slides only when that dimension is At risk or worse.

### 3. Build

```bash
python scripts/build_deck.py spec.json "Steerco pack - <project> - <date>.pptx"
python scripts/build_deck.py spec.json out.pptx --profile "<profiles folder>/<Company>/profile.json"
```

The script stops with a list of problems if a slide has no title or source line, a decision has no deadline block, or a pack marked final still contains DATA NEEDED markers. Fix the spec; do not bypass the checks.

The script needs Python and `python-pptx`. If code cannot run here, or the library is missing and cannot be installed, say so in one line. Then build the deck with whatever presentation tool the app has, following the same order, titles and blocks; if there is none, give the pack in the reply slide by slide, with the tables. Never say a deck was made when it was not.

### 4. Look at it

```bash
python scripts/render_check.py out.pptx
```

This renders every slide to an image and prints contact sheet paths. Open them and check each slide: no text running past its box or into the footer, tables not colliding with the block below, the focus colour on exactly the thing the title names. Fix overflow by shortening the words in the spec, not by shrinking type. If rendering is not possible in this environment, say so when you deliver so the user knows to check in PowerPoint.

### 5. Deliver

Save the pack in the project's `packs/` folder when there is one. Give the user the .pptx and a short note: the headline; anything they must confirm (status, recommendations, any conflict you resolved); every DATA NEEDED marker and who to ask; and for a company pack, anything that differs from their template. Offer the PDF and a cover email for the distribution list. Do not send anything to anyone yourself unless asked.

## Rules that do not bend

These hold in every look, including a company template that would otherwise prevent them. If a template conflicts with one, keep the rule, record the conflict in the profile notes and tell the user.

- **Nothing invented.** No date, figure, name, owner or percentage that is not in the status record. A missing value is shown as `DATA NEEDED: <what, from whom>`.
- **Status is never colour alone.** Always a shape and a word; colour is the third signal. Keep a company's status colours if it has them, and keep the shapes and words too.
- **Status follows the tolerances.** Each dimension's status comes from the tolerance table in the appendix. Overall status equals the worst dimension unless the user overrides it, and then the reason is printed on the summary slide.
- **Every decision carries a recommendation, a deadline and what happens with no decision.**
- **Every slide has a source line**, and every forecast says what it is based on.
- **One focus per slide.** The accent colour marks the phrase in the title that matters and the matching part of the exhibit, and nothing else.
- **Report on the work, not on individuals.**

## Files in this skill

| File | Read it when |
| --- | --- |
| `references/writing-rules.md` | Before writing any slide text |
| `references/pack-spec.md` | When writing the spec JSON |
| `references/project-setup.md` | The first time a project is seen, or when a source has moved |
| `references/company-profiles.md` | When a company is named, or templates or brand guidelines are supplied |
| `assets/example-spec.json` | As a model spec, and as the content of a company proof |
| `scripts/build_deck.py` | Builds the .pptx |
| `scripts/extract_template.py` | Reads a company's templates into a draft profile |
| `scripts/render_check.py` | Renders a deck to images for checking |

The scripts need `python-pptx`. Rendering needs LibreOffice and `pdftoppm`.
