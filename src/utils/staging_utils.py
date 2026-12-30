import os
import csv
import pandas as pd
from sqlalchemy import create_engine
from typing import Any
from urllib.parse import quote_plus
from io import StringIO

password = quote_plus(os.environ["POSTGRES_PASSWORD"])
db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{password}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def psql_insert_copy(table, conn, keys, data_iter):
    dbapi_conn = conn.connection
    with dbapi_conn.cursor() as cur:
        s_buf = StringIO()
        writer = csv.writer(s_buf)
        writer.writerows(data_iter)
        s_buf.seek(0)

        columns = ", ".join(f'"{k}"' for k in keys)
        table_name = f'"{table.schema}"."{table.name}"' if table.schema else f'"{table.name}"'
        sql = f"COPY {table_name} ({columns}) FROM STDIN WITH CSV"
        
        cur.copy_expert(sql=sql, file=s_buf)

def read_data_from_staging_db(query: str) -> dict[str, Any]:
    df = pd.read_sql(query, engine)
    return df

def write_data_to_staging_db(df: str, source_type: str) -> bool:
    name = ""
    message = ""
    schema = "ecommerce_etl_staging"
    match source_type:
        case "customers":
            name = "raw_customers"
            message = "Customer Data inserted successfully!"
        case "products":
            name = "raw_products"
            message = "Product Data inserted successfully!"
        case "sales":
            name = "raw_sales"
            message = "Sales Data inserted successfully!"

    if name:
        df.to_sql(
            name=name,  # Target table name
            con=engine,  # SQLAlchemy engine
            schema=schema,
            if_exists="replace",  # Options: 'fail', 'replace', 'append'
            index=False,  # Prevents writing the DataFrame index as a column
            method=psql_insert_copy
        )
        print(message)
        return True
    else:
        print("There is a problem so the data is not inserted!")
        return False