from pathlib import Path
from sqlalchemy import text

def fetch_customers_details_query():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "processed" / "fetch-customers-details.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())
    return query

def fetch_products_details_query():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "processed" / "fetch-products-details.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())
    return query

def fetch_sales_details_query():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "processed" / "fetch-sales-details.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())
    return query

def fetch_order_timestamps_from_sales_query():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "processed" / "fetch-order-timestamps-from-sales.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())
    return query