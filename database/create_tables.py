import os
import psycopg2

from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROJECT_DIR = Path(__file__).resolve().parent.parent


def execute_sql_file(cursor, filename):

    sql_path = PROJECT_DIR / "sql" / "ddl" / filename

    with open(sql_path, "r") as file:
        cursor.execute(file.read())

    print(f"{filename} executed successfully.")


def create_tables():

    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        dbname=os.getenv("POSTGRES_DB")
    )

    try:
        with conn:
            with conn.cursor() as cursor:

                execute_sql_file(cursor, "create-staging-tables.sql")

                execute_sql_file(cursor, "create-processed-tables.sql")

                execute_sql_file(cursor, "create-warehouse-tables.sql")

                execute_sql_file(cursor, "create-audit-logs-tables.sql")


        print("All tables created successfully.")

    finally:
        conn.close()


if __name__ == "__main__":
    create_tables()