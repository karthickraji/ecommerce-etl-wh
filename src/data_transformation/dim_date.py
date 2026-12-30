from ..load.load_data_to_wh import load_order_date_to_dim_date
from ..utils.wh_utils import read_data_from_wh_db
from ..utils.processed_db_queries_utils import fetch_order_timestamps_from_sales_query
from datetime import datetime
import pandas as pd

def load_dim_date():
    query = fetch_order_timestamps_from_sales_query()
    sales_df = read_data_from_wh_db(query)
    new_records = []
    for row in sales_df.itertuples(index=False):
        date_hash = extract_date_attributes(row.order_date)
        new_records.append(date_hash)

    new_df = pd.DataFrame(new_records)
    load_order_date_to_dim_date(new_df)

def extract_date_attributes(order_date):
    if isinstance(order_date, str):
        date_time = datetime.strptime(order_date, "%Y-%m-%d")

    full_date = date_time.date()

    date_hash = {
        "date_sk": int(full_date.strftime("%Y%m%d")),
        "full_date": full_date,
        "day_of_week": date_time.strftime("%A"),
        "week_num": date_time.isocalendar().week,
        "month_name": date_time.strftime("%B"),
        "quarter": ((date_time.month -1 ) // 3) + 1,
        "fiscal_year": (
            date_time.year + 1
            if date_time.month >= 4
            else date_time.year
        ),
        "is_weekend": date_time.weekday() >= 5
    }
    return date_hash


if __name__== "main":
    load_dim_date()