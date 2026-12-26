from ..utils.staging_utils import read_data_from_staging_db
from ..load.load_data_to_processed_db import load_data_to_processed_db

def clean_data():
    query = "SELECT * FROM ecommerce_etl_staging.sales"
    df = read_data_from_staging_db(query)

    # Remove exact duplicate rows across all columns (keeps the first occurrence)
    removed_data = df.drop_duplicates(subset=["order_id", "customer_id", "product_id"])
    return df

if __name__ == "main":
    df = clean_data()
    load_data_to_processed_db(df, "sales")