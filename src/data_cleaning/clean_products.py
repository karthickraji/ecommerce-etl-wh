from ..utils.staging_utils import read_data_from_staging_db
from ..load.load_data_to_processed_db import load_data_to_processed_db
from ..utils.staging_queries_utils import fetch_all_products
from datetime import datetime, timezone

def clean_products():
    query = fetch_all_products()
    df = read_data_from_staging_db(query)

    # Remove exact duplicate rows across all columns (keeps the first occurrence)
    removed_data = df.drop_duplicates(subset=["product_id", "product_name"])
    
    # Current UTC date - utc_today
    df["processed_at"] = datetime.now(timezone.utc)
    
    return df

if __name__ == "main":
    df = clean_products()
    load_data_to_processed_db(df, "products")