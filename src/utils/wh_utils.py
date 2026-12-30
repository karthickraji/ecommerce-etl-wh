import os
from sqlalchemy import create_engine
import pandas as pd
from typing import Any
from urllib.parse import quote_plus

password = quote_plus(os.environ["POSTGRES_PASSWORD"])
db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{password}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def read_data_from_wh_db(query: str) -> dict[str, Any]:
    df = pd.read_sql(query, engine)
    return df

def create_dim_customers(df: str):
    name = "ecommerce_etl_warehouse.dim_customers"
    df.to_sql(
        name=name,  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
        )
    print("dim customer data inserted successfully!")
    return df

def create_dim_products(df: str):
    name = "ecommerce_etl_warehouse.dim_products"
    df.to_sql(
        name=name,  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
        )
    print("dim product data inserted successfully!")
    return df

def create_dim_date(df: str):
    name = "ecommerce_etl_warehouse.dim_date"
    df.to_sql(
        name=name,  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
        )
    print("dim date data inserted successfully!")
    return df

def create_fact_order_items(df: str):
    name = "ecommerce_etl_warehouse.fact_order_items"
    df.to_sql(
        name=name,  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
        )
    print("fact order items data inserted successfully!")
    return df
