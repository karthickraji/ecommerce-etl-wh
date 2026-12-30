import os
import psycopg2

from dotenv import load_dotenv

load_dotenv()


def create_schemas():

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

                sql_file = "sql/ddl/schemas.sql"

                with open(sql_file, "r") as file:
                    cursor.execute(file.read())

        print("Schemas created successfully.")

    finally:
        conn.close()


if __name__ == "__main__":
    create_schemas()