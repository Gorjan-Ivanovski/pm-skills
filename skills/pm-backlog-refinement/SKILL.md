---
name: pm-backlog-refinement
description: Prepare and run a backlog refinement session, reviewing the backlog for items that are unclear, too large, stale, duplicated or missing acceptance criteria, and producing an agenda plus sharpened stories ready for sprint planning. Use whenever the user is planning a refinement or grooming session, says the backlog is a mess or not ready, wants stories written, split or given acceptance criteria, or has not had time to refine before sprint planning.
---

# PM backlog refinement

Sprint planning goes badly when the backlog is not ready. This skill does the preparation the user rarely has time for: it reads the backlog, finds what is not ready, proposes fixes, and gives the session a short list to settle.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The backlog, ordered, with at least the next two sprints' worth: from the tracker connection, an export or a paste.
- The delivery plan or roadmap, so priority follows what is due next (`pm-delivery-plan`).
- The team's definition of ready, if it has one. Default: a clear outcome, acceptance criteria, small enough for one sprint, dependencies known, estimated.
- Velocity or capacity, to know how much needs to be ready.
- Who the product owner is. Priority and scope are theirs to decide.

## Steps

1. **Work out how much must be ready:** roughly two sprints of work at the team's velocity. Focus on the top of the backlog down to that line.
2. **Check each item against the definition of ready** and sort into: ready; nearly ready (one thing missing); not ready (unclear, too large, blocked); should not be here (duplicate, obsolete, done elsewhere).
3. **Propose the fix for each:**
   - *Unclear:* rewrite as who needs what and why, from the item's own content and linked requirements. Where the intent cannot be told, write the question for the product owner instead of guessing.
   - *No acceptance criteria:* draft them as checkable statements or given/when/then, marked as proposed.
   - *Too large:* propose a split along a real seam: by user step, by rule, by data set, happy path before exceptions. Each part must be worth delivering by itself.
   - *Dependency:* name it, and add it to the dependency tracker if it is on another team.
   - *Stale* (untouched for months): ask whether it is still wanted.
   - *Duplicates:* show the pair and suggest which to keep.
4. **Check the order** against the plan: anything due soon that is far down, anything at the top that nothing depends on yet. Suggest; the product owner decides.
5. **Find what is missing.** Work the plan needs in the next two sprints that has no backlog item: test, migration, environments, documentation.
6. **Build the session agenda:** items that need the team's discussion, in priority order, each with the specific question to settle and a time box. Items that only need the product owner's answer are listed for them beforehand, to keep the session short.
7. **After the session**, from the user's notes: record decisions, final wording, estimates given by the team and new questions. Prepare the ticket updates for `pm-jira-updater`.

## Output

- **Readiness summary:** how much is ready against how much is needed, in the team's unit.
- **Proposed changes**, item by item: current text, proposed text or split, what is still open. Marked as proposals until the product owner and team agree.
- **Questions for the product owner** before the session.
- **Session agenda** with time boxes.
- **After:** the agreed updates, ready to apply.

## Watch for

- Estimating for the team. Sizes come from the people doing the work.
- Inventing acceptance criteria that change the scope. Drafts say what the item already implies; anything more is a question.
- Rewriting the whole backlog. Only the next two sprints need to be ready.
- Applying changes to the tracker before they are agreed.
