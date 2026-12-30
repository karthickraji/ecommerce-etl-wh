import os
from sqlalchemy import create_engine
import pandas as pd
from typing import Any
from urllib.parse import quote_plus

password = quote_plus(os.environ["POSTGRES_PASSWORD"])
db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{password}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def read_data_from_processed_db(query: str) -> dict[str, Any]:
    df = pd.read_sql(query, engine)

def write_data_to_processed_db(df: str, source_type: str) -> bool:
    name = ""
    message = ""
    match source_type:
        case "customers":
            name = "ecommerce_etl_processed.cleaned_customers"
            message = "Customer Data inserted successfully!"
        case "products":
            name = "ecommerce_etl_processed.cleaned_products"
            message = "Product Data inserted successfully!"
        case "sales":
            name = "ecommerce_etl_processed.cleaned_sales"
            message = "Sales Data inserted successfully!"

    if name:
        df.to_sql(
            name=name,  # Target table name
            con=engine,  # SQLAlchemy engine
            if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
        )
        print(message)
        return True
    else:
        print("There is a problem so the data is not inserted!")
        return False