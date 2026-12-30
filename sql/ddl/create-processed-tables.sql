--- create tables inside 'ecommerce_etl_processed' schema
--- create customers table
CREATE TABLE IF NOT EXISTS ecommerce_etl_processed.cleaned_customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100),
    gender VARCHAR(50),
    age INT,
    age_group VARCHAR(50),
    date_of_birth DATE,
    email VARCHAR(100),
    phone VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    pincode INT,
    registration_date DATE,
    customer_tier VARCHAR(100),
    total_orders INT,
    total_spent DECIMAL(10, 2),
    processed_at TIMESTAMP
);

--- create products table
CREATE TABLE IF NOT EXISTS ecommerce_etl_processed.cleaned_products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(100),
    brand VARCHAR(100),
    original_price DECIMAL(10, 2),
    discount_percent INT,
    discount_amount DECIMAL(10, 2),
    selling_price DECIMAL(10, 2),
    stock_quantity INT,
    weight_kg DECIMAL(10, 2),
    avg_rating DECIMAL(10, 2),
    total_review INT,
    processed_at TIMESTAMP
);

--- create sales table
CREATE TABLE IF NOT EXISTS ecommerce_etl_processed.cleaned_sales (
    order_id INT,
    customer_id INT,
    product_id INT,
    order_date DATE,
    order_time TIME,
    delivery_date DATE,
    quantity INT,
    unit_price DECIMAL(10, 2),
    order_value DECIMAL(10, 2),
    shipping_cost DECIMAL(10, 2),
    coupon_code VARCHAR(100),
    coupon_discount DECIMAL(10, 2),
    total_amount DECIMAL(10, 2),
    payment_mode VARCHAR(100),
    order_status VARCHAR(100),
    rating INT,
    review_text VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    customer_age INT,
    customer_age_group VARCHAR(100),
    processed_at TIMESTAMP
);