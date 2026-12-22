---
name: pm-resource-plan
description: Build a project resource plan showing which roles are needed, how much and when, set against who is available, with gaps, over-allocation, cost and the requests needed to secure people. Use whenever the user needs a resource plan, staffing plan, capacity view or team profile, has to request people or justify headcount for a business case, or wants to know whether the team can deliver the schedule.
---

# PM resource plan

Who is needed, how much, and when, set against who is actually available. The gaps between the two are what the user has to go and solve.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The schedule or delivery plan, so demand follows the work.
- Estimates by role or skill (`pm-estimation`).
- The people: named team members and vendors, their role, allocation to this project, start and end dates, known leave. Ask the user; do not infer allocation.
- Rates or a rate card if the plan is to be costed, and how the organisation counts a day or an FTE.
- How people are requested: the resourcing process, lead times, who approves.

## Steps

1. **Work out demand by role by period** (week or month) from the schedule and estimates: effort needed, converted to FTE. Include the roles that are forgotten: test, business analysis, change and training, security, architecture, subject matter experts from the business, release and environment support.
2. **Set out supply** in the same shape: each person's available days by period, at their real allocation, less leave and public holidays.
3. **Compare.** For each role and period, show the gap or surplus. Flag anyone allocated above their stated availability across this and other work the user has told you about.
4. **Find the fragile points:** roles held by one person, key people who are part-time, skills available only from a vendor, onboarding lead times that are longer than the gap allows.
5. **Offer options for each gap**: move work, add or extend people, use a vendor, reduce scope. With the lead time and cost of each. The choice is the user's.
6. **Cost it** if rates are supplied: by role by period, split internal and external, with the total and what it assumes.
7. **Draft the requests:** for each role to be secured, a short request in the organisation's form: role, skills, allocation, dates, why, and the effect of not getting it.
8. **Record the assumptions**, and pass the fragile points to `pm-risk-register`.

## Output

- **Resource plan workbook** (Excel): a demand sheet (role by period, FTE), a supply sheet (person by period, days), a gap sheet, and a cost sheet if costed. Live formulas.
- **One-page view:** team profile over time as stacked FTE by role, with gaps marked.
- **Gap list:** role, period, size, options, lead time.
- **Resource requests** as text ready to submit.

Report on roles and allocation. Do not include judgements about individuals' performance.

## Watch for

- Named people shown at 100% when they also run something else.
- Ramp-up ignored. New people are not productive on day one; state the assumption used.
- Business people's time left out. Testing and sign-off need them, and they are usually the scarcest.
- Personal details. Leave dates are enough; the reason is not needed.
