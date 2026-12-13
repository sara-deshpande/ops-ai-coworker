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
    Numeric,
    String,
    Table,
    Text,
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


# products: one row per product, linked to its category
products_table = Table(
    "products",
    metadata,
    Column("product_id", String(32), primary_key=True),
    Column(
        "product_category_name",
        String,
        ForeignKey("product_category_name_translation.product_category_name"),
    ),
    Column("product_name_length", Integer),
    Column("product_description_length", Integer),
    Column("product_photos_qty", Integer),
    Column("product_weight_g", Integer),
    Column("product_length_cm", Integer),
    Column("product_height_cm", Integer),
    Column("product_width_cm", Integer),
)

# order_items: one row per item in an order
order_items_table = Table(
    "order_items",
    metadata,
    Column("order_id", String(32), ForeignKey("orders.order_id"), primary_key=True),
    Column("order_item_id", Integer, primary_key=True),
    Column("product_id", String(32), ForeignKey("products.product_id"), nullable=False),
    Column("seller_id", String(32), ForeignKey("sellers.seller_id"), nullable=False),
    Column("shipping_limit_date", DateTime),
    Column("price", Numeric(10, 2)),
    Column("freight_value", Numeric(10, 2)),
)

# order_payments: one row per payment on an order
order_payments_table = Table(
    "order_payments",
    metadata,
    Column("order_id", String(32), ForeignKey("orders.order_id"), primary_key=True),
    Column("payment_sequential", Integer, primary_key=True),
    Column("payment_type", String),
    Column("payment_installments", Integer),
    Column("payment_value", Numeric(10, 2)),
)

# order_reviews: one row per customer review of an order
order_reviews_table = Table(
    "order_reviews",
    metadata,
    Column("review_id", String(32), primary_key=True),
    Column("order_id", String(32), ForeignKey("orders.order_id"), primary_key=True),
    Column("review_score", Integer),
    Column("review_comment_title", Text),
    Column("review_comment_message", Text),
    Column("review_creation_date", DateTime),
    Column("review_answer_timestamp", DateTime),
)