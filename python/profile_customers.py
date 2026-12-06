import pandas as pd
from pathlib import Path

data_dir = Path(
    r"E:\DataAnalyticsProjects\instacart-reorder-retention-analysis\data\raw\instacart"
)

orders_path = data_dir / "orders.csv"

eval_counts = {}
unique_users = set()
null_days = 0
total_orders = 0
max_order_number = 0

for chunk in pd.read_csv(orders_path, chunksize=200_000):
    total_orders += len(chunk)

    counts = chunk["eval_set"].value_counts()
    for group, count in counts.items():
        eval_counts[group] = eval_counts.get(group, 0) + count

    unique_users.update(chunk["user_id"].unique())
    null_days += chunk["days_since_prior_order"].isna().sum()

    max_order_number = max(
        max_order_number,
        chunk["order_number"].max()
    )

print("\nCUSTOMER PROFILE")
print("----------------")
print(f"Total orders: {total_orders:,}")
print(f"Unique customers: {len(unique_users):,}")
print(f"Maximum order number: {max_order_number:,}")

print("\nEVALUATION SET DISTRIBUTION")
print("---------------------------")

for group, count in sorted(eval_counts.items()):
    percentage = count / total_orders * 100
    print(f"{group}: {count:,} ({percentage:.2f}%)")

print("\nMISSING VALUE CHECK")
print("-------------------")
print(f"Null days_since_prior_order: {null_days:,}")
