from etl.clean import clean_all
from etl.db import get_engine
from etl.extract import read_all
from etl.load import create_tables, load_tables


def main() -> None:
    # 1. Extract: read the 8 raw CSVs
    print("Reading CSVs...")
    raw_tables = read_all()

    # 2. Transform: clean every table
    print("Cleaning tables...")
    clean_tables = clean_all(raw_tables)

    # 3. Load: rebuild the empty tables, then insert the rows
    print("Creating tables...")
    engine = get_engine()
    create_tables(engine)

    print("Loading rows...")
    load_tables(engine, clean_tables)

    print("Done")


if __name__ == "__main__":
    main()