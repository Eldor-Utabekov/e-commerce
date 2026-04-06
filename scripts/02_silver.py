import pandas as pd
import os

def run_cleaning():
    print("--- Stage 2: Cleaning (bronze to silver) ---")
    
    project_root = r"C:\Users\Talixo\projects\ecommerce"
    bronze_dir = os.path.join(project_root, "data", "bronze")
    silver_dir = os.path.join(project_root, "data", "silver")
    
    os.makedirs(silver_dir, exist_ok=True)

    # ---------------------------------------------------------
    # 1. ORDERS (Logic & Timestamps)
    # ---------------------------------------------------------
    orders = pd.read_parquet(os.path.join(bronze_dir, 'olist_orders_dataset.parquet'))
    date_cols = ['order_purchase_timestamp', 'order_approved_at', 
                 'order_delivered_carrier_date', 'order_delivered_customer_date', 
                 'order_estimated_delivery_date']
    for col in date_cols:
        orders[col] = pd.to_datetime(orders[col])
    
    # Remove "impossible" rows
    orders = orders[~(orders['order_delivered_customer_date'] < orders['order_purchase_timestamp'])]
    orders['is_delayed'] = (orders['order_delivered_customer_date'] > orders['order_estimated_delivery_date']).astype(int)
    orders.to_parquet(os.path.join(silver_dir, 'clean_orders.parquet'), index=False)
    print("✅ 1/9: Orders Processed")

    # ---------------------------------------------------------
    # 2. PAYMENTS (Aggregated to Order Level)
    # ---------------------------------------------------------
    payments = pd.read_parquet(os.path.join(bronze_dir, 'olist_order_payments_dataset.parquet'))
    pay_agg = payments.groupby('order_id').agg({
        'payment_value': 'sum', 
        'payment_installments': 'max'
    }).reset_index()
    pay_agg.to_parquet(os.path.join(silver_dir, 'clean_payments.parquet'), index=False)
    print("✅ 2/9: Payments Processed")

    # ---------------------------------------------------------
    # 3. PRODUCTS (English Translation)
    # ---------------------------------------------------------
    products = pd.read_parquet(os.path.join(bronze_dir, 'olist_products_dataset.parquet'))
    translation = pd.read_parquet(os.path.join(bronze_dir, 'product_category_name_translation.parquet'))
    products = products.merge(translation, on='product_category_name', how='left')
    products['category_en'] = products['product_category_name_english'].fillna('other')
    products = products.drop(columns=['product_category_name', 'product_category_name_english'])
    products.to_parquet(os.path.join(silver_dir, 'clean_products.parquet'), index=False)
    print("✅ 3/9: Products Processed")

    # ---------------------------------------------------------
    # 4. PRODUCT TRANSLATION (Kept for reference)
    # ---------------------------------------------------------
    translation.to_parquet(os.path.join(silver_dir, 'clean_translation.parquet'), index=False)
    print("✅ 4/9: Translation Table Processed")

    # ---------------------------------------------------------
    # 5. ORDER ITEMS (Financial Metrics)
    # ---------------------------------------------------------
    items = pd.read_parquet(os.path.join(bronze_dir, 'olist_order_items_dataset.parquet'))
    items['total_item_price'] = items['price'] + items['freight_value']
    items.to_parquet(os.path.join(silver_dir, 'clean_items.parquet'), index=False)
    print("✅ 5/9: Order Items Processed")

    # ---------------------------------------------------------
    # 6. REVIEWS (Quality Metrics)
    # ---------------------------------------------------------
    reviews = pd.read_parquet(os.path.join(bronze_dir, 'olist_order_reviews_dataset.parquet'))
    reviews['review_score'] = reviews['review_score'].fillna(0).astype(int)
    reviews.to_parquet(os.path.join(silver_dir, 'clean_reviews.parquet'), index=False)
    print("✅ 6/9: Reviews Processed")

    # ---------------------------------------------------------
    # 7. CUSTOMERS
    # ---------------------------------------------------------
    customers = pd.read_parquet(os.path.join(bronze_dir, 'olist_customers_dataset.parquet'))
    customers.to_parquet(os.path.join(silver_dir, 'clean_customers.parquet'), index=False)
    print("✅ 7/9: Customers Processed")

    # ---------------------------------------------------------
    # 8. SELLERS
    # ---------------------------------------------------------
    sellers = pd.read_parquet(os.path.join(bronze_dir, 'olist_sellers_dataset.parquet'))
    sellers.to_parquet(os.path.join(silver_dir, 'clean_sellers.parquet'), index=False)
    print("✅ 8/9: Sellers Processed")

    # ---------------------------------------------------------
    # 9. GEOLOCATION (Deduplication for Map Performance)
    # ---------------------------------------------------------
    geo = pd.read_parquet(os.path.join(bronze_dir, 'olist_geolocation_dataset.parquet'))
    # We take the first coordinate per zip code to avoid millions of redundant rows
    geo_clean = geo.drop_duplicates(subset=['geolocation_zip_code_prefix'])
    geo_clean.to_parquet(os.path.join(silver_dir, 'clean_geolocation.parquet'), index=False)
    print("✅ 9/9: Geolocation Processed")

    print(f"\n🚀 ALL 9 TABLES ARE READY IN: {silver_dir}")

if __name__ == "__main__":
    run_cleaning()