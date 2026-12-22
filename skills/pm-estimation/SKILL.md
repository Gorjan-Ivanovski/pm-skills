---
name: pm-estimation
description: Prepare and run estimation for an IT project, building the pack for estimation sessions and consolidating the team's estimates into totals with ranges, assumptions and confidence that a timeline, resource plan and business case can be built on. Use whenever the user needs estimates gathered or consolidated, is planning estimation or sizing sessions, has a spreadsheet of estimates to make sense of, or needs effort and cost figures for a plan or business case.
---

# PM estimation

The team estimates; this skill prepares what they estimate from, and turns what they say into numbers with a stated basis and range.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

**You do not produce estimates.** Effort and cost figures come from the people who will do the work, or from the vendor. Your part is the structure, the arithmetic and the honesty about uncertainty.

## What you need

- The requirements or scope to be estimated (from `pm-requirements-capture` or the backlog).
- Who estimates each part, and in what unit: days, story points, or cost.
- Rates or a rate card if effort is to be costed.
- Any reference points: actuals from similar past work, team velocity, vendor quotes.

## Steps

### Before the session

1. **Break the scope into estimable pieces**: by epic or deliverable, then by component or workstream. A piece too vague to estimate is split or marked as needing discovery.
2. **Build the session pack:** for each piece, what is in and out, the acceptance criteria, known constraints, and the questions the estimators will ask. Add the things that are forgotten: environments, data migration, testing, security review, documentation, training, deployment, hypercare, project management.
3. **Choose the method with the user.** Three-point estimates (best, likely, worst) per piece for a business case; relative sizing for a backlog; analogy to past work where there are actuals. Agree it before the session.

### After the session

4. **Record exactly what was said:** each estimate, who gave it, the assumptions spoken, and what was excluded.
5. **Consolidate.** For three-point estimates use (best + 4 × likely + worst) ÷ 6 per piece and show the range as well as the total. Do not add up best cases, and do not present a single number without its range.
6. **Add what sits outside the pieces**, each as a visible line with its basis, never hidden in padding: project management, testing, contingency. Contingency is set by the uncertainty in the estimates and the organisation's policy; state the rule used.
7. **State confidence.** Early estimates are commonly wide (for example minus 25% to plus 75% before design). Say which stage this is and what would narrow the range.
8. **Cross-check** against any reference point and say where they differ and why.
9. **List the assumptions**, each with who owns it and what happens to the number if it is wrong. The largest are risks: pass them to `pm-risk-register`.

## Output

- **Session pack** (Word or slides) before the session.
- **Estimate workbook** (Excel): one row per piece with best, likely, worst, expected, estimator, assumptions, exclusions; a summary sheet by epic and by role; cost if rates are given; an assumptions sheet. Formulas live, so the user can change an input.
- **One-page summary:** the expected total, the range, confidence, top assumptions, what is excluded.

These feed `pm-schedule`, `pm-resource-plan` and `pm-business-case`.

## Watch for

- Estimates given under pressure to hit a number. Record what the estimators said; the gap to the budget is a decision for the sponsor, shown openly.
- Pieces nobody estimated. Show them as DATA NEEDED, not zero.
- Precision that is not there. Round to what the method supports.
