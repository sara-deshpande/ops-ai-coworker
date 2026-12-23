---
title: KPI Definitions
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# KPI Definitions

This document is the single source for how Doorstep counts things. Every other policy uses the definitions below. If another document seems to disagree with this one, this one wins.

## 1. Late, on time and overdue orders

Every order gets an estimated delivery date when the customer buys it. Doorstep compares that date with the day the customer actually received the order.

- **On time:** the order was delivered on or before the estimated delivery date.
- **Late:** the order was delivered at least 1 calendar day after the estimated delivery date.
- **Overdue:** the order has not been delivered yet and the estimated delivery date has passed.

Only the calendar day matters, not the hour. An order estimated for March 10 and delivered on March 10 at 11 PM is on time. The same order delivered on March 11 at 8 AM is late by 1 day.

An order that has not been delivered is neither late nor on time. An overdue order becomes a late order on the day it is delivered, and only then does it count in late order totals.

**Delay days** is the number of calendar days between the estimated date and the delivery date. A positive number means late, zero means delivered on the estimated day, and a negative number means early. For example, a delay of -4 means the order arrived 4 days early.

There is no grace period. An order that is 1 day late counts the same as an order that is 10 days late when late orders are counted.

## 2. Late rate

The late rate shows what share of delivered orders arrived late.

**Late rate = late orders / delivered orders x 100**, rounded to 1 decimal place.

Rules for counting:

- Only delivered orders are included. Orders still on the way are left out until they arrive.
- Canceled and unavailable orders are left out.
- An order belongs to the month and quarter in which the customer **bought** it, not the month in which it was delivered.
- If an order has items from more than one seller, it counts once for each seller in the order. If that order is late, it is a late order for every one of them.

Example: a seller has 120 delivered orders in a quarter and 14 of them were late. The late rate is 14 / 120 x 100 = 11.7%.

To get the late rate for several months, states or sellers together, add up all late orders, add up all delivered orders, and then divide. Do not average the separate percentages. A month with 10 orders and a month with 1,000 orders would then count equally, which gives the wrong answer.

The late rate target for each seller is 5% or lower. The limits that lead to a warning are in the Late Delivery Escalation Policy.

## 3. Active and inactive sellers

A seller is **active** if they had at least 1 order in the last 90 days. A seller with no orders in the last 90 days is **inactive**.

Rules for counting:

- The 90 days are calendar days, counted back from the date of the report.
- The date the customer bought the item is what counts, not the delivery date.
- Canceled and unavailable orders do not count. A seller whose only orders in the period were canceled is inactive.
- An order with items from more than one seller counts for each seller in it.

Example: for a report dated September 1, 2018, a seller is active if a customer bought from them on or after June 3, 2018.

Being inactive is not a penalty. It means the seller is left out of reports that cover active sellers and is not rated in the quarterly review. The seller becomes active again as soon as they receive a new order.

Inactive is also different from **suspended**. A suspended seller has been stopped from selling by Doorstep under the Suspension and Reinstatement Policy. A suspended seller can still count as active for up to 90 days after their last order, so reports on active sellers should show suspended sellers separately.

## 4. Revenue and order value

All amounts are in Brazilian reais (R$).

- **Revenue** is the sum of item prices. Shipping charges are not included.
- **Shipping charges**, also called freight, are reported on their own line and never added to revenue.
- **Payment total** is what the customer actually paid for the order. It normally includes shipping, so it is usually higher than revenue. Do not use it as revenue.
- **Average order value** is the average of the item totals per order, without shipping.

Canceled and unavailable orders are left out of revenue and average order value, because they never became real sales. Every other order status is included, even if the order has not been delivered yet.

Revenue belongs to the month in which the customer bought the item. An order bought on May 30 and delivered on June 8 is May revenue.

When an order has items from more than one seller, each seller is credited only with the price of their own items. The order then counts once in each seller's order count, so adding up the order counts of all sellers gives a number slightly higher than the real number of orders. For the total number of orders, count orders directly.

## 5. Delivery time and review score

**Delivery time** is the number of calendar days from the day the customer bought the order to the day they received it. An order bought on March 1 and received on March 11 has a delivery time of 10 days. Only delivered orders are included.

Delivery time and lateness are two different things. An order can take 25 days and still be on time, if the estimated date allowed for it. An order can also arrive in 5 days and be late, if the customer was promised 4.

**Review score** is the rating a customer gives an order, from 1 (very bad) to 5 (very good).

- If an order has more than one review, use the average of its scores.
- A seller's average review score is the average across all their reviewed orders, rounded to 2 decimal places.
- Orders without a review are left out. They do not count as zero.
- If an order has items from more than one seller, its score counts for every seller in the order.

The target for each seller is an average review score of 4.0 or higher. How the score affects a seller's rating is explained in the Seller Performance Review Process.
