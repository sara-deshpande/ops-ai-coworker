from pathlib import Path

import pandas as pd
from sqlalchemy import Engine, text

from etl.db import metadata


# The SQL file that creates the 4 analytics views (same folder as this file)
VIEWS_FILE = Path(__file__).parent / "views.sql"


def create_tables(engine: Engine) -> None:
    # Delete the old tables if they exist (children first, so no links break)
    metadata.drop_all(engine)

    # Create all 8 tables again (parents first)
    metadata.create_all(engine)


def load_tables(engine: Engine, clean_tables: dict[str, pd.DataFrame]) -> None:
    # Go through the tables parents first, so every link finds its parent row
    for table in metadata.sorted_tables:
        # Get the clean DataFrame that has the same name as this table
        df = clean_tables[table.name]

        # Insert all its rows into the table that already exists
        df.to_sql(table.name, engine, if_exists="append", index=False)

        # Show progress
        print(f"{table.name}: {len(df)} rows loaded")

def drop_views(engine: Engine) -> None:
    # Delete the 4 views if they exist, so the tables under them can be deleted
    with engine.begin() as connection:
        connection.execute(text("DROP VIEW IF EXISTS v_orders_enriched"))
        connection.execute(text("DROP VIEW IF EXISTS v_seller_performance"))
        connection.execute(text("DROP VIEW IF EXISTS v_category_sales_monthly"))
        connection.execute(text("DROP VIEW IF EXISTS v_delivery_metrics"))


def create_views(engine: Engine) -> None:
    # Read all the view SQL from etl/views.sql
    views_sql = VIEWS_FILE.read_text()

    # Run it, which creates the 4 views
    with engine.begin() as connection:
        connection.execute(text(views_sql))