---
title: Monthly Operations Reporting
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# Monthly Operations Reporting

This document describes the monthly operations report: what is in it, when it is sent and when a number needs attention.

## 1. Schedule and responsibilities

The Ops Analyst prepares one report for each calendar month. It is sent after the monthly late delivery check, so that most of the orders bought in that month have already been delivered.

| Step | Who does it | Deadline |
| --- | --- | --- |
| Monthly late delivery check | Ops Analyst | The 15th of the next month, or the next business day |
| Prepare the report | Ops Analyst | 3 business days after the check |
| Approve and send | Ops Manager | 2 business days after receiving it |

Example: the report for March 2018 uses the check on April 16, because April 15 is a Sunday. The draft is ready by April 19 and the report is sent by April 23.

The reports for March, June, September and December also contain the results of the quarterly seller review: the number of sellers rated Good, Watch, At risk and Not rated.

If a mistake changes a number by more than 1%, a corrected report is sent within 2 business days after the mistake is found. It says at the top what was changed. Smaller mistakes are corrected in the next report.

An assistant tool can prepare the draft, but the Ops Manager must approve it before it is sent.

## 2. What the report contains

| Part | Numbers |
| --- | --- |
| Orders | Orders placed, delivered orders, cancellation rate, unavailable rate |
| Sales | Revenue, average order value, top 5 product categories by revenue |
| Delivery | Late orders, late rate, average delivery time, 5 states with the highest late rate |
| Customers | Average review score, share of low reviews |
| Sellers | Active sellers, written notices, formal warnings, suspended sellers |
| Alerts | Every number that has passed an alert limit, with a short explanation |

Each number is shown next to the month before and the same month one year earlier. The change is shown as a percentage for orders and revenue. For numbers that are already percentages, the change is shown in percentage points. A late rate that goes from 5% to 7% has gone up by 2 percentage points, not by 40%.

The report starts with a summary of up to 5 sentences. It says what went well, what went badly and what the team will do next. The whole report should not be longer than 2 pages.

Seller names are not shown in the summary. They are listed only in the part about sellers, together with the policy step that applies to them.

## 3. Alert limits for the whole company

An alert is raised when a company number for the month passes one of these limits:

| Number | Target | Alert when |
| --- | --- | --- |
| Late rate | 5% or lower | Above 8% |
| Average review score | 4.0 or higher | Below 3.8 |
| Cancellation rate | 1% or lower | Above 2% |
| Unavailable rate | 1% or lower | Above 2% |
| Revenue | No fixed target | 10% or more below the month before |

These limits are for the whole company. They must not be used to judge a single seller. The limits for sellers are in the Late Delivery Escalation Policy and the Seller Performance Review Process, and the limit for a state is in the Shipping and Carrier Policy.

For each alert, the Ops Analyst writes 2 or 3 sentences about the likely cause and suggests one action. The Ops Manager decides on the action and names a person and a date for it.

If the same alert appears 3 months in a row, the Ops Manager holds a meeting about it within 10 business days, and the result is written in the next report.

A number between the target and the alert limit, such as a late rate of 6%, is shown in the report but needs no explanation.

## 4. Rules for correct numbers

Every number in the report follows the KPI Definitions. The most common mistakes are avoided with these rules:

- **Use the purchase date.** An order belongs to the month in which the customer bought it.
- **Leave out canceled and unavailable orders** in revenue, average order value, late rate and delivery time. Include them in the number of orders placed.
- **Do not add shipping to revenue.**
- **Do not average percentages.** Add up the late orders and the delivered orders first, and then divide.
- **Do not rank small groups.** In lists of states, leave out states with fewer than 20 delivered orders in the month. In lists of sellers by late rate, leave out sellers with fewer than 10 delivered orders in the period.
- **Say which period is covered.** Write "March 2018" or "January 1 to March 31, 2018", not "last month".

Orders that arrive after the report was sent can still change the late rate of that month a little. The report is not sent again for this reason. The next report shows the updated number in the column for the month before.

If a number is not available, the report says so. It is never replaced with an estimate. For example, the order database has no information about returns, stock levels or carriers. These numbers come from other sources and must be marked with their source.
