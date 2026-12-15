import pandas as pd
from sqlalchemy import Engine

from etl.db import metadata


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