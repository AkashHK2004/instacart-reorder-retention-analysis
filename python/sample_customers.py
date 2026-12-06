import pandas as pd
from pathlib import Path
import shutil

# --------------------------------------------------
# 1. Paths and settings
# --------------------------------------------------

PROJECT_DIR = Path(
    r"E:\DataAnalyticsProjects\instacart-reorder-retention-analysis"
)

RAW_DIR = PROJECT_DIR / "data" / "raw" / "instacart"
OUTPUT_DIR = PROJECT_DIR / "data" / "sampled" / "instacart_10k"

SAMPLE_SIZE = 10_000
RANDOM_SEED = 42
CHUNK_SIZE = 200_000

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Identify unique customers
# --------------------------------------------------

print("\nSTEP 1: IDENTIFYING CUSTOMERS")
print("-----------------------------")

unique_users = set()

for chunk in pd.read_csv(
    RAW_DIR / "orders.csv",
    chunksize=CHUNK_SIZE
):
    unique_users.update(chunk["user_id"].unique())

print(f"Total unique customers: {len(unique_users):,}")

if len(unique_users) < SAMPLE_SIZE:
    raise ValueError("Not enough customers for the requested sample.")

# Sort before sampling to ensure reproducibility.
all_users = pd.Series(sorted(unique_users), name="user_id")

selected_users = (
    all_users.sample(
        n=SAMPLE_SIZE,
        random_state=RANDOM_SEED
    )
    .tolist()
)

selected_user_set = set(selected_users)

pd.DataFrame({"user_id": selected_users}).to_csv(
    OUTPUT_DIR / "sampled_user_ids.csv",
    index=False
)

print(f"Selected customers: {len(selected_users):,}")

# --------------------------------------------------
# 3. Extract all orders for selected customers
# --------------------------------------------------

print("\nSTEP 2: EXTRACTING CUSTOMER ORDERS")
print("----------------------------------")

sampled_order_ids = set()
sampled_order_count = 0
output_orders = OUTPUT_DIR / "orders_sampled.csv"

first_chunk = True

for chunk in pd.read_csv(
    RAW_DIR / "orders.csv",
    chunksize=CHUNK_SIZE
):
    filtered = chunk[chunk["user_id"].isin(selected_user_set)]

    if not filtered.empty:
        filtered.to_csv(
            output_orders,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        first_chunk = False
        sampled_order_count += len(filtered)

        sampled_order_ids.update(filtered["order_id"].tolist())

print(f"Sampled orders: {sampled_order_count:,}")
print(f"Unique sampled order IDs: {len(sampled_order_ids):,}")

# --------------------------------------------------
# 4. Extract associated prior and train products
# --------------------------------------------------

def filter_order_products(input_file, output_file):
    rows_written = 0
    first_chunk = True

    for chunk in pd.read_csv(
        RAW_DIR / input_file,
        chunksize=CHUNK_SIZE
    ):
        filtered = chunk[
            chunk["order_id"].isin(sampled_order_ids)
        ]

        if not filtered.empty:
            filtered.to_csv(
                output_file,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False
            )

            first_chunk = False
            rows_written += len(filtered)

    if first_chunk:
        columns = pd.read_csv(
            RAW_DIR / input_file,
            nrows=0
        ).columns

        pd.DataFrame(columns=columns).to_csv(
            output_file,
            index=False
        )

    return rows_written


print("\nSTEP 3: EXTRACTING PRODUCT RECORDS")
print("----------------------------------")

prior_rows = filter_order_products(
    "order_products__prior.csv",
    OUTPUT_DIR / "order_products_prior_sampled.csv"
)

print(f"Prior product rows: {prior_rows:,}")

train_rows = filter_order_products(
    "order_products__train.csv",
    OUTPUT_DIR / "order_products_train_sampled.csv"
)

print(f"Train product rows: {train_rows:,}")

# --------------------------------------------------
# 5. Copy small reference tables
# --------------------------------------------------

print("\nSTEP 4: COPYING REFERENCE TABLES")
print("--------------------------------")

for filename in [
    "products.csv",
    "aisles.csv",
    "departments.csv"
]:
    shutil.copy2(
        RAW_DIR / filename,
        OUTPUT_DIR / filename
    )
    print(f"Copied: {filename}")

# --------------------------------------------------
# 6. Final summary
# --------------------------------------------------

print("\nSAMPLING SUMMARY")
print("----------------")
print(f"Selected customers: {len(selected_users):,}")
print(f"Sampled orders: {sampled_order_count:,}")
print(f"Prior product rows: {prior_rows:,}")
print(f"Train product rows: {train_rows:,}")
print(f"Random seed: {RANDOM_SEED}")
print(f"Output directory: {OUTPUT_DIR}")

print("\nSAMPLING COMPLETED")
