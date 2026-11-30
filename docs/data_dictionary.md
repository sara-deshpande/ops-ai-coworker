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
- One row is: what a single row in the table represents
- Columns: one row per column with its type, missing count, meaning, and an example
- Notes: quirks to know before using the table

Types are what pandas reads from the CSV. Dates are stored as text in the CSV.

## Tables at a glance

| Table | File | Rows | One row is |
|---|---|---|---|
| orders | olist_orders_dataset.csv | 99,441 | One order placed by a customer |
| order_items | olist_order_items_dataset.csv | 112,650 | One item inside an order |
| customers | olist_customers_dataset.csv | 99,441 | One customer record for one order |
| sellers | olist_sellers_dataset.csv | 3,095 | One seller on the Olist marketplace |
| products | olist_products_dataset.csv | 32,951 | One product listed for sale |
| product_category_name_translation | product_category_name_translation.csv | 71 | One category name in Portuguese and English |
| order_payments | olist_order_payments_dataset.csv | 103,886 | One payment part for an order |
| order_reviews | olist_order_reviews_dataset.csv | 99,224 | One customer review linked to an order |
| geolocation | olist_geolocation_dataset.csv | 1,000,163 | One map point for a zip code prefix |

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

- File: olist_order_items_dataset.csv
- Rows: 112,650
- Primary key: order_id + order_item_id (the two together)
- One row is: one item inside an order

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| order_id | text | 0 | The order this item belongs to. Joins to orders.order_id. | 00010242fe8c5a6d1ba2dd792cb16214 |
| order_item_id | whole number | 0 | Position of the item inside its order: 1, 2, 3 and so on. It is not a unique ID by itself. | 1 |
| product_id | text | 0 | The product sold. Joins to products.product_id. | 4244733e06e7ecb4970a6e2683c13e61 |
| seller_id | text | 0 | The seller who sold this item. Joins to sellers.seller_id. | 48436dade18ac8b2bce089ec2a041202 |
| shipping_limit_date | date and time (stored as text) | 0 | Deadline for the seller to hand this item to the shipping company. | 2017-09-19 09:45:35 |
| price | decimal number | 0 | Price of this one item, in Brazilian reais (BRL). Does not include shipping. | 58.9 |
| freight_value | decimal number | 0 | Shipping cost charged for this item, in BRL. If an order has several items, the order's shipping is split across them. | 13.29 |

Notes:

- Quantity is not a column. Buying 2 of the same product creates 2 rows (order_item_id 1 and 2). To get quantity, count rows.
- One order can have items from different sellers. Seller information lives here, not in orders.
- Item sales for an order = sum of price. Total charged for an order = sum of price + sum of freight_value.
- 98,666 orders appear here. The remaining orders in the orders table have no items (mostly canceled or unavailable orders).
- Prices range from 0.85 to 6,735.00 BRL. One order has up to 21 items.

## customers

- File: olist_customers_dataset.csv
- Rows: 99,441
- Primary key: customer_id
- One row is: one customer record, created for one order

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| customer_id | text | 0 | ID of this customer record. Each order gets its own customer_id. Joins to orders.customer_id. | 06b8999e2fba1a1fbc88172c00ba8bc7 |
| customer_unique_id | text | 0 | ID of the real person. The same person has the same customer_unique_id across all their orders. | 861eff4711a542e4b93843c6dd7febb0 |
| customer_zip_code_prefix | whole number | 0 | First 5 digits of the customer's Brazilian zip code. Joins to geolocation.geolocation_zip_code_prefix. | 14409 |
| customer_city | text | 0 | Customer's city, in lowercase. | franca |
| customer_state | text | 0 | Customer's state, as a 2-letter Brazilian state code. | SP |

Notes:

- customer_id and orders match one to one: 99,441 customer records for 99,441 orders.
- There are 96,096 real people (customer_unique_id). Use customer_unique_id to count customers or find repeat buyers. Using customer_id would count every order as a new customer.
- Zip prefixes are stored as numbers, so leading zeros are lost. For example, 01037 is stored as 1037. Values range from 1003 to 99990.
- There are 27 states. The largest are SP (Sao Paulo, 41,746 customers), RJ (Rio de Janeiro, 12,852) and MG (Minas Gerais, 11,635).
- City names are lowercase and may be missing Portuguese accents.

## sellers

- File: olist_sellers_dataset.csv
- Rows: 3,095
- Primary key: seller_id
- One row is: one seller on the Olist marketplace

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| seller_id | text | 0 | Unique ID of the seller. Joins to order_items.seller_id. | 3442f8959a84dea7ee197c632cb2df15 |
| seller_zip_code_prefix | whole number | 0 | First 5 digits of the seller's Brazilian zip code. Joins to geolocation.geolocation_zip_code_prefix. | 13023 |
| seller_city | text | 0 | Seller's city, in lowercase. | campinas |
| seller_state | text | 0 | Seller's state, as a 2-letter Brazilian state code. | SP |

Notes:

- Sellers do not link to orders directly. To find a seller's orders, go through order_items (order_items.seller_id to sellers.seller_id).
- Every seller in this table appears in order_items at least once.
- Zip prefixes are stored as numbers, so leading zeros are lost (same as customers). Values range from 1001 to 99730.
- There are 23 states. The largest are SP (1,849 sellers), PR (Parana, 349) and MG (244).

## products

- File: olist_products_dataset.csv
- Rows: 32,951
- Primary key: product_id
- One row is: one product listed for sale

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| product_id | text | 0 | Unique ID of the product. Joins to order_items.product_id. | 1e9e8ef04dbcff4541ed26657ea517e5 |
| product_category_name | text | 610 | Product category, in Portuguese. Joins to product_category_name_translation.product_category_name for the English name. | perfumaria |
| product_name_lenght | decimal number | 610 | Number of characters in the product name. The name itself is not in the dataset. | 40.0 |
| product_description_lenght | decimal number | 610 | Number of characters in the product description. The description itself is not in the dataset. | 287.0 |
| product_photos_qty | decimal number | 610 | Number of photos on the product listing. | 1.0 |
| product_weight_g | decimal number | 2 | Product weight in grams. | 225.0 |
| product_length_cm | decimal number | 2 | Product length in centimeters. | 16.0 |
| product_height_cm | decimal number | 2 | Product height in centimeters. | 10.0 |
| product_width_cm | decimal number | 2 | Product width in centimeters. | 14.0 |

Notes:

- Two column names are misspelled in the source data: product_name_lenght and product_description_lenght ("lenght" instead of "length"). Use the misspelled names exactly as written, or queries will fail.
- Count and size columns are whole numbers stored as decimals (40.0 means 40). This happens because the columns have missing values.
- 610 products have no category, name length, description length or photo count. These are usually missing together.
- There are 73 categories. Two have no English translation: pc_gamer and portateis_cozinha_e_preparadores_de_alimentos.
- Weights range from 0 to 40,425 grams. 4 products have a weight of 0, which is likely a data error.
- Products do not store price or seller. Price and seller are on each sale, in order_items.

## product_category_name_translation

- File: product_category_name_translation.csv
- Rows: 71
- Primary key: product_category_name
- One row is: one product category, in Portuguese and English

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| product_category_name | text | 0 | Category name in Portuguese. Joins to products.product_category_name. | beleza_saude |
| product_category_name_english | text | 0 | The same category name in English. | health_beauty |

Notes:

- This is a lookup table. It has no IDs and does not link to orders directly. The path is order_items to products to this table.
- Names use lowercase words joined by underscores in both languages.
- Products has 73 categories but this table has 71. pc_gamer and portateis_cozinha_e_preparadores_de_alimentos have no translation, so a plain (inner) join drops those products. Use a LEFT JOIN and fall back to the Portuguese name.
- Products with no category (610) also get no English name.

## order_payments

- File: olist_order_payments_dataset.csv
- Rows: 103,886
- Primary key: order_id + payment_sequential (the two together)
- One row is: one payment part for an order

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| order_id | text | 0 | The order being paid for. Joins to orders.order_id. | b81ef226f3fe1789b1e8b2acac839d17 |
| payment_sequential | whole number | 0 | Position of this payment part inside the order: 1, 2, 3 and so on. | 1 |
| payment_type | text | 0 | How this part was paid. See payment type values below. | credit_card |
| payment_installments | whole number | 0 | Number of monthly installments the customer chose for this part. 1 means paid at once. | 8 |
| payment_value | decimal number | 0 | Amount of this payment part, in BRL. This is the full amount, not the amount per installment. | 99.33 |

Payment type values (number of rows):

| payment_type | Rows | Meaning |
|---|---|---|
| credit_card | 76,795 | Paid by credit card, often in installments |
| boleto | 19,784 | Brazilian bank slip, paid at a bank or online |
| voucher | 5,775 | Paid with a store voucher or gift card |
| debit_card | 1,529 | Paid by debit card |
| not_defined | 3 | Payment type not recorded |

Notes:

- One order can have several payment rows. Total paid for an order = sum of payment_value for that order_id.
- 99,440 orders have payments. One order in the orders table has no payment row.
- An order can have up to 29 payment parts. This usually means many vouchers.
- Installments range from 0 to 24. A value of 0 is likely a data error.
- payment_value ranges from 0.00 to 13,664.08 BRL.
- Total paid usually equals item prices plus freight from order_items, but can differ slightly (for example because of installment interest).

## order_reviews

- File: olist_order_reviews_dataset.csv
- Rows: 99,224
- Primary key: review_id + order_id (the two together). review_id alone is not unique.
- One row is: one customer review linked to one order

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| review_id | text | 0 | ID of the review. The same review_id can appear on more than one order. | 7bc2406110b926393aa56f80a40eba40 |
| order_id | text | 0 | The order being reviewed. Joins to orders.order_id. | 73fc7af87114b39712e6da79b0a377eb |
| review_score | whole number | 0 | Customer rating from 1 (worst) to 5 (best). | 4 |
| review_comment_title | text | 87,656 | Short title of the comment, in Portuguese. Optional. | (empty) |
| review_comment_message | text | 58,247 | Full comment text, in Portuguese. Optional. | (empty) |
| review_creation_date | date (stored as text) | 0 | Date the review survey was sent to the customer, usually after delivery. The time part is always 00:00:00. | 2018-01-18 00:00:00 |
| review_answer_timestamp | date and time (stored as text) | 0 | When the customer submitted the review. | 2018-01-18 21:46:59 |

Score values (number of reviews):

| review_score | Reviews |
|---|---|
| 5 | 57,328 |
| 4 | 19,142 |
| 3 | 8,179 |
| 2 | 3,151 |
| 1 | 11,424 |

Notes:

- review_id is not unique (98,410 distinct values in 99,224 rows). Do not use it alone as a key.
- 98,673 orders have a review, and some orders have more than one. When joining reviews to orders, an order can appear twice. To get one score per order, take the average or the latest review.
- Most customers leave only a score. 58,247 reviews have no message and 87,656 have no title.
- Comments are in Portuguese. They are useful later for text search and sentiment.
- Scores lean positive: about 58% are 5. A score of 1 or 2 is a strong sign of a problem.

## geolocation

- File: olist_geolocation_dataset.csv
- Rows: 1,000,163
- Primary key: none. The same zip prefix appears on many rows.
- One row is: one map point (latitude and longitude) inside a zip code prefix

| Column | Type | Missing | Meaning | Example |
|---|---|---|---|---|
| geolocation_zip_code_prefix | whole number | 0 | First 5 digits of a Brazilian zip code. Joins to customers.customer_zip_code_prefix and sellers.seller_zip_code_prefix. | 1037 |
| geolocation_lat | decimal number | 0 | Latitude of the point. Negative means south of the equator. | -23.545621 |
| geolocation_lng | decimal number | 0 | Longitude of the point. Negative means west of Greenwich. | -46.639292 |
| geolocation_city | text | 0 | City name. Spelling can differ between rows for the same city (accents, case). | sao paulo |
| geolocation_state | text | 0 | 2-letter Brazilian state code. | SP |

Notes:

- There is no unique key. There are 19,015 distinct zip prefixes across 1,000,163 rows, and 261,831 rows are exact duplicates.
- Never join this table directly to customers or sellers. Each zip prefix matches many rows, so the join multiplies rows. First reduce it to one row per zip prefix (for example, the average latitude and longitude).
- Some points fall outside Brazil (latitude up to about 45, longitude up to about 121). Brazil is roughly latitude -34 to 5 and longitude -74 to -34. Treat points outside that box as errors.
- Not every zip prefix is covered: 157 customer prefixes and 7 seller prefixes have no match here. Use a LEFT JOIN.
- Zip prefixes are stored as numbers, so leading zeros are lost (same as customers and sellers).

## How the tables connect

"One to many" means one row on the left can match many rows on the right.

### Joins

- orders.customer_id = customers.customer_id
  - One to one. Each order has its own customer record.
- orders.order_id = order_items.order_id
  - One to many. One order can have up to 21 items. Some orders have no items.
- orders.order_id = order_payments.order_id
  - One to many. One order can have up to 29 payment parts.
- orders.order_id = order_reviews.order_id
  - One to many. Most orders have one review, some have more, some have none.
- order_items.product_id = products.product_id
  - Many to one. Many items can be the same product.
- order_items.seller_id = sellers.seller_id
  - Many to one. Many items can come from the same seller.
- products.product_category_name = product_category_name_translation.product_category_name
  - Many to one. 2 categories have no translation, so use a LEFT JOIN.
- customers.customer_zip_code_prefix = geolocation.geolocation_zip_code_prefix
  - Many to many. Reduce geolocation to one row per zip prefix first.
- sellers.seller_zip_code_prefix = geolocation.geolocation_zip_code_prefix
  - Many to many. Reduce geolocation to one row per zip prefix first.

### Common join paths

- Order to customer: orders, then customers
- Order to product: orders, then order_items, then products
- Order to seller: orders, then order_items, then sellers
- Product to English category: products, then product_category_name_translation
- Customer to map location: customers, then geolocation (reduced to one row per zip prefix)

### Rules for correct results

- To count real customers, use customers.customer_unique_id, not customer_id.
- Do not join order_items and order_payments in the same query without first adding each up per order. Both are one to many on order_id, so joining them directly repeats rows and inflates totals.
- The same applies to order_reviews: add up or pick one review per order before joining.
- Sellers link to orders only through order_items.
- Use a LEFT JOIN when the right side may be missing (translation, geolocation, reviews, payments), so rows are not silently dropped.