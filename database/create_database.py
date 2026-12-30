import os
import psycopg2

from psycopg2 import sql
from dotenv import load_dotenv

load_dotenv()

def create_database():
    db_name = os.getenv("POSTGRES_DB")
    db_user = os.getenv("POSTGRES_USER")
    db_password = os.getenv("POSTGRES_PASSWORD")
    db_host = os.getenv("POSTGRES_HOST")
    db_port = os.getenv("POSTGRES_PORT")

    # connect to the default PostgreSQL database
    conn = psycopg2.connect(
        host=db_host,
        port=db_port,
        user=db_user,
        password=db_password,
        dbname=db_name
    )

    conn.autocommit = True

    try:
        with conn.cursor() as cursor:
            # pg_database is a PostgreSQL system catalog that stores information about all databases in the PostgreSQL server.
            cursor.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (db_name,)
            )
            if cursor.fetchone():
                print(f"Database '{db_name}' already exists.")
            else:
                cursor.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(db_name)
                    )
                )

                print(f"Database '{db_name}' created successfully.")
    finally:
        conn.close()

if __name__== "__main__":
    create_database()