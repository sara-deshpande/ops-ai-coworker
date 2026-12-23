---
title: Late Delivery Escalation Policy
version: 1.0
effective_date: 2018-01-01
owner: Ops Manager
---

# Late Delivery Escalation Policy

This policy says what Doorstep does when a seller's orders arrive late. There are three steps: a written notice, a formal warning and a 30-day suspension.

## 1. Overview of the three steps

| Step | What triggers it | What happens | Who approves |
| --- | --- | --- | --- |
| 1. Written notice | 3 or more late orders in a calendar month | The seller explains the cause | Ops Analyst |
| 2. Formal warning | More than 10 late orders in a calendar quarter **and** a late rate above 10% in that quarter | The seller sends an improvement plan | Ops Manager |
| 3. Suspension | Formal warnings in 2 quarters in a row | The seller cannot sell for 30 calendar days | Ops Manager |

"Late" and "late rate" are used exactly as defined in the KPI Definitions. An order belongs to the month and quarter in which the customer bought it. Orders with items from more than one seller count for each seller.

Late orders are checked on the 15th of each month for the month before. The quarterly check takes place on January 15, April 15, July 15 and October 15 for the quarter that just ended. If the 15th is not a business day, the check moves to the next business day.

Some orders arrive after the check. If one of them takes a seller past a limit, the notice or warning is sent at that point, and its deadline runs from the day the limit was passed.

A seller does not need to receive a written notice before a formal warning. Each step depends only on its own trigger.

## 2. Step 1: Written notice

A seller with **3 or more late orders in a calendar month** gets a written notice. The size of the seller does not matter. The notice is an early signal, so that problems are found before they grow.

What happens:

1. The Ops Analyst sends the notice by email within 2 business days of the check.
2. The notice lists each late order, its estimated delivery date, its delivery date and the number of delay days.
3. The seller replies within 5 business days with the cause of the delays and what they will change.

A seller gets at most one written notice per calendar month, however many orders were late. The count starts again at zero each month. Two late orders in March and two in April do not lead to a notice.

A written notice is not a penalty. It does not affect the seller's listings or their rating, and it does not count as a formal warning. Several notices in a row do not turn into a formal warning either.

If the seller does not reply within 5 business days, the Ops Analyst sends one reminder. If there is still no reply 2 business days later, the Ops Analyst tells the Ops Manager, who contacts the seller directly.

## 3. Step 2: Formal warning

A seller gets a formal warning when **both** of these are true for the same calendar quarter:

- They had more than 10 late orders, so 11 or more.
- Their late rate was above 10%.

Both conditions are needed so that the rule is fair to sellers of every size:

| Late orders | Delivered orders | Late rate | Formal warning? |
| --- | --- | --- | --- |
| 14 | 120 | 11.7% | Yes, both limits passed |
| 14 | 300 | 4.7% | No, the late rate is not above 10% |
| 4 | 20 | 20.0% | No, there are not more than 10 late orders |
| 10 | 80 | 12.5% | No, exactly 10 is not more than 10 |

What happens:

1. The Ops Analyst prepares the warning with the seller's numbers for the quarter.
2. The Ops Manager approves it. No formal warning is sent without this approval.
3. The warning is sent by email within 3 business days of the check.
4. The seller sends an improvement plan within 10 business days. It must name the cause, the changes they will make and the date each change starts.

A seller with a formal warning is rated At risk in the quarterly review. If no improvement plan arrives in time, the Ops Manager contacts the seller directly. A missing plan does not lead to a suspension by itself.

## 4. Step 3: Suspension

A seller who gets formal warnings in **2 calendar quarters in a row** is suspended for **30 calendar days**.

Example: a seller gets a formal warning for the first quarter and another for the second quarter. They are suspended after the July 15 check. If the warnings were for the first and third quarters, with none for the second, there is no suspension, because the quarters are not in a row.

What happens:

1. The Ops Manager approves the suspension. It is never automatic.
2. The seller is told by email at least 2 business days before the suspension starts.
3. The seller's listings are hidden for 30 calendar days and no new orders can be placed.
4. The seller must still ship every order received before the suspension, on the normal deadlines.

A quarter without a formal warning breaks the chain. The next formal warning then counts as the first one again.

After a suspension, the seller must meet the conditions in the Suspension and Reinstatement Policy before they can sell again. The two warnings that led to the suspension are then used up and are not counted toward another suspension.

## 5. Carrier delays and appeals

Late orders count against the seller **whatever the cause**, including delays by the carrier, bad weather and strikes. Sellers cannot appeal a late order on the grounds that the carrier was slow.

The same applies to orders with items from more than one seller. If the order arrives late, it is a late order for every seller in it, even if only one of them shipped late.

There are three reasons for this rule:

- The customer was promised a date by Doorstep and does not care who caused the delay.
- Every seller is measured in the same way, so results can be compared.
- The limits already leave room for occasional problems. A single bad week with a carrier rarely causes more than 10 late orders and a late rate above 10% in the same quarter.

Sellers should still name the carrier as the cause in their reply to a written notice if that is what happened. The late orders stay on the seller's record, but the operations team uses the information to spot carriers and routes that cause repeated problems. How carriers are followed up is covered in the Shipping and Carrier Policy.
