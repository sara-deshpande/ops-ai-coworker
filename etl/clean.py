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