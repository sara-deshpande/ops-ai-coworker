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
| orders | olist_orders_dataset.csv | 99,441 | |
| order_items | olist_order_items_dataset.csv | 112,650 | |
| customers | olist_customers_dataset.csv | 99,441 | |
| sellers | olist_sellers_dataset.csv | 3,095 | |
| products | olist_products_dataset.csv | 32,951 | |
| product_category_name_translation | product_category_name_translation.csv | 71 | |
| order_payments | olist_order_payments_dataset.csv | 103,886 | |
| order_reviews | olist_order_reviews_dataset.csv | 99,224 | |
| geolocation | olist_geolocation_dataset.csv | 1,000,163 | |

## orders

## order_items

## customers

## sellers

## products

## product_category_name_translation

## order_payments

## order_reviews

## geolocation

## How the tables connect