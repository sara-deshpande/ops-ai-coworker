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