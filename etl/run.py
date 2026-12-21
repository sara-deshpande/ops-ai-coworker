from etl.clean import clean_all
from etl.db import get_engine
from etl.extract import read_all
from etl.load import create_tables, create_views, drop_views, load_tables


def main() -> None:
    # 1. Extract: read the 8 raw CSVs
    print("Reading CSVs...")
    raw_tables = read_all()

    # 2. Transform: clean every table
    print("Cleaning tables...")
    clean_tables = clean_all(raw_tables)

    # 3. Load: delete the views first (Postgres won't delete tables that views use)
    engine = get_engine()
    print("Dropping views...")
    drop_views(engine)

    # Rebuild the empty tables, then insert the rows
    print("Creating tables...")
    create_tables(engine)

    print("Loading rows...")
    load_tables(engine, clean_tables)

    # 4. Re-create the 4 analytics views on top of the fresh tables
    print("Creating views...")
    create_views(engine)

    print("Done")


if __name__ == "__main__":
    main()