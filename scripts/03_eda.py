import pandas as pd
import os

def run_full_audit():
    print("--- Stage 4: Data Quality Audit (Gold Layer) ---")
    
    project_root = r"C:\Users\Talixo\projects\ecommerce"
    gold_dir = os.path.join(project_root, "data", "gold")
    
    tables = {
        "Fact Orders": "gold_fact_orders.parquet",
        "Customers": "gold_dim_customers.parquet",
        "Sellers": "gold_dim_sellers.parquet",
        "Products": "gold_dim_products.parquet",
        "Date": "gold_dim_date.parquet"
    }

    results = []

    for name, file in tables.items():
        path = os.path.join(gold_dir, file)
        if not os.path.exists(path):
            print(f"❌ Missing file: {file}")
            continue
            
        df = pd.read_parquet(path)
        
        # 1. Row Count
        count = len(df)
        
        # 2. Duplicate Check
        dupes = df.duplicated().sum()
        
        # 3. Null Check (Across all columns)
        null_count = df.isnull().sum().sum()
        
        results.append({
            "Table": name,
            "Rows": count,
            "Duplicates": dupes,
            "Total Nulls": null_count
        })

        # 4. Specific Logic Checks (Anomalies)
        if name == "Fact Orders":
            neg_price = df[df['price'] < 0].shape[0]
            neg_delivery = df[df['delivery_time_days'] < 0].shape[0]
            print(f"   [Fact Check] Negative Prices: {neg_price} | Negative Delivery Days: {neg_delivery}")
        
        if name == "Date":
            date_range = f"{df['date_key'].min()} to {df['date_key'].max()}"
            print(f"   [Date Check] Range: {date_range}")

    # Display Summary Table
    print("\n--- AUDIT SUMMARY ---")
    audit_df = pd.DataFrame(results)
    print(audit_df.to_string(index=False))
    
    print("\n✅ Audit Complete. Use these stats for your Project README.")

if __name__ == "__main__":
    run_full_audit()