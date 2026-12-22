---
name: pm-action-chaser
description: Chase open actions and follow-ups across a project by gathering what is outstanding from minutes, registers, the tracker and the status record, grouping it by person and drafting a short, specific nudge for each. Use whenever the user wants to follow up with people, chase actions, check where things are up to, send reminders or clear overdue items, even if they only say "who do I need to chase this week".
---

# PM action chaser

Following up is most of the job and the part that slips. This skill finds everything owed to the project, groups it by person and writes the messages.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

## What you need

- The sources of open items: meeting minutes and their action lists, the risk and issue registers (next actions), the dependency tracker (confirmations owed), the status record (open items and DATA NEEDED markers), the tracker (stale or overdue tickets), decisions awaited.
- People and roles from `project.md`, and how each person prefers to be reached if the user has said.
- What has already been chased and when, from the last chase list.

## Steps

1. **Gather** every open item with an owner other than the user, from all sources. Note for each: what is owed, to whom, due date, where it was agreed, and how many times it has been chased.
2. **Check before chasing.** Where the tracker or a document shows the thing is already done, mark it done and do not chase. Nothing irritates people faster than a reminder for finished work.
3. **Group by person**, most overdue or most blocking first. One message per person, covering all their items; not one message per item.
4. **Draft each message.** Two to five lines. Name the item, where it was agreed and the date, say what is waiting on it, and ask one clear question: "Is 12 January still good?" or "Can you send me X by Thursday?" Offer help where the user can give it. First nudge is light; third is direct and says what will happen next.
5. **Decide what escalates.** An item chased twice with no reply, or one now blocking a milestone, is listed for the user with the suggested next step: a call, the person's lead, or the status report. Escalation is the user's decision.
6. **List what the user owes others**, separately. They will want to clear their own before chasing.

## Output

- **Chase list:** a table of person, item, due, days overdue, times chased, blocking what.
- **Messages:** one per person as text ready to paste, with the channel suggested (chat for quick items, email for anything needing a record).
- **Escalate:** items for the user to decide on.
- **Yours to do:** the user's own open actions.

Save the chase list so next week's run knows what was already sent. Do not send any message.

## Watch for

- Tone. These go out under the user's name to people they need to keep working with. Specific and friendly beats formal and vague.
- Chasing a senior person the same way as a team member. Shorter, with the decision framed and the consequence stated.
- Items with no owner. They cannot be chased; list them for the user to assign.
