import os
import pandas as pd


# =====================================================
# SETUP
# =====================================================

print("Starting Customer Analytics...")

os.makedirs("data/analytics", exist_ok=True)

sales = pd.read_csv(
    "data/curated/sales_curated.csv"
)

customers = pd.read_csv(
    "data/processed/customers.csv"
)

sales["order_date"] = pd.to_datetime(
    sales["order_date"]
)

snapshot_date = (
    sales["order_date"].max()
    + pd.Timedelta(days=1)
)

print(f"Snapshot Date: {snapshot_date}")


# =====================================================
# CUSTOMER PURCHASE BEHAVIOUR
# =====================================================

customer_behaviour = (
    sales.groupby("customer_id")
    .agg(
        total_orders=("so_id", "nunique"),
        total_quantity=("quantity", "sum"),
        total_revenue=("line_grand_total", "sum")
    )
    .reset_index()
)

customer_behaviour.to_csv(
    "data/analytics/customer_purchase_behaviour.csv",
    index=False
)

print("customer_purchase_behaviour.csv created")


# =====================================================
# RFM ANALYSIS
# =====================================================

rfm = (
    sales.groupby("customer_id")
    .agg(
        Recency=(
            "order_date",
            lambda x: (snapshot_date - x.max()).days
        ),
        Frequency=("so_id", "nunique"),
        Monetary=("line_grand_total", "sum")
    )
    .reset_index()
)

rfm.to_csv(
    "../data/analytics/customer_rfm.csv",
    index=False
)

print("customer_rfm.csv created")


# =====================================================
# CUSTOMER SEGMENTS
# =====================================================

rfm["segment"] = "Bronze"

rfm.loc[
    rfm["Monetary"]
    >= rfm["Monetary"].quantile(0.50),
    "segment"
] = "Silver"

rfm.loc[
    rfm["Monetary"]
    >= rfm["Monetary"].quantile(0.80),
    "segment"
] = "Gold"

rfm.to_csv(
    "../data/analytics/customer_segments.csv",
    index=False
)

print("customer_segments.csv created")


# =====================================================
# CUSTOMER LIFETIME VALUE
# =====================================================

customers["clv"] = (
    customers["total_purchase_value"]
    /
    customers["customer_tenure_years"].replace(0, 1)
)

customers[
    ["customer_id", "clv"]
].to_csv(
    "../data/analytics/customer_clv.csv",
    index=False
)

print("customer_clv.csv created")


# =====================================================
# CUSTOMER RETENTION
# =====================================================

customers["retention_status"] = "Lost"

customers.loc[
    customers["days_since_last_purchase"] <= 365,
    "retention_status"
] = "At Risk"

customers.loc[
    customers["days_since_last_purchase"] <= 180,
    "retention_status"
] = "Active"

customers[
    [
        "customer_id",
        "retention_status"
    ]
].to_csv(
    "../data/analytics/customer_retention.csv",
    index=False
)

print("customer_retention.csv created")


# =====================================================
# CUSTOMER CHURN
# =====================================================

customers["churn_status"] = pd.cut(
    customers["days_since_last_purchase"],
    bins=[0, 90, 180, 365, 10000],
    labels=[
        "Active",
        "At Risk",
        "High Risk",
        "Lost"
    ],
    include_lowest=True
)

customers[
    [
        "customer_id",
        "churn_status"
    ]
].to_csv(
    "../data/analytics/customer_churn.csv",
    index=False
)

print("customer_churn.csv created")


# =====================================================
# HIGH VALUE CUSTOMERS
# =====================================================

high_value = (
    customers.sort_values(
        "total_purchase_value",
        ascending=False
    )
    .head(20)
)

high_value.to_csv(
    "../data/analytics/high_value_customers.csv",
    index=False
)

print("high_value_customers.csv created")


# =====================================================
# CREDIT RISK
# =====================================================

customers["credit_risk"] = "Low"

customers.loc[
    customers["credit_utilization_pct"] > 0.80,
    "credit_risk"
] = "High"

customers.loc[
    customers["credit_utilization_pct"] > 0.95,
    "credit_risk"
] = "Critical"

customers[
    [
        "customer_id",
        "credit_risk"
    ]
].to_csv(
    "../data/analytics/customer_credit_risk.csv",
    index=False
)

print("customer_credit_risk.csv created")


# =====================================================
# DASHBOARD SUMMARY
# =====================================================

customer_summary = pd.DataFrame({
    "metric": [
        "Total Customers",
        "Average CLV",
        "Active Customers",
        "At Risk Customers",
        "High Risk Customers",
        "Lost Customers"
    ],
    "value": [
        len(customers),
        round(customers["clv"].mean(), 2),
        (customers["churn_status"] == "Active").sum(),
        (customers["churn_status"] == "At Risk").sum(),
        (customers["churn_status"] == "High Risk").sum(),
        (customers["churn_status"] == "Lost").sum()
    ]
})

customer_summary.to_csv(
    "../data/analytics/customer_summary.csv",
    index=False
)

print("customer_summary.csv created")


# =====================================================
# VALIDATION
# =====================================================

print("\n==============================")
print("CUSTOMER ANALYTICS SUMMARY")
print("==============================")

print(
    "\nDays Since Last Purchase:"
)
print(
    customers["days_since_last_purchase"]
    .describe()
)

print(
    "\nChurn Distribution:"
)
print(
    customers["churn_status"]
    .value_counts(dropna=False)
)

print(
    "\nRetention Distribution:"
)
print(
    customers["retention_status"]
    .value_counts()
)

print(
    "\nCredit Risk Distribution:"
)
print(
    customers["credit_risk"]
    .value_counts()
)

print(
    "\nCustomer Segments:"
)
print(
    rfm["segment"]
    .value_counts()
)

print("\nAnalytics Files Generated Successfully")

print("""
1. customer_purchase_behaviour.csv
2. customer_rfm.csv
3. customer_segments.csv
4. customer_clv.csv
5. customer_retention.csv
6. customer_churn.csv
7. high_value_customers.csv
8. customer_credit_risk.csv
9. customer_summary.csv
""")