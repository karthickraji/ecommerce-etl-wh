from ..load.load_data_to_wh import load_order_items_to_fact_order_items
from ..utils.wh_utils import read_data_from_wh_db
from ..utils.processed_db_queries_utils import fetch_sales_details_query
import pandas as pd

def load_fact_order_items():
    query = fetch_sales_details_query()
    all_sales_df = read_data_from_wh_db(query)
    new_records = []
    for row in all_sales_df.itertuples(index=False):
        new_records.append({
            "order_id": row.order_id,
            "customer_sk": row.customer_sk,
            "product_sk": row.product_sk,
            "date_sk": row.date_sk,
            "quantity": row.quantity,
            "unit_price": row.unit_price,
            "discount_amt": row.coupon_discount,
            "net_revenue": row.net_revenue
        })
    new_df = pd.DataFrame(new_records)
    load_order_items_to_fact_order_items(new_df)

if __name__== "main":
    load_fact_order_items()