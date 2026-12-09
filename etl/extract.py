from pathlib import Path

import pandas as pd

RAW_DATA_DIR = Path(__file__).parent.parent / "data" / "raw"

CSV_FILES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "product_category_name_translation": "product_category_name_translation.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
}

TEXT_COLUMNS = {
    "customer_zip_code_prefix": str,
    "seller_zip_code_prefix": str,
}


def read_table(table_name: str) -> pd.DataFrame:
    file_path = RAW_DATA_DIR / CSV_FILES[table_name]
    return pd.read_csv(file_path, dtype=TEXT_COLUMNS)


def read_all() -> dict[str, pd.DataFrame]:
    tables = {}
    for table_name in CSV_FILES:
        tables[table_name] = read_table(table_name)
    return tables