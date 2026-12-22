---
name: pm-requirements-capture
description: Turn workshop notes, interviews, emails and existing documents into a structured, numbered set of requirements with priorities, acceptance criteria, sources and open questions, ready for estimation and a business case. Use whenever the user has run or is planning requirements workshops, has raw notes about what a system or change must do, needs a requirements list, user stories or a traceability matrix, or says scope needs pinning down.
---

# PM requirements capture

Estimates, plans and business cases all rest on the requirements. This skill turns scattered input into a set that can be estimated, challenged and traced.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The raw material: workshop notes or transcripts, interview notes, emails, process maps, the current system's documentation, regulations or policies that apply.
- The objective the project serves, so requirements can be tested against it.
- Who the stakeholder groups are and who can decide priority.
- The form the organisation wants: a requirements specification, user stories in the tracker, or both.

## Steps

1. **Extract** every statement of need from the material. Keep the source of each: who said it, in which session.
2. **Sort by kind:** business requirements (the outcome wanted), functional (what the solution does), non-functional (performance, security, availability, accessibility, data, compliance), transition (migration, training, cutover), and constraints (dates, budget, technology, policy). Non-functional and transition requirements are the ones most often missing; if the material has none, say so and list the questions to ask.
3. **Write each one so it can be tested.** One need per requirement. Say who needs what and why. Replace "fast", "easy", "user-friendly" and "robust" with a measure, or mark it as an open question for the stakeholder. If stories are wanted: "As a [role], I need [capability] so that [outcome]", with acceptance criteria as given/when/then or a checklist.
4. **Separate need from solution.** "The system shall use Okta" is a design choice unless it is a stated constraint. Record the underlying need and note the suggested solution beside it.
5. **Find the gaps and clashes.** Requirements that contradict each other, duplicate each other, or have no stakeholder behind them. Roles and process steps nobody covered. List each as an open question with who can answer.
6. **Prioritise with the decision-maker**, not for them. Offer Must, Should, Could, Won't for this release, and record who set each. If everything is a Must, say that the list has not been prioritised.
7. **Number and trace.** Stable IDs by area (for example SEC-01). Each requirement links back to its source and forward to the objective it serves.

## Output

- **Requirements register** (Excel): ID · Area · Type · Requirement · Rationale · Priority · Set by · Acceptance criteria · Source · Status (Draft, Confirmed, Changed, Dropped) · Open question · Linked objective
- **Summary document:** scope in and out, counts by type and priority, assumptions, the open questions grouped by who must answer, and what was not covered.
- If wanted, stories ready to create in the tracker through `pm-jira-updater`.

## Watch for

- Writing requirements nobody stated because they seem obvious. Raise them as questions.
- Treating the loudest stakeholder's wishes as the set. Show which groups each area came from, and which groups have not been heard.
- Scope growing in the capture. New asks after sign-off go through `pm-change-request`.
