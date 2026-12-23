from pathlib import Path

import yaml
from sqlalchemy import text

from etl.db import get_engine

# One engine for all tests (the connection to Postgres)
engine = get_engine()


def get_number(sql: str) -> int:
    # Run a SQL query that returns a single number, and give back that number
    with engine.connect() as connection:
        result = connection.execute(text(sql))
        number = result.scalar()
    return number


# ---------- 1. Row counts ----------

def test_orders_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM orders")
    assert number_of_rows == 99441


def test_customers_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM customers")
    assert number_of_rows == 99441


def test_sellers_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM sellers")
    assert number_of_rows == 3095


def test_category_translation_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM product_category_name_translation")
    assert number_of_rows == 74


def test_products_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM products")
    assert number_of_rows == 32951


def test_order_items_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM order_items")
    assert number_of_rows == 112650


def test_order_payments_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM order_payments")
    assert number_of_rows == 103886


def test_order_reviews_row_count():
    number_of_rows = get_number("SELECT COUNT(*) FROM order_reviews")
    assert number_of_rows == 99224


# ---------- 2. No duplicate keys ----------

def test_orders_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT order_id
            FROM orders
            GROUP BY order_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_customers_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT customer_id
            FROM customers
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_sellers_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT seller_id
            FROM sellers
            GROUP BY seller_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_category_translation_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT product_category_name
            FROM product_category_name_translation
            GROUP BY product_category_name
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_products_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT product_id
            FROM products
            GROUP BY product_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_order_items_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT order_id, order_item_id
            FROM order_items
            GROUP BY order_id, order_item_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_order_payments_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT order_id, payment_sequential
            FROM order_payments
            GROUP BY order_id, payment_sequential
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


def test_order_reviews_no_duplicate_keys():
    number_of_duplicates = get_number("""
        SELECT COUNT(*) FROM (
            SELECT review_id, order_id
            FROM order_reviews
            GROUP BY review_id, order_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """)
    assert number_of_duplicates == 0


# ---------- 3. Every link points to a real row ----------

def test_every_order_has_a_real_customer():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM orders
        LEFT JOIN customers ON orders.customer_id = customers.customer_id
        WHERE customers.customer_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_order_item_has_a_real_order():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM order_items
        LEFT JOIN orders ON order_items.order_id = orders.order_id
        WHERE orders.order_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_order_item_has_a_real_product():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM order_items
        LEFT JOIN products ON order_items.product_id = products.product_id
        WHERE products.product_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_order_item_has_a_real_seller():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM order_items
        LEFT JOIN sellers ON order_items.seller_id = sellers.seller_id
        WHERE sellers.seller_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_payment_has_a_real_order():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM order_payments
        LEFT JOIN orders ON order_payments.order_id = orders.order_id
        WHERE orders.order_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_review_has_a_real_order():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM order_reviews
        LEFT JOIN orders ON order_reviews.order_id = orders.order_id
        WHERE orders.order_id IS NULL
    """)
    assert number_of_broken_links == 0


def test_every_product_has_a_real_category():
    number_of_broken_links = get_number("""
        SELECT COUNT(*)
        FROM products
        LEFT JOIN product_category_name_translation
            ON products.product_category_name = product_category_name_translation.product_category_name
        WHERE products.product_category_name IS NOT NULL
          AND product_category_name_translation.product_category_name IS NULL
    """)
    assert number_of_broken_links == 0


# ---------- 4. Dates make sense ----------

def test_purchase_dates_are_in_the_dataset_range():
    number_of_bad_rows = get_number("""
        SELECT COUNT(*)
        FROM orders
        WHERE order_purchase_timestamp < '2016-09-04'
           OR order_purchase_timestamp >= '2018-10-18'
    """)
    assert number_of_bad_rows == 0


def test_no_delivery_before_purchase():
    number_of_bad_rows = get_number("""
        SELECT COUNT(*)
        FROM orders
        WHERE order_delivered_customer_date < order_purchase_timestamp
    """)
    assert number_of_bad_rows == 0


def test_no_estimated_delivery_before_purchase():
    number_of_bad_rows = get_number("""
        SELECT COUNT(*)
        FROM orders
        WHERE order_estimated_delivery_date < order_purchase_timestamp
    """)
    assert number_of_bad_rows == 0


def test_no_review_answered_before_it_was_sent():
    number_of_bad_rows = get_number("""
        SELECT COUNT(*)
        FROM order_reviews
        WHERE review_answer_timestamp < review_creation_date
    """)
    assert number_of_bad_rows == 0


# ---------- 5. Views give the same numbers as the raw tables ----------

def test_orders_enriched_has_one_row_per_order():
    number_of_rows = get_number("SELECT COUNT(*) FROM v_orders_enriched")
    assert number_of_rows == 99441


def test_seller_performance_has_one_row_per_seller():
    number_of_rows = get_number("SELECT COUNT(*) FROM v_seller_performance")
    assert number_of_rows == 3095


def test_orders_enriched_revenue_matches_order_items():
    view_revenue = get_number("SELECT SUM(items_total) FROM v_orders_enriched")
    raw_revenue = get_number("SELECT SUM(price) FROM order_items")
    assert view_revenue == raw_revenue


def test_seller_performance_revenue_matches_real_sales():
    view_revenue = get_number("SELECT SUM(revenue) FROM v_seller_performance")
    raw_revenue = get_number("""
        SELECT SUM(order_items.price)
        FROM order_items
        JOIN orders ON order_items.order_id = orders.order_id
        WHERE orders.order_status NOT IN ('canceled', 'unavailable')
    """)
    assert view_revenue == raw_revenue


def test_category_sales_revenue_matches_real_sales():
    view_revenue = get_number("SELECT SUM(revenue) FROM v_category_sales_monthly")
    raw_revenue = get_number("""
        SELECT SUM(order_items.price)
        FROM order_items
        JOIN orders ON order_items.order_id = orders.order_id
        WHERE orders.order_status NOT IN ('canceled', 'unavailable')
    """)
    assert view_revenue == raw_revenue


def test_delivery_metrics_order_count_matches_real_orders():
    view_orders = get_number("SELECT SUM(number_of_orders) FROM v_delivery_metrics")
    raw_orders = get_number("""
        SELECT COUNT(*)
        FROM orders
        WHERE order_status NOT IN ('canceled', 'unavailable')
    """)
    assert view_orders == raw_orders

# ---------- 6. Every evaluation question's SQL runs ----------

def test_every_eval_question_runs():
    # Load the questions from evals/sql_questions.yaml
    questions_file = Path(__file__).parent.parent / "evals" / "sql_questions.yaml"
    questions = yaml.safe_load(questions_file.read_text())
    assert len(questions) == 20

    # Run each question's SQL and make sure it gives back at least one row
    with engine.connect() as connection:
        for question in questions:
            result = connection.execute(text(question["sql"]))
            rows = result.fetchall()
            assert len(rows) > 0, f"{question['id']} returned no rows"