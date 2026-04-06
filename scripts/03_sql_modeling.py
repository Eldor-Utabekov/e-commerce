import duckdb
import os

def run_modeling_sql():
    print("--- Stage 3: Modeling (Gold Star Schema - Final Polished Version) ---")
    
    project_root = r"C:\Users\Talixo\projects\ecommerce"
    silver_dir = os.path.join(project_root, "data", "silver")
    gold_dir = os.path.join(project_root, "data", "gold")
    
    os.makedirs(gold_dir, exist_ok=True)
    con = duckdb.connect()

    # 1. THE FACT TABLE (Using customer_unique_id for LTV and correct grouping)
    sql_fact_orders = f"""
        CREATE OR REPLACE TABLE fact_orders AS
        SELECT DISTINCT
            o.order_id, 
            c.customer_unique_id, 
            i.product_id, 
            i.seller_id,
            CAST(o.order_purchase_timestamp AS DATE) as order_date_key,
            o.is_delayed,
            date_diff('day', CAST(o.order_purchase_timestamp AS TIMESTAMP), CAST(o.order_delivered_customer_date AS TIMESTAMP)) as delivery_time_days,
            p.payment_value as total_revenue, 
            i.price, 
            i.freight_value, 
            i.total_item_price,
            COALESCE(r.review_score, 0) as review_score
        FROM '{silver_dir}/clean_orders.parquet' o
        INNER JOIN '{silver_dir}/clean_customers.parquet' c ON o.customer_id = c.customer_id
        INNER JOIN '{silver_dir}/clean_items.parquet' i ON o.order_id = i.order_id
        LEFT JOIN '{silver_dir}/clean_payments.parquet' p ON o.order_id = p.order_id
        LEFT JOIN '{silver_dir}/clean_reviews.parquet' r ON o.order_id = r.order_id
        WHERE i.price > 0
    """

    # 2. THE CUSTOMER DIMENSION (Using unique_id as the primary key)
    sql_dim_customers = f"""
        CREATE OR REPLACE TABLE dim_customers AS
        SELECT DISTINCT ON (c.customer_unique_id)
            c.customer_unique_id,
            c.customer_city,
            c.customer_state,
            c.customer_zip_code_prefix,
            g.geolocation_lat, 
            g.geolocation_lng
        FROM '{silver_dir}/clean_customers.parquet' c
        LEFT JOIN '{silver_dir}/clean_geolocation.parquet' g 
        ON c.customer_zip_code_prefix = g.geolocation_zip_code_prefix
    """

    # 3. THE SELLER DIMENSION
    sql_dim_sellers = f"""
        CREATE OR REPLACE TABLE dim_sellers AS
        SELECT s.*, g.geolocation_lat, g.geolocation_lng
        FROM '{silver_dir}/clean_sellers.parquet' s
        LEFT JOIN '{silver_dir}/clean_geolocation.parquet' g 
        ON s.seller_zip_code_prefix = g.geolocation_zip_code_prefix
    """

    # 4. THE PRODUCT DIMENSION
    sql_dim_products = f"""
        CREATE OR REPLACE TABLE dim_products AS 
        SELECT 
            p.product_id,
            COALESCE(p.category_en, 'unmapped_category') as category_name,
            p.product_weight_g, 
            p.product_length_cm, 
            p.product_height_cm, 
            p.product_width_cm
        FROM '{silver_dir}/clean_products.parquet' p
    """

    # 5. THE DATE DIMENSION
    sql_dim_date = f"""
        CREATE OR REPLACE TABLE dim_date AS
        SELECT 
            CAST(range AS DATE) as date_key,
            year(range) as year,
            month(range) as month,
            monthname(range) as month_name,
            dayname(range) as day_name,
            quarter(range) as quarter,
            CASE WHEN dayofweek(range) IN (0, 6) THEN 'Weekend' ELSE 'Weekday' END as day_type
        FROM range(DATE '2016-01-01', DATE '2019-01-01', INTERVAL 1 DAY)
    """

    print("Executing SQL Transformations...")
    con.execute(sql_fact_orders)
    con.execute(sql_dim_customers)
    con.execute(sql_dim_sellers)
    con.execute(sql_dim_products)
    con.execute(sql_dim_date)
    
    # Export to Gold folder
    tables = ['fact_orders', 'dim_customers', 'dim_sellers', 'dim_products', 'dim_date']
    for t in tables:
        target_path = os.path.join(gold_dir, f"gold_{t}.parquet")
        con.execute(f"COPY {t} TO '{target_path}' (FORMAT PARQUET)")
        print(f"Gold standard: {t} exported.")

if __name__ == "__main__":
    run_modeling_sql()