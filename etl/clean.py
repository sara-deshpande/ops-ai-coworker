import pandas as pd


def remove_duplicates(df: pd.DataFrame, key_columns: list[str], table_name: str) -> pd.DataFrame:
    df = df.drop_duplicates()
    if df.duplicated(subset=key_columns).any():
        raise ValueError(f"{table_name}: the primary key {key_columns} has repeated values")
    return df


def parse_dates(df: pd.DataFrame, date_columns: list[str]) -> pd.DataFrame:
    for column in date_columns:
        df[column] = pd.to_datetime(df[column])
    return df



def clean_customers(df: pd.DataFrame) -> pd.DataFrame:
    return remove_duplicates(df, ["customer_id"], "customers")


def clean_sellers(df: pd.DataFrame) -> pd.DataFrame:
    return remove_duplicates(df, ["seller_id"], "sellers")


def clean_order_items(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df, ["order_id", "order_item_id"], "order_items")
    df = parse_dates(df, ["shipping_limit_date"])
    return df


def clean_order_payments(df: pd.DataFrame) -> pd.DataFrame:
    return remove_duplicates(df, ["order_id", "payment_sequential"], "order_payments")


def clean_order_reviews(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df, ["review_id", "order_id"], "order_reviews")
    df = parse_dates(df, ["review_creation_date", "review_answer_timestamp"])
    return df


def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df, ["order_id"], "orders")
    df = parse_dates(df, [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ])
    delivered_day = df["order_delivered_customer_date"].dt.normalize()
    estimated_day = df["order_estimated_delivery_date"].dt.normalize()
    df["delivery_delay_days"] = (delivered_day - estimated_day).dt.days.astype("Int64")
    df["is_late"] = df["delivery_delay_days"] > 0
    return df



def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df, ["product_id"], "products")
    df = df.rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length",
    })
    df["product_category_name"] = df["product_category_name"].fillna("unknown")
    number_columns = [
        "product_name_length",
        "product_description_length",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ]
    for column in number_columns:
        df[column] = df[column].astype("Int64")
    return df


def clean_product_category_name_translation(df: pd.DataFrame) -> pd.DataFrame:
    extra_rows = pd.DataFrame({
        "product_category_name": [
            "pc_gamer",
            "portateis_cozinha_e_preparadores_de_alimentos",
            "unknown",
        ],
        "product_category_name_english": [
            "pc_gamer",
            "portable_kitchen_and_food_preparers",
            "unknown",
        ],
    })
    df = pd.concat([df, extra_rows], ignore_index=True)
    df = remove_duplicates(df, ["product_category_name"], "product_category_name_translation")
    return df


def clean_all(tables: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    clean_tables = {}
    clean_tables["orders"] = clean_orders(tables["orders"])
    clean_tables["order_items"] = clean_order_items(tables["order_items"])
    clean_tables["customers"] = clean_customers(tables["customers"])
    clean_tables["sellers"] = clean_sellers(tables["sellers"])
    clean_tables["products"] = clean_products(tables["products"])
    clean_tables["product_category_name_translation"] = clean_product_category_name_translation(tables["product_category_name_translation"])
    clean_tables["order_payments"] = clean_order_payments(tables["order_payments"])
    clean_tables["order_reviews"] = clean_order_reviews(tables["order_reviews"])
    return clean_tables