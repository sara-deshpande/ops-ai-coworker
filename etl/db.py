import os

from dotenv import load_dotenv
from sqlalchemy import (
    URL,
    Column,
    Engine,
    MetaData,
    String,
    Table,
    create_engine,
)

load_dotenv()


def get_engine() -> Engine:
    url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=int(os.getenv("POSTGRES_PORT")),
        database=os.getenv("POSTGRES_DB"),
    )
    return create_engine(url)

# Holds every table we describe below, so they can all be created together
metadata = MetaData()

# customers: one row per customer account on an order
customers_table = Table(
    "customers",
    metadata,
    Column("customer_id", String(32), primary_key=True),
    Column("customer_unique_id", String(32), nullable=False),
    Column("customer_zip_code_prefix", String(5)),
    Column("customer_city", String),
    Column("customer_state", String(2)),
)