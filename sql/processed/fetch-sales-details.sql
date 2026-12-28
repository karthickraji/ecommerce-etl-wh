SELECT 
  s.order_id,
  c.customer_sk,
  p.product_sk,
  CAST(TO_CHAR(s.order_date, "YYYYMMDD") AS INT) AS date_sk,
  s.quantity,
  s.unit_price,
  COALESCE(s.coupon_discount, 0) as discount_amt,
  ROUND(
    SUM(s.total_amount) / NULLIF(COUNT(DISTINCT s.order_id),0), 2
  ) as net_revenue
FROM ecommerce_etl_processed.cleaned_sales s
JOIN ecommerce_etl_warehouse.dim_customers c
  ON s.customer_id = c.customer_id AND c.is_current = "yes" 
JOIN ecommerce_etl_warehouse.dim_products p
  ON s.product_id = p.product_id