import os

from dotenv import load_dotenv
from sqlalchemy import (
    URL,
    Boolean,
    Column,
    DateTime,
    Engine,
    ForeignKey,
    Integer,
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


# orders: one row per order, linked to one customer
orders_table = Table(
    "orders",
    metadata,
    Column("order_id", String(32), primary_key=True),
    Column(
        "customer_id",
        String(32),
        ForeignKey("customers.customer_id"),
        nullable=False,
        unique=True,
    ),
    Column("order_status", String),
    Column("order_purchase_timestamp", DateTime),
    Column("order_approved_at", DateTime),
    Column("order_delivered_carrier_date", DateTime),
    Column("order_delivered_customer_date", DateTime),
    Column("order_estimated_delivery_date", DateTime),
    Column("delivery_delay_days", Integer),
    Column("is_late", Boolean),
)

# sellers: one row per seller on the marketplace
sellers_table = Table(
    "sellers",
    metadata,
    Column("seller_id", String(32), primary_key=True),
    Column("seller_zip_code_prefix", String(5)),
    Column("seller_city", String),
    Column("seller_state", String(2)),
)

# product_category_name_translation: Portuguese category name -> English name
category_translation_table = Table(
    "product_category_name_translation",
    metadata,
    Column("product_category_name", String, primary_key=True),
    Column("product_category_name_english", String, nullable=False),
)