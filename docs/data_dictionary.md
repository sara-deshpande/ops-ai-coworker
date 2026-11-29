# Olist Data Dictionary

This file describes the Olist e-commerce dataset used by Ops AI Coworker.
It covers every table, every column, and how the tables connect.
The agent uses this file to understand the data before it writes SQL.

## Source

- Dataset: Brazilian E-Commerce Public Dataset by Olist (Kaggle)
- Period: orders from 2016 to 2018
- Files: 9 CSV files, stored in data/raw/ (not committed to git)

## How to read this file

Each table section has:

- File: the CSV file name
- Rows: number of rows in the file
- Primary key: the column (or columns) that make each row unique
- Columns: one row per column with its type, missing count, meaning, and an example
- Notes: quirks to know before using the table

Types are what pandas reads from the CSV. Dates are stored as text in the CSV.

## Tables at a glance

| Table | File | Rows | One row is |
|---|---|---|---|
| orders | olist_orders_dataset.csv | 99,441 | One order placed by a customer |
| order_items | olist_order_items_dataset.csv | 112,650 | |
| customers | olist_customers_dataset.csv | 99,441 | |
| sellers | olist_sellers_dataset.csv | 3,095 | |
| products | olist_products_dataset.csv | 32,951 | |
| product_category_name_translation | product_category_name_translation.csv | 71 | |
| order_payments | olist_order_payments_dataset.csv | 103,886 | |
| order_reviews | olist_order_reviews_dataset.csv | 99,224 | |
| geolocation | olist_geolocation_dataset.csv | 1,000,163 | |

## orders

- File: olist_orders_dataset.csv
- Rows: 99,441
- Primary key: order_id
- One row is: one order placed by a customer

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| order_id | text | 0 | Unique ID of the order. Used to join to order_items, order_payments and order_reviews. | e481f51cbdc54678b7cc49136f2d6af7 |
| customer_id | text | 0 | ID of the customer record for this order. Joins to customers.customer_id. | 9ef432eb6251297304e76186b10a928d |
| order_status | text | 0 | Current stage of the order. See status values below. | delivered |
| order_purchase_timestamp | date and time (stored as text) | 0 | When the customer placed the order. | 2017-10-02 10:56:33 |
| order_approved_at | date and time (stored as text) | 160 | When the payment was approved. | 2017-10-02 11:07:15 |
| order_delivered_carrier_date | date and time (stored as text) | 1,783 | When the seller handed the package to the shipping company. | 2017-10-04 19:55:00 |
| order_delivered_customer_date | date and time (stored as text) | 2,965 | When the customer received the package. | 2017-10-10 21:25:13 |
| order_estimated_delivery_date | date (stored as text) | 0 | Delivery date promised to the customer at purchase. The time part is always 00:00:00. | 2017-10-18 00:00:00 |

Status values (number of orders):

| order_status | Orders | Meaning |
|---|---|---|
| delivered | 96,478 | Customer received the order |
| shipped | 1,107 | Handed to the carrier, not yet received |
| canceled | 625 | Order was canceled |
| unavailable | 609 | Product could not be supplied |
| invoiced | 314 | Invoice issued, not yet shipped |
| processing | 301 | Being prepared by the seller |
| created | 5 | Order created, payment not yet approved |
| approved | 2 | Payment approved, not yet invoiced |

Notes:

- customer_id is not a person. Olist creates a new customer_id for every order. To count real people or repeat buyers, join to customers and use customer_unique_id.
- A missing date usually means the order never reached that stage (for example, a canceled order has no delivery date).
- An order is late when order_delivered_customer_date is after order_estimated_delivery_date.
- Purchase dates run from 2016-09-04 to 2018-10-17.
- Dates are text in the CSV. Convert them to dates before comparing or doing math with them.

## order_items

## customers

## sellers

## products

## product_category_name_translation

## order_payments

## order_reviews

## geolocation

## How the tables connect