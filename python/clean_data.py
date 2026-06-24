import pandas as pd

# 1. Load the raw data (make sure the file name matches exactly)
df = pd.read_csv("amazon_ecommerce_1M.csv")

# 2. Keep only the columns we need
cols = [
    "user_id",          # or order_id if your file has it
    "purchase_date",
    "location",
    "category",
    "subcategory",
    "final_price",
    "device",
    "payment_method",
    "delivery_status"
]
orders = df[cols].copy()

# 3. Convert purchase_date to datetime
orders["purchase_date"] = pd.to_datetime(
    orders["purchase_date"], errors="coerce"
)

# 4. Optional: take a random sample (to make later steps lighter)
orders_sample = orders.sample(n=200000, random_state=42)

# 5. Save cleaned sample to a new CSV
orders_sample.to_csv("orders_clean.csv", index=False)

print("Done! Shape:", orders_sample.shape)