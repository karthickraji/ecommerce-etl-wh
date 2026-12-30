from pathlib import Path
from sqlalchemy import text

def fetch_all_customers():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "staging" / "fetch-all-customers.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())

    return query

def fetch_all_products():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "staging" / "fetch-all-products.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())

    return query

def fetch_all_sales():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    sql_file_path = BASE_DIR / "sql" / "staging" / "fetch-all-sales.sql"
    with open(sql_file_path, "r", encoding="utf-8") as file:
        query = text(file.read())

    return query
    
    