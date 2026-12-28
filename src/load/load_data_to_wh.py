from ..utils.wh_utils import create_dim_customers, create_dim_products, create_dim_date, create_fact_order_items

def load_customers_to_dim_customers(df: str):
    create_dim_customers(df)

def load_products_to_dim_products(df: str):
    create_dim_products(df)

def load_order_date_to_dim_date(df: str):
    create_dim_date(df)

def load_order_items_to_fact_order_items(df: str):
    create_fact_order_items(df)