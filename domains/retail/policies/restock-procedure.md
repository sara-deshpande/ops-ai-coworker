---
title: Restock Procedure
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# Restock Procedure

This procedure explains how Doorstep asks a seller to add more stock of a product that is about to run out.

## 1. How restocking works at Doorstep

Sellers own and store their products. Doorstep has no warehouse and does not buy stock. A **restock request** is therefore a message that asks a seller to add more units of a product to their own stock, so that customers can keep buying it.

A restock request is a recommendation based on sales. It is not a purchase order. Doorstep does not pay for the units and does not promise that they will be sold. The seller decides whether to accept.

Restock requests are useful because the operations team can see sales trends early, across the whole platform. A seller with many products may not notice that one of them will sell out next week.

Each request is for one product from one seller. If a seller has three products running low, three requests are needed. This keeps the approval limit clear and makes each answer easy to follow up.

Restock requests are sent only to active sellers. They are not sent to:

- Suspended sellers, because their listings are hidden.
- Inactive sellers, meaning those with no orders in the last 90 days.
- Sellers who have told Doorstep about a planned closure, until they open again.

## 2. When to restock and how many units

A product needs a restock request when its stock will last **less than 14 days**. This limit is called the restock threshold.

The numbers are worked out like this:

1. **Average daily sales** = units sold in the last 30 days / 30.
2. **Days of stock left** = units in stock / average daily sales.
3. If the days of stock left are below 14, a request is needed.
4. **Units to request** = average daily sales x 45, minus the units in stock. Round up to a whole number.

The goal is to have enough stock for 45 days after the restock.

Example: a product sold 240 units in the last 30 days, and there are 80 units in stock.

- Average daily sales: 240 / 30 = 8 units.
- Days of stock left: 80 / 8 = 10 days. This is below 14, so a request is needed.
- Units to request: 8 x 45 - 80 = 280 units.

Units from canceled and unavailable orders are not counted as sold.

No request is made for a product that sold fewer than 10 units in the last 30 days. Its sales are too low to give a reliable average. The seller manages the stock of these products without a request.

## 3. Approval limits

Every restock request must be approved by a person before it is sent to the seller. The number of units decides who approves it:

| Units in the request | Who approves |
| --- | --- |
| 1 to 500 | Ops Analyst |
| 501 or more | Ops Manager |

A request for exactly 500 units can be approved by the Ops Analyst. A request for 501 units needs the Ops Manager.

The person who approves can approve the request as it is, change the number of units, or reject it. If the change takes the number above 500, the Ops Manager must approve it. The reason for a change or a rejection is written on the request.

A large request must not be split into smaller ones to stay under the limit. All requests for the same product and seller within 7 calendar days are added together, and the total decides who approves.

The approver decides within 2 business days. A request that has waited for more than 5 business days is closed, because the sales numbers behind it are out of date. The Ops Analyst then works out the numbers again and makes a new request if it is still needed.

## 4. After the request is sent

The approved request is emailed to the seller. It includes the product, the units in stock, the average daily sales, the days of stock left and the number of units suggested.

| Step | Who does it | Deadline |
| --- | --- | --- |
| Accept, accept in part or decline | Seller | 2 business days after the request |
| Add the units and update the stock quantity | Seller | 5 business days after accepting |
| Check that the stock was updated | Ops Analyst | 2 business days after the seller's deadline |

A seller can accept fewer units than suggested, or decline, without giving a reason. This has no effect on their rating and never leads to a notice or a warning. If a seller declines, no new request is sent for the same product for 30 calendar days.

A seller who does not reply in time gets one reminder. If there is no answer within 2 more business days, the request is closed and marked as not answered.

If the product sells out before the new stock arrives, the seller must set the quantity to zero. Selling items that are not in stock leads to unavailable orders and refunds, and is the main thing this procedure is meant to prevent.
