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