import os
from sqlalchemy import create_engine
import pandas as pd

db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{os.environ["POSTGRES_PASSWORD"]}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def fetch_data_from_fact_order_item(query: str) -> bool:
    df = pd.read_sql(query, engine)

def fetch_data_from_dim_customers(query: str) -> bool:
    df = pd.read_sql(query, engine)

def fetch_data_from_dim_products(query: str) -> bool:
    df = pd.read_sql(query, engine)

def fetch_data_from_dim_date(query: str) -> bool:
    df = pd.read_sql(query, engine)