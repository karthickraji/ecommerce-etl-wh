from ..load.load_data_to_wh import load_products_to_dim_products
from ..utils.wh_utils import read_data_from_wh_db
from ..utils.processed_db_queries_utils import fetch_products_details_query
import pandas as pd

def load_dim_products():
    query = fetch_products_details_query()
    df = read_data_from_wh_db(query)
    new_records = []
    for row in df.itertuples(index=False):
        new_records.append({
            "product_id": row.product_id,
            "product_name": row.product_name,
            "category": row.category,
            "brand": row.brand,
            "unit_cost": row.unit_cost
        })
    new_df = pd.DataFrame(new_records)
    load_products_to_dim_products(new_df)

if __name__== "main":
    load_dim_products()