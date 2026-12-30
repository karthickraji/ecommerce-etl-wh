from database.create_database import create_database
from database.create_schemas import create_schemas
from database.create_tables import create_tables


def initialize_database():

    print("\n===== DATABASE INITIALIZATION =====")

    # Step 1: Create database
    print("\n1. Creating database...")
    create_database()

    # Step 2: Create schemas
    print("\n2. Creating schemas...")
    create_schemas()

    # Step 3: Create tables
    print("\n3. Creating tables...")
    create_tables()

    print("\nDatabase initialization completed!")


if __name__ == "__main__":
    initialize_database()