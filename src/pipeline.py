from src.extract import (
    extract_customers,
    extract_products,
    extract_sales
)

from src.data_cleaning import (
    clean_customers,
    clean_products,
    clean_sales
)

from src.data_transformation import (
    dim_customers,
    dim_products,
    dim_date,
    fact_order_items
)

def run_pipeline():
    print("E-commerce ETL Pipeline Started")

    # 1. Extract
    print("\n-------Extraction Started!------")
    extract_customers()
    #extract_products()
    #extract_sales()
    print("\n-------Extraction Ended!--------")

    # 2. Data Cleaning
    #print("\n----Data Cleaning----")
    #clean_customers()
    #clean_products()
    #clean_sales()

    # 3. Data Transformation and Load to Warehouse
    #print("\n----Data Transformation and Load to Warehouse----")
    #dim_customers.load_dim_customers()
    #dim_products.load_dim_products()
    #dim_date.load_dim_date()
    #fact_order_items.load_fact_order_items()

    #print("Ecommerce ETL Pipeline Completed!")


if __name__== "__main__":
    run_pipeline()