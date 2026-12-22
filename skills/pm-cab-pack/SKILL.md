---
name: pm-cab-pack
description: Prepare the pack and submission for a change advisory board to approve a production release, covering what is changing, why, the risk and impact assessment, testing evidence, the implementation and rollback plan, and communications. Use whenever the user needs CAB approval, a change advisory board pack or presentation, a production change record or request for change for a release, or is getting a go-live through change management.
---

# PM CAB pack

A change board is asking three things: what could this break, how do you know it works, and how do you get back if it does not. The pack answers those quickly and with evidence.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

This is approval to change a production system. A change to the project's own scope, time or budget goes through `pm-change-request`.

## What you need

- The organisation's change process: the form or tool fields, change types (standard, normal, emergency), lead times, risk scoring method, the board's schedule, and what evidence it expects. Ask for the form and a past approved submission. Use their fields and their risk matrix.
- The run sheet with rollback (`pm-run-sheet`).
- Testing evidence: what was tested, results, open defects by severity, sign-offs.
- What is affected: systems, integrations, users, customers, other changes in the same window.
- Approvals already held: security, architecture, business owner, service owner.

## Steps

1. **Describe the change** in two sentences a board member outside the project can follow, and state the business reason and what happens if it does not go ahead in this window.
2. **Assess impact:** who and what is affected during the window (outage, degraded service) and afterwards (changed behaviour). State outage duration and who has been told.
3. **Assess risk using their matrix.** Give likelihood and impact with the reasoning, and the factors that raise it: first time this type of change, data migration, no tested rollback, peak period, many teams. Do not score low to get through; boards notice, and a wrong score costs the next submission.
4. **Summarise testing** with numbers: cases run and passed, open defects by severity with why each is acceptable, performance and security results, who signed off. Link the evidence.
5. **Summarise implementation** from the run sheet: window, key steps, checkpoints, who decides, verification.
6. **Summarise rollback:** trigger criteria, steps, duration, the deadline for starting it, and whether it has been tested.
7. **Check for conflicts:** other changes in the window, freezes, business events.
8. **List communications and support:** who is told when, hypercare, how incidents are raised.
9. **Prepare the presenter:** the questions the board is likely to ask, with answers, especially on the weakest point. Tell the user what that weakest point is.

## Output

- **The submission:** field values for the organisation's change form or tool, in its order, ready to enter. The user submits it.
- **The pack**, when the board takes a presentation, five to eight slides built as described under packs in `references/common.md`:
  1. What is changing and why, with the window
  2. Impact: who and what, outage, communications
  3. Risk rating and what drives it
  4. Testing evidence and open defects
  5. Implementation plan on one page
  6. Rollback plan and deadline
  7. Readiness: approvals held, support in place
  8. Approval sought
- **Likely questions and answers** for the presenter.

## Watch for

- Open high-severity defects presented as acceptable without a reason and an owner.
- "Rollback: restore from backup" with no duration and no test.
- Lead time. If the submission date has passed for the wanted window, say so first.
