---
title: Shipping and Carrier Policy
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# Shipping and Carrier Policy

This policy covers the journey of a package from the seller to the customer, and how Doorstep follows up with the carriers that transport it.

## 1. Dates and handover

Two dates are set for every order when the customer buys it:

- **Shipping limit date:** the last day for the seller to hand the package to the carrier.
- **Estimated delivery date:** the day promised to the customer.

The estimated delivery date is based on the seller's address, the customer's address, and the weight and size of the package. Once the customer has paid, neither date can be changed. If a delay is expected, the customer gets an early notice under the Delivery Delay Communication Policy, but the original date stays on the order and is used to decide if it was late.

Sellers must use a carrier approved by Doorstep. They hand over the package on or before the shipping limit date and enter the tracking number on the same day. The handover counts from the first scan by the carrier, not from the moment the label is printed.

The customer pays the shipping charge shown at checkout. If the real cost is higher because the seller entered the wrong weight or size, the seller pays the difference. The customer is never asked to pay more after buying.

An order with items from more than one seller is sent in separate packages. The order counts as delivered when the last package arrives.

## 2. Failed deliveries and lost packages

The carrier tries to deliver a package up to **3 times**, on different business days. After the third failed attempt, it is kept at a pickup point for 7 calendar days. If the customer does not collect it, it goes back to the seller. The order is then canceled and the customer gets a refund, as for a refused package in the Order Cancellation Policy.

If the address is wrong because of a mistake by the customer, they can correct it once, before the third attempt. The estimated delivery date does not change.

A package is treated as **lost** if it has not been delivered 20 calendar days after the estimated delivery date, unless the customer has chosen to keep waiting. The customer gets a full refund from Doorstep.

The seller then makes a claim to the carrier:

| Step | Who does it | Deadline |
| --- | --- | --- |
| Send the claim with the tracking number and invoice | Seller | 5 business days after the order is canceled as lost |
| Answer the claim | Carrier | 15 business days after the claim |
| Pay the item price to the seller | Carrier | 10 business days after accepting |

If the carrier refuses or does not answer, the seller tells the Ops Analyst, who contacts the carrier for them. Damaged packages follow the same steps, but the claim must include photos.

## 3. Carrier performance

Carriers are followed up separately from sellers. The target for each carrier is that **95% or more** of packages reach the customer within the number of days agreed for the route. The days are counted from the handover, so a seller who ships late does not make the carrier's result worse.

Every month, each carrier sends Doorstep a report with its results. The Ops Analyst reviews it together with the causes that sellers gave in their replies to written notices.

| Result in a calendar month | What Doorstep does | Who approves |
| --- | --- | --- |
| 95% or more on time | Nothing | - |
| 90% to 94.9% on time | Asks the carrier for the cause, reply within 5 business days | Ops Analyst |
| Below 90% on time | Asks for an improvement plan within 10 business days | Ops Manager |
| Below 90% for 3 months in a row | Stops using the carrier for new packages | Ops Manager |

A carrier that has been stopped can be used again after 90 calendar days, if it shows what has changed.

The order database does not say which carrier transported an order. Questions about a specific carrier can only be answered from the monthly carrier reports. Poor results by a carrier do not remove late orders from a seller's record.

## 4. Problems in one state

Late deliveries are often linked to where the customer lives, for example because of long distances or damaged roads. Doorstep therefore checks the late rate for each customer state every month, on the same day as the monthly late delivery check.

A **state alert** is raised when both of these are true for a state in one calendar month:

- The late rate is above 15%.
- There were at least 20 delivered orders.

States with fewer than 20 delivered orders are left out, because a few late orders would change the percentage too much.

When there is a state alert, the Ops Analyst does the following within 5 business days:

1. Checks whether the late orders come from many sellers or only a few.
2. Asks the carriers serving that state for the cause.
3. Suggests to the Ops Manager whether the estimated delivery dates for that state should be made longer.

If there is an alert for the same state 2 months in a row, new orders to that state get **3 extra calendar days** in their estimated delivery date. The Ops Manager approves this. The extra days are removed after 2 months in a row without an alert. Orders that were already placed keep their original date.
