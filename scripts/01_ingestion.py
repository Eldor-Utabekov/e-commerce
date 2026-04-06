import pandas as pd
import os
from datetime import datetime

def run_ingestion():
    print("--- Stage 1: Ingestion (CSV to bronze Parquet) ---")
    project_root = r"C:\Users\Talixo\projects\ecommerce"
    data_dir = os.path.join(project_root, "data")
    bronze_dir = os.path.join(data_dir, "bronze")
    
    # 2. Ensure the 'bronze' folder exists
    if not os.path.exists(bronze_dir):
        os.makedirs(bronze_dir, exist_ok=True)
        print(f"Created directory: {bronze_dir}")
    
    print(f"Searching for CSVs in: {data_dir}")

    # List of files from your screenshot
    raw_files = [
        'olist_customers_dataset.csv', 
        'olist_geolocation_dataset.csv',
        'olist_order_items_dataset.csv', 
        'olist_order_payments_dataset.csv',
        'olist_order_reviews_dataset.csv', 
        'olist_orders_dataset.csv',
        'olist_products_dataset.csv', 
        'olist_sellers_dataset.csv',
        'product_category_name_translation.csv'
    ]

    # 3. Process the files
    for file in raw_files:
        source_path = os.path.join(data_dir, file)
        
        if os.path.exists(source_path):
            # Load the CSV
            df = pd.read_csv(source_path)
            
            # Add metadata
            df['ingested_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Define target path in bronze folder
            out_name = file.replace('.csv', '.parquet')
            target_path = os.path.join(bronze_dir, out_name)
            
            # Save to Parquet
            df.to_parquet(target_path, index=False)
            print(f"✅ bronze: {out_name}")
        else:
            # If it fails, it will tell us the EXACT path it tried to open
            print(f"❌ Missing: {file}")
            print(f"   Checked path: {source_path}")

if __name__ == "__main__":
    run_ingestion()