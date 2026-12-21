-- v_orders_enriched: one row per order, with customer, totals, delivery status and review
CREATE OR REPLACE VIEW v_orders_enriched AS
WITH item_totals AS (
    -- Add up the items of each order
    SELECT
        order_id,
        COUNT(*) AS number_of_items,
        COUNT(DISTINCT seller_id) AS number_of_sellers,
        SUM(price) AS items_total,
        SUM(freight_value) AS freight_total
    FROM order_items
    GROUP BY order_id
),
payment_totals AS (
    -- Add up the payments of each order
    SELECT
        order_id,
        SUM(payment_value) AS payment_total
    FROM order_payments
    GROUP BY order_id
),
review_scores AS (
    -- Average review score of each order (a few orders have more than one review)
    SELECT
        order_id,
        ROUND(AVG(review_score), 1) AS review_score
    FROM order_reviews
    GROUP BY order_id
)
SELECT
    orders.order_id,
    orders.order_status,
    orders.order_purchase_timestamp,
    orders.order_delivered_customer_date,
    orders.order_estimated_delivery_date,
    orders.delivery_delay_days,
    orders.is_late,
    customers.customer_unique_id,
    customers.customer_city,
    customers.customer_state,
    item_totals.number_of_items,
    item_totals.number_of_sellers,
    item_totals.items_total,
    item_totals.freight_total,
    payment_totals.payment_total,
    review_scores.review_score
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
LEFT JOIN item_totals ON orders.order_id = item_totals.order_id
LEFT JOIN payment_totals ON orders.order_id = payment_totals.order_id
LEFT JOIN review_scores ON orders.order_id = review_scores.order_id;


-- v_seller_performance: one row per seller, with sales, reviews and delivery performance
-- Canceled and unavailable orders are left out (they never became real sales)
CREATE OR REPLACE VIEW v_seller_performance AS
WITH seller_orders AS (
    -- One row per seller per order: how many items and how much revenue
    SELECT
        order_items.seller_id,
        order_items.order_id,
        COUNT(*) AS number_of_items,
        SUM(order_items.price) AS revenue
    FROM order_items
    JOIN orders ON order_items.order_id = orders.order_id
    WHERE orders.order_status NOT IN ('canceled', 'unavailable')
    GROUP BY order_items.seller_id, order_items.order_id
),
review_scores AS (
    -- Average review score of each order
    SELECT
        order_id,
        AVG(review_score) AS review_score
    FROM order_reviews
    GROUP BY order_id
)
SELECT
    sellers.seller_id,
    sellers.seller_city,
    sellers.seller_state,
    COUNT(seller_orders.order_id) AS number_of_orders,
    SUM(seller_orders.number_of_items) AS number_of_items,
    SUM(seller_orders.revenue) AS revenue,
    ROUND(AVG(review_scores.review_score), 2) AS average_review_score,
    COUNT(orders.order_delivered_customer_date) AS number_of_delivered_orders,
    SUM(CASE WHEN orders.is_late THEN 1 ELSE 0 END) AS number_of_late_orders,
    ROUND(
        100.0 * SUM(CASE WHEN orders.is_late THEN 1 ELSE 0 END)
        / NULLIF(COUNT(orders.order_delivered_customer_date), 0),
        1
    ) AS late_percent,
    ROUND(AVG(orders.delivery_delay_days), 1) AS average_delay_days
FROM sellers
LEFT JOIN seller_orders ON sellers.seller_id = seller_orders.seller_id
LEFT JOIN orders ON seller_orders.order_id = orders.order_id
LEFT JOIN review_scores ON seller_orders.order_id = review_scores.order_id
GROUP BY sellers.seller_id, sellers.seller_city, sellers.seller_state;


-- v_category_sales_monthly: one row per product category per month
-- Month = month of the purchase date. Canceled and unavailable orders are left out
CREATE OR REPLACE VIEW v_category_sales_monthly AS
SELECT
    DATE_TRUNC('month', orders.order_purchase_timestamp)::date AS month,
    product_category_name_translation.product_category_name_english AS category,
    COUNT(DISTINCT orders.order_id) AS number_of_orders,
    COUNT(*) AS number_of_items,
    SUM(order_items.price) AS revenue,
    SUM(order_items.freight_value) AS freight_total
FROM order_items
JOIN orders ON order_items.order_id = orders.order_id
JOIN products ON order_items.product_id = products.product_id
LEFT JOIN product_category_name_translation
    ON products.product_category_name = product_category_name_translation.product_category_name
WHERE orders.order_status NOT IN ('canceled', 'unavailable')
GROUP BY
    DATE_TRUNC('month', orders.order_purchase_timestamp)::date,
    product_category_name_translation.product_category_name_english;


-- v_delivery_metrics: one row per month per customer state, with delivery speed and lateness
-- Month = month of the purchase date. Canceled and unavailable orders are left out
CREATE OR REPLACE VIEW v_delivery_metrics AS
SELECT
    DATE_TRUNC('month', orders.order_purchase_timestamp)::date AS month,
    customers.customer_state,
    COUNT(*) AS number_of_orders,
    COUNT(orders.order_delivered_customer_date) AS number_of_delivered_orders,
    SUM(CASE WHEN orders.is_late THEN 1 ELSE 0 END) AS number_of_late_orders,
    ROUND(
        100.0 * SUM(CASE WHEN orders.is_late THEN 1 ELSE 0 END)
        / NULLIF(COUNT(orders.order_delivered_customer_date), 0),
        1
    ) AS late_percent,
    ROUND(
        AVG(orders.order_delivered_customer_date::date - orders.order_purchase_timestamp::date),
        1
    ) AS average_delivery_days,
    ROUND(AVG(orders.delivery_delay_days), 1) AS average_delay_days
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
WHERE orders.order_status NOT IN ('canceled', 'unavailable')
GROUP BY
    DATE_TRUNC('month', orders.order_purchase_timestamp)::date,
    customers.customer_state;