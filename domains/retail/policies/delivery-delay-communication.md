---
title: Delivery Delay Communication Policy
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# Delivery Delay Communication Policy

This policy explains when and how Doorstep tells customers that their order is delayed. Customers should hear about a delay from us before they have to ask.

## 1. When a message is sent

Days are counted from the estimated delivery date, which is day 0. All days in this table are calendar days.

| Situation | Message | What the customer can do |
| --- | --- | --- |
| The estimated date has not passed, but the order is expected to be late | Early notice, within 1 business day of finding out | Wait, or cancel if it has not been shipped |
| Day 1: the order is overdue | First delay message | Wait, or cancel if it has not been shipped |
| Day 5: still not delivered | Update | Wait, or cancel if it has not been shipped |
| Day 10: still not delivered | Choice message | Wait, or cancel and get a full refund, even if it has been shipped |
| Day 16: still not delivered | Last message before the order is treated as lost | Ask to keep waiting for up to 15 more days |
| Day 20: still not delivered | Cancellation message | Nothing, a full refund is paid within 5 business days |

If a message is due on a day that is not a business day, it is sent on the last business day before it. The first delay message is the exception. It is sent on the next business day.

The messages stop as soon as the order is delivered or canceled. The customer gets only one message for each step, even if the order has items from more than one seller.

## 2. What a message must say

Every delay message must include:

- The order number and the products in it.
- The original estimated delivery date.
- The current status, in simple words.
- A new expected date, but only if the carrier has confirmed one.
- What the customer can do now, and until when.
- When they will hear from us next.

If there is no confirmed new date, the message says so openly. It must not include a guess. A second broken promise is worse than no promise.

The message must **not**:

- Blame the seller, the carrier or the customer.
- Share information about other orders or other customers.
- Offer a voucher or a refund that these policies do not allow.
- Use technical words such as SLA, overdue status or escalation.

Example of a first delay message:

> Hello Ana, your order 4821 (one desk lamp) was due on June 10 and has not arrived yet. We are sorry about this. The carrier has the package but has not confirmed a new date. You do not need to do anything. We will write to you again by June 15. If the order has not arrived by June 20, you can cancel it and get all your money back.

## 3. Who writes, approves and sends the messages

The Ops Analyst is responsible for delay messages. A message can be drafted by a person or by an assistant tool, but **a person must read and approve every message before it is sent**.

The person who approves it checks:

1. The order number, name and dates are correct.
2. The order has not been delivered in the meantime.
3. The message follows the rules in section 2.

If a problem affects **100 or more orders** at the same time, such as a strike or a flood, one common message can be used. The Ops Manager approves it once for the whole group. After that, it can be sent to every affected customer without checking each one. The order number and dates are still filled in for each customer.

Messages are sent by email from Doorstep, not from the seller. The seller gets a copy so that they can give the same answer if the customer writes to them. Sellers must not send their own delay messages with a different date.

If a customer replies to a delay message, the reply is answered within 1 business day. If they complain that the order has not arrived, it is handled as a High priority complaint under the Complaints and Low Reviews Policy.

## 4. After a late order arrives

When a late order is delivered, the customer gets an apology message within 2 business days. If the order was very late, they also get a voucher:

| Delay days | What the customer gets |
| --- | --- |
| 1 to 6 | Apology message |
| 7 or more | Apology message and a voucher of R$20 |

The voucher is sent without the customer having to ask for it. It is valid for 12 months and is paid by Doorstep. It counts as the one goodwill voucher allowed for the order. If the customer has already been given a goodwill voucher of R$20 or more for this order, they do not get another one.

Orders that were canceled because of the delay get a full refund and no voucher, because they were never delivered.

A customer who received their order late has the same right to return it as anyone else, within 30 calendar days after delivery.

The messages and vouchers do not change how the delay is counted. The order is a late order for every seller in it, under the KPI Definitions. The steps toward the seller are described in the Late Delivery Escalation Policy, and the voucher is never charged to them.
