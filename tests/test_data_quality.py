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