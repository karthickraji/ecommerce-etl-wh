import os
from sqlalchemy import create_engine

db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{os.environ["POSTGRES_PASSWORD"]}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def write_customers_data_to_db(df: str) -> bool:
    df.to_sql(
        name="ecommerce_etl_staging.customers",  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
        index=False,  # Prevents writing the DataFrame index as a column
    )
    print("Customer Data inserted successfully!")
    return True

def write_products_data_to_db(df: str) -> bool:
    df.to_sql(
        name="ecommerce_etl_staging.products",  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
        index=False,  # Prevents writing the DataFrame index as a column
    )
    print("Product Data inserted successfully!")
    return True

def write_sales_data_to_db(df: str) -> bool:
    df.to_sql(
        name="ecommerce_etl_staging.sales",  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
        index=False,  # Prevents writing the DataFrame index as a column
    )
    print("Sales Data inserted successfully!")
    return True