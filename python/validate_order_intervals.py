import pandas as pd
from pathlib import Path

path = Path(
    r"E:\DataAnalyticsProjects\instacart-reorder-retention-analysis\data\raw\instacart\orders.csv"
)

total_nulls = 0
nulls_on_first_order = 0
nulls_on_other_orders = 0
non_null_first_orders = 0

for chunk in pd.read_csv(path, chunksize=200_000):
    null_mask = chunk["days_since_prior_order"].isna()
    first_order_mask = chunk["order_number"].eq(1)

    total_nulls += null_mask.sum()
    nulls_on_first_order += (null_mask & first_order_mask).sum()
    nulls_on_other_orders += (null_mask & ~first_order_mask).sum()
    non_null_first_orders += (~null_mask & first_order_mask).sum()

print("\nORDER INTERVAL VALIDATION")
print("-------------------------")
print(f"Total null intervals: {total_nulls:,}")
print(f"Nulls on first orders: {nulls_on_first_order:,}")
print(f"Nulls on other orders: {nulls_on_other_orders:,}")
print(f"First orders with non-null intervals: {non_null_first_orders:,}")

if (
    total_nulls == nulls_on_first_order
    and nulls_on_other_orders == 0
    and non_null_first_orders == 0
):
    print("\nRESULT: PASS - All null intervals belong to first orders.")
else:
    print("\nRESULT: INVESTIGATE - Unexpected null pattern found.")
