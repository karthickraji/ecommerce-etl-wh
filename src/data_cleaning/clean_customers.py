import pandas as pd
from ..utils.staging_utils import read_data_from_staging_db

def clean_data():
    query = "SELECT * FROM ecommerce_etl_staging.customers"
    df = read_data_from_staging_db(query)

    # Remove exact duplicate rows across all columns (keeps the first occurrence)
    removed_data = df.drop_duplicates()

    # Standardize data
    # Clean whitespace first: Chain .str.strip() before .str.title() to remove accidental leading or trailing spaces.
    df["age"] = df["age"].str.strip().str.title()

if __name__ == "main":
    clean_data()