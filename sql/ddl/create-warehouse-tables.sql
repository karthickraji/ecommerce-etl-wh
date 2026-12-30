--- create tables inside 'ecommerce_etl_wh_data' schema
--- create fact_order_items table
--- Table type is Fact
CREATE TABLE IF NOT EXISTS ecommerce_etl_warehouse.fact_order_items (
    order_item_sk BIGSERIAL PRIMARY KEY,
    order_id INT,
    customer_sk INT,
    product_sk INT,
    date_sk INT,
    quantity INT,
    unit_price DECIMAL(10, 2),
    discount_amt DECIMAL(10, 2),
    net_revenue DECIMAL(10, 2)
);

--- create dim_customers table
--- Table type is Dimension and SCD-2
CREATE TABLE IF NOT EXISTS ecommerce_etl_warehouse.dim_customers (
    customer_sk SERIAL PRIMARY KEY,
    customer_id INT, --- natural key
    full_name VARCHAR(100),
    email_hash VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    effective_from TIMESTAMP,
    effective_to TIMESTAMP,
    is_current BOOLEAN NOT NULL DEFAULT FALSE
);

--- create dim_products table
--- Table type is Dimension and SCD-1
CREATE TABLE IF NOT EXISTS ecommerce_etl_warehouse.dim_products (
    product_sk SERIAL PRIMARY KEY,
    product_id INT, --- natural key
    product_name VARCHAR(100),
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_cost DECIMAL(10, 2)
);

--- create dim_date table
--- Table type is Dimension
CREATE TABLE IF NOT EXISTS ecommerce_etl_warehouse.dim_date (
    date_sk INT,
    full_date TIMESTAMP,
    day_of_week VARCHAR(100),
    week_num INT,
    month_name VARCHAR(100),
    quarter INT,
    fiscal_year VARCHAR(100),
    is_weekend BOOLEAN NOT NULL DEFAULT FALSE
);