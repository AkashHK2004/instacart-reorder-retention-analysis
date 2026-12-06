import pandas as pd
from pathlib import Path

DATA_DIR = Path(
    r"E:\DataAnalyticsProjects\instacart-reorder-retention-analysis\data\sampled\instacart_10k"
)

print("\nSAMPLE VALIDATION")
print("=================")

# 1. Customer count
users = pd.read_csv(DATA_DIR / "sampled_user_ids.csv")
orders = pd.read_csv(DATA_DIR / "orders_sampled.csv")

print(f"Selected customer IDs: {users['user_id'].nunique():,}")
print(f"Unique customers in orders: {orders['user_id'].nunique():,}")
print(f"Total sampled orders: {len(orders):,}")
print(f"Unique sampled order IDs: {orders['order_id'].nunique():,}")

# 2. Check customer coverage
missing_customers = set(users["user_id"]) - set(orders["user_id"])
unexpected_customers = set(orders["user_id"]) - set(users["user_id"])

print(f"Selected customers without orders: {len(missing_customers):,}")
print(f"Unexpected customers in orders: {len(unexpected_customers):,}")

# 3. Check evaluation-set distribution
print("\nEVALUATION SET DISTRIBUTION")
print("---------------------------")
print(orders["eval_set"].value_counts().to_string())

# 4. Check product files
sampled_order_ids = set(orders["order_id"])

for filename in [
    "order_products_prior_sampled.csv",
    "order_products_train_sampled.csv"
]:
    products = pd.read_csv(DATA_DIR / filename)

    unexpected_orders = set(products["order_id"]) - sampled_order_ids

    print(f"\n{filename}")
    print(f"Product rows: {len(products):,}")
    print(f"Unique orders with products: {products['order_id'].nunique():,}")
    print(f"Unexpected order IDs: {len(unexpected_orders):,}")

# 5. Check duplicate primary keys
print("\nDUPLICATE CHECK")
print("---------------")
print(f"Duplicate user IDs: {users['user_id'].duplicated().sum():,}")
print(f"Duplicate order IDs: {orders['order_id'].duplicated().sum():,}")

print("\nVALIDATION SCRIPT COMPLETED")
