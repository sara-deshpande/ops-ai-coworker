from sqlalchemy import Engine

from etl.db import metadata


def create_tables(engine: Engine) -> None:
    # Delete the old tables if they exist (children first, so no links break)
    metadata.drop_all(engine)

    # Create all 8 tables again (parents first)
    metadata.create_all(engine)