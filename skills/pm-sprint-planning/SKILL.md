---
name: pm-sprint-planning
description: Prepare and capture sprint planning, working out real capacity, proposing a sprint goal and candidate scope from the ready backlog, checking the commitment against capacity and dependencies, and writing up the agreed sprint plan to share. Use whenever the user is about to run sprint planning, needs capacity calculated, wants a draft sprint plan or goal, has just finished planning and needs it written up and shared, or wants to know whether a sprint is over-committed.
---

# PM sprint planning

Planning has one question: what can this team really finish in this sprint that moves the project forward. This skill prepares the numbers and the candidates, the team decides in the session, and the result is written up.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- Sprint dates and length, public holidays in it.
- Who is in the team and their availability: leave, part-time allocation, other commitments, training. Ask; do not assume full availability.
- Velocity from the last three to five sprints, with what was committed and what was completed.
- The ready backlog in priority order (`pm-backlog-refinement`).
- Carry-over: what was not finished last sprint and why.
- What the delivery plan expects from this sprint (`pm-delivery-plan`), and dependencies landing in it.

## Before the session

1. **Capacity.** Working days in the sprint × people, less leave, holidays and other allocations, less time for meetings and support (commonly 20%; use the team's own figure if known). Show the sum. Compare with the average of recent sprints and use the lower as the planning figure; say which and why.
2. **Carry-over first.** Unfinished work is re-estimated for what remains and takes capacity before anything new. If the same items keep carrying over, say so.
3. **Propose a sprint goal:** one sentence about an outcome, taken from what the plan needs next. Not a list of tickets.
4. **Draw the candidate scope** from the top of the ready backlog up to the planning figure, then mark a stretch line beyond it. Items not ready are listed separately with what they lack.
5. **Check the draft:**
   - Total against capacity, overall and by skill where the team is specialised (a sprint can be under capacity overall and still impossible for the one tester)
   - Dependencies due this sprint: agreed or not
   - Anything too large to finish in the sprint
   - Work with no room for review and testing at the end
   - The riskiest assumption in the plan, named
6. **Prepare the session pack:** goal, capacity, candidates, the checks, and the questions for the team.

## After the session

7. **Write up what the team agreed**, which may differ from the draft: the goal as worded by the team, committed items with owners where the team assigns them, stretch items, what was deliberately left out and why, risks and dependencies accepted, and the capacity it was based on.
8. **Check the commitment once more** against capacity and flag over-commitment to the user plainly. The team's decision stands; the record shows the numbers.
9. **Prepare tracker updates** (sprint assignment, estimates, goal) for `pm-jira-updater`, and the message sharing the plan.

## Output

- **Capacity sheet:** person or role, available days, the reductions, total, with the sum shown. For the user and team, not for wider circulation.
- **Sprint plan** on one page: sprint number and dates · goal · capacity and planning figure · committed items (ID, summary, size, epic) · stretch · carried over · dependencies and risks · what this sprint contributes to the delivery plan.
- **Share message:** goal and headline scope in a few lines, for stakeholders.

## Watch for

- Planning to the best sprint ever. Use the average and the real availability.
- A goal that is "finish the sprint backlog". It should mean something to a stakeholder.
- Capacity shown per named person in anything that goes beyond the team. Report by role or in total.
- Squeezing in scope because the delivery plan needs it. If it does not fit, the plan has a problem to raise, not the team.
