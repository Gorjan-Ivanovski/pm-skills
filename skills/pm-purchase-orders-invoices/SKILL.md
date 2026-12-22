---
name: pm-purchase-orders-invoices
description: Handle the purchase order and invoice administration of a project, drafting purchase requests with their justification, checking invoices against purchase orders, contracts and delivery before approval, tracking what is outstanding and drafting the chasers. Use whenever the user needs to raise or extend a purchase order, submit, check or approve an invoice, find out why a vendor has not been paid, or keep track of project purchasing.
---

# PM purchase orders and invoices

Purchasing admin is small work that stalls projects when it slips: a vendor stops because a purchase order ran out, or an invoice sits unapproved. This skill prepares the paperwork, checks the numbers and keeps a list of what is waiting on whom.

Read `references/common.md` first. It covers the project file, the rules every output follows, the look and how to hand over.

**You prepare; the user submits and approves.** Do not submit a purchase request, approve an invoice, or make or authorise a payment. Do not store or repeat bank account or card numbers; if an invoice shows bank details that differ from earlier invoices from the same vendor, tell the user to verify them with the vendor by phone on a known number before anything is paid.

## What you need

- The organisation's purchasing process: the request form or system fields, approval limits, cost codes, required attachments (quotes, contract, sole-source justification), and typical lead times. Ask once and record it in `project.md`.
- The contract or statement of work behind each purchase.
- The budget line it draws on (`pm-budget-update`).
- For invoices: the invoice, the purchase order, and evidence of delivery (accepted deliverable, timesheets, milestone sign-off).

## Purchase requests

1. Confirm the need, the vendor, the amount and period, and the budget line with enough left in it.
2. Draft the request in the organisation's fields: description, vendor, amount, cost code, dates, business justification, contract reference, approver.
3. List the attachments required and which are missing.
4. For an extension or increase, state the original value, spend to date, the new value and why.
5. Give the user the text to submit, and note the date it is needed by to avoid a gap in supply.

## Invoice checks

For each invoice, check and report:

- Vendor, purchase order number and contract match
- The amount matches the contract rate, milestone or timesheets, with the arithmetic shown
- The work or deliverable has been received and accepted; say what evidence there is
- It has not been invoiced before
- Tax and expenses follow the contract
- The purchase order has enough remaining to cover it

Give a result for each: matches, or does not match with the exact difference, and a recommended action (approve, query the vendor, raise a purchase order increase). The decision is the user's.

## Tracking

Keep a purchasing register: PO number · vendor · description · value · invoiced to date · remaining · expiry · status; and for invoices: number · date · amount · PO · received · checked · approved · paid · days outstanding.

Each time, report: purchase orders that will run out within six weeks at the current rate, requests awaiting approval and with whom, invoices awaiting the user's action, and invoices approved and unpaid past terms.

## Chasing

Draft the messages: to an approver for a stuck request, to accounts payable for an unpaid approved invoice (with invoice and PO numbers and approval date), or to a vendor for a missing or incorrect invoice. Text ready to paste; do not send.

## Output

The request text, the invoice check results, the updated register as a workbook, and the chasers. Actual invoiced amounts feed the budget update.

## Watch for

- Work starting before a purchase order exists. Flag it; many organisations will not pay.
- Splitting a purchase to stay under an approval limit. Do not help with that; say so.
- Vendor commercial details in anything circulated beyond those who need them.
