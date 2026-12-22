# Writing rules for the steerco pack

Readers of steering committee packs complain about the same things: green status that hides trouble, decisions buried at the back, lists of activity instead of outcomes, no sense of what changed, and numbers with no basis. Each rule here answers one of those.

## Titles

- Every slide title is a full sentence stating the conclusion, not a topic label. "Forecast cost is $4.33m, 3.1% over budget and inside the 5% tolerance", not "Budget update".
- At most two lines: aim for under 110 characters, never over 140.
- Read the titles in order with nothing else. If they do not tell the story, fix the titles before the slides.
- Choose one phrase in each title as the focus (`title_focus`): the number, date or thing the slide is about. The same thing is highlighted in the exhibit.
- The small label above the title (`eyebrow`) names the section in a few words: "Schedule", "Decision 1 of 2 · Steering Committee · Due 22 Dec 2026".

## The headline

The cover headline and the summary title follow one pattern: status, why with one number, and the ask with a date.

> At risk: go-live is forecast 10 working days late. One scope decision by 22 December holds the 1 March date.

Use only the fixed status words: On track, At risk, Off track, Not started, Complete. Do not soften with "slightly", "broadly" or "amber-green".

## Decisions

A decision slide lets someone choose without asking a question. Each one has:

- A title that states the recommendation.
- An options table: options as columns, the things that differ as rows, the recommended column marked. Always include the option of doing nothing or holding course.
- Rows that matter to the decision-maker, in this order when they apply: date impact, cost, budget status, contingency used, scope, customer or user impact, main risk. Add benefits impact or who was consulted when they differ between options. Leave out rows where every option is the same.
- A short "why" for the recommendation.
- A deadline block: what happens, and when, if no decision is made. This is what turns a discussion into a decision.

Keep table cells to a few words (about 30 characters in a four-column table) so each row stays on one line and options can be compared by scanning across.

## Status

- Set each dimension from the tolerance table, then write the basis in under 60 characters: the measure and its number. "Go-live forecast 15 Mar, 10 working days late."
- Show the trend against the last pack: "↓ was On track", "→ no change", "↑ improving".
- Overall status is the worst dimension. If the user overrides it, add the reason to the summary slide's `changed` list or note.
- Delivery confidence is a separate, forward-looking view on five points: Green, Amber-Green, Amber, Amber-Red, Red. It is the user's judgement; propose it and let them set it.
- Take the tolerances from the project file. If none have been agreed, use the defaults in `project-setup.md`, say they are defaults in the appendix source line, and tell the user they should be agreed with the committee.

## Content

- Outcomes before activity. "Build completed on 4 December", not "continued build activities".
- Give every number its unit and every forecast its basis, in the source line or beside it.
- State each fact once at each level. The summary may restate a finding from a later slide in fewer words; no exhibit appears twice.
- Top five risks and issues, not the register. Say how many there are in total.
- Every risk, issue, action and dependency has one named owner (a role is fine).
- Dates as "17 Dec 2026" in tables and "17 December 2026" in sentences. Australian English unless the profile says otherwise.
- Plain words. No "leverage", "synergy" or "going forward".

## Length limits that keep text in its box

| Element | Limit |
| --- | --- |
| Slide title | 140 characters |
| Cover headline | 130 characters |
| Status tile basis | 60 characters |
| Hero figure value | 8 characters ("10 days", "+3.1%") |
| Hero figure note | 22 characters |
| KPI tile note | 55 characters |
| Milestone label | 18 characters ("+8 days, 28 Jan") |
| Callout or note | 230 characters |
| Deadline block text | 120 characters |
| Rows in one table | 7 on a decision slide, 5 on a risk slide |

When something does not fit, cut words or move detail to the appendix. Do not shrink the type.
