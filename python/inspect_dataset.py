import pandas as pd
from pathlib import Path

data_dir = Path(r"E:\DataAnalyticsProjects\instacart-reorder-retention-analysis\data\raw\instacart")

files = [
    "orders.csv",
    "order_products__prior.csv",
    "order_products__train.csv",
    "products.csv",
    "aisles.csv",
    "departments.csv"
]

for filename in files:
    path = data_dir / filename

    print(f"\n{'='*60}")
    print(f"FILE: {filename}")

    header = pd.read_csv(path, nrows=0)
    print("Columns:", list(header.columns))

    row_count = 0
    for chunk in pd.read_csv(path, chunksize=200_000):
        row_count += len(chunk)

    print(f"Total rows: {row_count:,}")
