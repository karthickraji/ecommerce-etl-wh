from ..load.load_data_to_wh import load_customers_to_dim_customers
from ..utils.wh_utils import read_data_from_wh_db
from ..utils.processed_db_queries_utils import fetch_customers_details_query
from datetime import datetime, timezone
import pandas as pd

def load_dim_customers():
    query = fetch_customers_details_query()
    df = read_data_from_wh_db(query)
    new_records = []
    for row in df.itertuples(index=False):
        new_records.append({
            "customer_id": row.customer_id,
            "full_name": row.full_name,
            "email": row.email,
            "city": row.city,
            "state": row.state,
            "effective_from": datetime.now(timezone.utc),
            "is_current": True
        })
    new_df = pd.DataFrame(new_records)
    load_customers_to_dim_customers(new_df)

if __name__== "main":
    load_dim_customers()