from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).resolve().parents[2] / "Phase-01" / "e-commerce-dataset"

customers = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")
payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")


# 1. Get the first five orders.
query_1 = orders[["order_id", "customer_id", "order_status"]].head(5)
print("1. First five orders")
print(query_1.to_string(index=False))


# 2. Get delivered orders.
query_2 = orders.loc[
    orders["order_status"] == "delivered",
    ["order_id", "order_status"]
].head(10)
print("\n2. First ten delivered orders")
print(query_2.to_string(index=False))


# 3. Count orders by status.
query_3 = (
    orders.groupby("order_status")
    .size()
    .reset_index(name="total_orders")
    .sort_values("total_orders", ascending=False)
)
print("\n3. Order count by status")
print(query_3.to_string(index=False))


# 4. Find the top five states by customer count.
query_4 = (
    customers.groupby("customer_state")
    .size()
    .reset_index(name="total_customers")
    .sort_values("total_customers", ascending=False)
    .head(5)
)
print("\n4. Top five states by customer count")
print(query_4.to_string(index=False))


# 5. Find the top five payment types by total payment value.
query_5 = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .reset_index(name="total_payment")
    .sort_values("total_payment", ascending=False)
    .head(5)
)
print("\n5. Top five payment types by total payment value")
print(query_5.to_string(index=False))
