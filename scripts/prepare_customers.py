import os
import pandas as pd

# =====================================================
# LOAD DATA
# =====================================================

print("Starting Customer Data Preparation...")

customers = pd.read_csv(
    "data/raw/customers.csv"
)

print("\n=== INFO ===")
print(customers.info())

print("\n=== MISSING VALUES ===")
print(customers.isnull().sum())

print("\n=== SAMPLE DATA ===")
print(customers.head())

# =====================================================
# STANDARDISE TEXT COLUMNS
# =====================================================

text_cols = [
    "customer_id",
    "customer_type",
    "industry_segment",
    "city",
    "state",
    "region",
    "branch_id",
    "payment_terms"
]

for col in text_cols:
    customers[col] = customers[col].astype(str).str.title()

# =====================================================
# DATE CONVERSIONS
# =====================================================

customers["customer_since"] = pd.to_datetime(
    customers["customer_since"],
    errors="coerce"
)

customers["last_purchase_date"] = pd.to_datetime(
    customers["last_purchase_date"],
    errors="coerce"
)

print("\n=== DATE CHECK ===")
print(
    customers[
        ["customer_since", "last_purchase_date"]
    ].head()
)

# =====================================================
# CREATE SNAPSHOT DATE
# =====================================================

snapshot_date = (
    customers["last_purchase_date"].max()
)

print(f"\nSnapshot Date: {snapshot_date}")

# =====================================================
# CUSTOMER TENURE
# =====================================================

customers["customer_tenure_years"] = (
    (
        snapshot_date -
        customers["customer_since"]
    ).dt.days.clip(lower=1)
    / 365
)

# =====================================================
# RECENCY
# =====================================================

customers["days_since_last_purchase"] = (
    snapshot_date -
    customers["last_purchase_date"]
).dt.days.clip(lower=0)

# =====================================================
# CREDIT UTILISATION
# =====================================================

customers["credit_utilization_pct"] = (
    customers["current_balance"]
    /
    customers["credit_limit"]
)

# =====================================================
# AVERAGE PURCHASE VALUE
# =====================================================

customers["avg_purchase_value"] = (
    customers["total_purchase_value"]
    /
    customers["customer_tenure_years"].replace(0, 1)
)

# =====================================================
# REMOVE DUPLICATES
# =====================================================

customers.drop_duplicates(inplace=True)

print("\n=== DUPLICATE CUSTOMER IDS ===")
print(
    customers["customer_id"]
    .duplicated()
    .sum()
)

# =====================================================
# VALIDATION CHECKS
# =====================================================

print("\n=== REGION VALUES ===")
print(customers["region"].unique())

print("\n=== RECENCY SUMMARY ===")
print(
    customers["days_since_last_purchase"]
    .describe()
)

print("\n=== CUSTOMER TENURE SUMMARY ===")
print(
    customers["customer_tenure_years"]
    .describe()
)

print("\n=== NUMERIC SUMMARY ===")

numeric_cols = [
    "credit_limit",
    "current_balance",
    "total_purchase_value",
    "customer_rating"
]

print(
    customers[numeric_cols]
    .describe()
)

# =====================================================
# SAVE OUTPUT
# =====================================================

os.makedirs(
    "../data/processed",
    exist_ok=True
)

customers.to_csv(
    "../data/processed/customers.csv",
    index=False
)

print(
    "\nProcessed customers.csv saved to data/processed/"
)

print("\n=== CUSTOMER PREPARATION COMPLETED ===")
print(f"Total Customers: {len(customers)}")

print(
    f"Recency Range: "
    f"{customers['days_since_last_purchase'].min()} "
    f"to "
    f"{customers['days_since_last_purchase'].max()} days"
)