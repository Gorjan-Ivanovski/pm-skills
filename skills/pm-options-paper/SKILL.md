---
name: pm-options-paper
description: Write an options paper or decision paper for an IT project, comparing options against stated criteria and ending in a recommendation a sponsor or steering committee can approve. Use whenever the user needs to put a choice in front of a decision-maker, asks for an options paper, decision paper, recommendation paper, briefing note or exception report, or says a decision is needed on scope, vendor, approach, date or budget, even if they only describe the dilemma.
---

# PM options paper

Turn a choice into a paper someone can decide from: the decision sought, the options compared on the same criteria, a recommendation, and what happens if nobody decides.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The decision, who makes it and by when.
- The options, including the option of doing nothing or holding course. If the user gives only one, ask for or propose the alternatives; a paper with one option is a request, not an options paper.
- For each option, what is known about cost, time, scope, risk and who it affects. Take these from the status record, schedule, budget and estimates. Do not estimate them yourself.
- Who has been consulted and what they said.

## Steps

1. **Fix the question.** Write the decision as one question that can be answered yes or with an option letter. Confirm it with the user before going further; a paper that answers the wrong question is wasted.
2. **Set the criteria before scoring.** Usually: date impact, cost, scope, risk, effect on customers or users, reversibility, fit with strategy. Add benefits if they differ. Drop any criterion where every option scores the same.
3. **Fill the comparison.** One row per criterion, one column per option, a few words per cell with the number and its basis. Mark unknowns as DATA NEEDED; do not smooth them over.
4. **Recommend.** State one option and the two or three reasons that decide it. If the evidence does not separate the options, say so and name what would. The recommendation is the user's call: propose it and let them change it.
5. **Write the paper** in prose, not bullets, apart from the comparison table. Two to four pages.
6. **Offer the slide.** If the decision is going to a steering committee, offer the one-slide version through `pm-steerco-pack`.

## Structure

1. **Decision sought.** One sentence: the question, the decision-maker, the date.
2. **Recommendation.** "That the Steering Committee approves option B..." with an Approved / Not approved / Noted line for the record.
3. **Background.** The situation and what has changed, in half a page at most.
4. **Options.** A short paragraph on each, then the comparison table.
5. **Why the recommended option.** Consequences, risks and how they are handled, dependencies.
6. **If no decision is made.** What happens by default, and when.
7. **Consultation.** Who agrees, who does not, and why.
8. **Next steps.** What happens after approval, with owners and dates.
9. **Decision record.** Decision, decider, date, conditions. Left blank for the meeting.

The same structure serves as a PRINCE2 exception report: the background is the tolerance that will be breached.

## Watch for

- An option written so it cannot win. Each option gets its honest best case.
- Costs without a basis. Every figure says where it came from.
- A recommendation that the comparison table does not support. If they disagree, fix one of them.
